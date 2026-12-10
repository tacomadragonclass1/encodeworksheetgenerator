# Word bank audit: CVC, CCVC, CVCC (2026-12-10)

Source: `src/data/phonicsData.js` plus `src/data/clipartOverrides.json`.
The `.docx` files that `scripts/extract_assets.py` reads are no longer on disk,
so `phonicsData.js` is now the real source of truth. Edit it by hand, and don't re-run the extractor.

## 1. Short o (this round)

**In the bank with a picture (20):** box, chop, cop, dog, fox, frog, hop, hot, jog,
log, long, mom, mop, pond, pot, rob, shop, spot, stop, top.
(box, fox and mom have pictures but are **not in any word family**. See section 3.)

**In the bank without a picture (51), all rendered this round:**

| family | words |
|---|---|
| -ot | cot dot got jot lot not rot tot blot knot plot shot slot trot |
| -op | pop crop drop flop plop prop |
| -og | bog cog fog hog smog |
| -ob | bob cob job mob sob glob knob slob |
| -ong | gong song prong strong wrong |
| other lists | clock cloth (cl-), flock (fl-), slop (sl-), cross (cr-), frost (fr-), snob (sn-), bond fond (-nd), lost (-st), stomp chomp romp (-mp) |

**Not rendered; I recommend removing these from the bank:** `bong` (drug paraphernalia),
`gob` (British slang), `throng` (too obscure for K-1).

**Short o families missing entirely.** The words in bold were rendered this round as *proposed new words*.
Reject the word on the review page if you don't want it added.

| new family | CVC / CVCC / CCVC words |
|---|---|
| -ock | **dock lock rock sock block shock**, knock, smock (clock, flock already in cl-/fl-) |
| -ox | **ox**, box, fox (pictures already exist) |
| -od | **nod pod rod cod prod**, plod |
| -om | mom (picture exists), prom |
| -oss | **boss moss toss floss**, loss (cross already in cr-) |
| -ond | pond, bond, fond (already in -nd), blond |
| -ost | cost (lost, frost already in -st) |
| -oft | **soft**, loft |
| -oth | **moth broth** (cloth already in cl-) |
| -olf / -oll / -onk | **golf**, **doll**, **honk** |

Words missing from the existing families: `clog` (-og), `lob` (-ob). Both are concrete and easy to draw in round 2.

**Decodability flags (not errors; your call):** `knot`, `knob`, `knit` have a silent k, and
`wrong` has a silent w. `front` sits in fr- but its vowel isn't short o.

## 2. Other vowels: missing families (for later rounds)

Families that hold common CVC / CVCC words and don't exist yet.
Several of these words already have pictures (*italic* = a picture already in `public/images`).

| vowel | missing families (words) |
|---|---|
| short a | -ad (bad dad had mad pad sad glad), -ax (wax tax fax), -ash (cash dash mash rash crash flash smash splash trash), -ass (pass class glass grass), -ath (*bath* math path), -ask (mask task), -aft (raft) |
| short e | -eb (*web*), -ell (bell fell sell tell well yell shell smell spell), -ess (mess less dress press chess), -eck (deck *neck* peck check speck), -elt (belt melt), -elp (help yelp), -em (*gem* hem) |
| short i | -ib (bib rib crib), -im (dim *him* rim swim slim trim), -ix (*fix* *mix* six), -ick (kick lick pick sick tick brick chick click stick trick), -ish (dish *fish* wish), -ift (gift lift drift), -iss (hiss kiss miss) |
| short u | -ub (cub rub sub tub club scrub), -um (*gum* *hum* sum *yum* drum plum), -up (*cup* pup), -us (*bus* plus), -uff (cuff puff fluff stuff), -ush (hush mush rush blush *brush* crush), -ull (dull gull), -uzz (buzz fuzz), -unch (lunch bunch punch crunch munch) |

CVCC families already covered under Ending Blends / Nasal / Stop endings: -ack -ang -ank -est -end -ill
-ing -ink -uck -unk -ump -nd -ng -nk -nt -mp -st -lk.

## 3. Data problems found

1. **Orphan pictures.** 63 pictures exist for words that aren't in any family, so the generator
   can never offer them. The short-vowel ones: box fox mom fix mix him web gem neck gum hum
   yum bum cup bus. Adding the families above fixes them.
2. **The `au` pattern is malformed.** Its family name and display name contain the whole au word list
   ("au August author auto cause …"), and those au words aren't word entries at all.
   The pattern only holds the `aw` words.
3. **Words to reconsider for kindergarten:** bong, gob, drug, drunk, thug, spank, suck, kill,
   lube, abuse, crime.
4. `Pete` is capitalised, and `compete` / `delete` (multisyllable) sit in the 3-word -ete family.
5. `ow` mixes /ow/ (cow) and /ō/ (snow); `ea` mixes long e (leaf) and short e (bread).
   That's fine if it's intentional, but worth knowing when picking words.
