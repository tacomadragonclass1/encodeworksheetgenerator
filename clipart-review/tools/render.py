#!/usr/bin/env python3
"""Render a vowel's clipart plan (tools/plan_short_<v>.py) on local Krea2 (ComfyUI :8188) into the review folder.

Uses PreviewImage (ComfyUI temp dir) instead of SaveImage so nothing lands in
~/ComfyUI/output, which a timer pushes to Google Drive.

Usage: render.py <vowel> [word ...]   e.g. render.py e   or   render.py o not sock
Output: clipart-review/short-<v>/img/<word>_<n>.png  (thresholded to pure black/white,
auto-cropped, max 512px) and clipart-review/short-<v>/data.json.
Re-running skips images that already exist (delete one to re-render it).
"""
import json, os, random, sys, time, urllib.request, urllib.parse, io, importlib
from PIL import Image, ImageOps

sys.path.insert(0, os.path.dirname(__file__))
VOWEL = sys.argv[1]
_plan = importlib.import_module(f"plan_short_{VOWEL}")
PLAN, SKIPPED, DROP = _plan.PLAN, _plan.SKIPPED, _plan.DROP

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", f"short-{VOWEL}")
IMG = os.path.join(OUT, "img")
COMFY = "http://127.0.0.1:8188"

STYLE = (" Simple black and white clipart line drawing for a kindergarten phonics worksheet. "
         "Bold clean black outlines of a single consistent weight, simple shapes, every enclosed "
         "shape left as blank white paper, {iso}flat and evenly lit. "
         "No lettering, words, numbers or text anywhere in the drawing.")
ISO = "isolated on plain white with generous empty margins, "
SCENE = "a small simple vignette on a plain white background, "

def graph(prompt, seed):
    return {
     "1":{"class_type":"CLIPLoader","inputs":{"clip_name":"qwen3vl_4b_fp8_scaled.safetensors","type":"krea2","device":"cpu"}},
     "2":{"class_type":"UNETLoader","inputs":{"unet_name":"krea2_turbo_fp8_scaled.safetensors","weight_dtype":"default"}},
     "4":{"class_type":"VAELoader","inputs":{"vae_name":"texture_fix_vae_qwen_krea2_bf16.safetensors"}},
     "7":{"class_type":"EmptySD3LatentImage","inputs":{"width":1024,"height":1024,"batch_size":1}},
     "5":{"class_type":"CLIPTextEncode","inputs":{"clip":["1",0],"text":prompt}},
     "11":{"class_type":"ConditioningZeroOut","inputs":{"conditioning":["5",0]}},
     "8":{"class_type":"KSampler","inputs":{"model":["2",0],"seed":seed,"steps":8,"cfg":1.0,
          "sampler_name":"euler_ancestral","scheduler":"simple","positive":["5",0],
          "negative":["11",0],"latent_image":["7",0],"denoise":1.0}},
     "9":{"class_type":"VAEDecodeTiled","inputs":{"samples":["8",0],"vae":["4",0],
          "tile_size":512,"overlap":64,"temporal_size":64,"temporal_overlap":8}},
     "10":{"class_type":"PreviewImage","inputs":{"images":["9",0]}},
    }

def post(path, obj):
    r = urllib.request.Request(COMFY + path, json.dumps(obj).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=60))

def get(path):
    return urllib.request.urlopen(COMFY + path, timeout=120).read()

def finish(raw):
    im = Image.open(io.BytesIO(raw)).convert("L")
    bw = im.point(lambda v: 255 if v > 140 else 0)          # same level as coloring_threshold.py
    box = ImageOps.invert(bw).getbbox()
    if box:
        pad = 24
        box = (max(0, box[0]-pad), max(0, box[1]-pad), min(bw.width, box[2]+pad), min(bw.height, box[3]+pad))
        im = im.crop(box)
    im = im.point(lambda v: 255 if v > 140 else 0)            # pure black/white at full size
    im.thumbnail((512, 512), Image.LANCZOS)                     # downscale gives soft edges only
    return im

def main():
    os.makedirs(IMG, exist_ok=True)
    only = set(sys.argv[2:])
    data = {"vowel": VOWEL, "model": "Krea 2 Turbo (local, 8 steps)", "skipped": SKIPPED, "words": []}
    for word, src, opts in PLAN:
        entry = {"word": word, "source": src, "options": []}
        for n, (subj, why, scene) in enumerate(opts, 1):
            fn = f"{word}_{n}.png"
            if fn[:-4] in DROP:
                continue
            path = os.path.join(IMG, fn)
            entry["options"].append({"file": f"img/{fn}", "why": why})
            if os.path.exists(path) or (only and word not in only):
                continue
            style = STYLE.format(iso=SCENE if scene else ISO)
            if "solid black" in subj:   # dots/blots must stay filled
                style = style.replace("every enclosed shape left as blank white paper", "the named shape filled solid black, everything else blank white paper")
            if '"' in subj:   # the user asked for these exact printed letters
                style = style.replace("No lettering, words, numbers or text anywhere in the drawing.", "The quoted letters are the only text in the drawing.")
            prompt = subj + "." + style
            t = time.time()
            pid = post("/prompt", {"prompt": graph(prompt, random.randrange(2**32)), "client_id": f"cvc-{VOWEL}"})["prompt_id"]
            while True:
                time.sleep(2)
                h = json.loads(get("/history/" + pid))
                if pid in h and h[pid].get("outputs"):
                    break
                if pid in h and h[pid].get("status", {}).get("status_str") == "error":
                    raise SystemExit(f"render failed: {word} {n}: {h[pid]['status']}")
            o = h[pid]["outputs"]["10"]["images"][0]
            q = urllib.parse.urlencode({"filename": o["filename"], "subfolder": o["subfolder"], "type": o["type"]})
            finish(get("/view?" + q)).save(path, optimize=True)
            print(f"{fn}  {time.time()-t:.0f}s", flush=True)
        data["words"].append(entry)
    # Picks already made (latest choices file wins), shown in every browser.
    chs = [os.path.join(OUT, f) for f in ("choices-final.txt", "choices-round2.txt", "choices-round1.txt")]
    ch = next((c for c in chs if os.path.exists(c)), None)
    if ch:
        for line in open(ch):
            if line.startswith("PICK:"):
                data["picked"] = {i.rsplit("_", 1)[0]: i for i in line[5:].split()}
    with open(os.path.join(OUT, "data.json"), "w") as f:
        json.dump(data, f, indent=1)

if __name__ == "__main__":
    main()
