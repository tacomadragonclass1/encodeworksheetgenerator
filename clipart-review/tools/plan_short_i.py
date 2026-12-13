"""Short-i clipart render plan. Same shape as plan_short_u.py:
(word, source, [(subject_prompt, reasoning_sentence, scene?), ...])
source = "bank:<list>" (in the word bank, no picture yet) or "new:-ick" (proposed
addition from AUDIT.md section 2; reject the word on the page to keep it out).

Lessons carried over from short o / e / a / u:
- People prompts OPEN with the action and the feeling ("Ouch! A crying child ...");
  otherwise Krea2 draws a smiling kid standing still.
- "solid black" keeps small marks from vanishing at threshold.
- A big bold arrow at the part that IS the word worked well every round.
- No letters anywhere unless quoted (quotes get drawn as quote marks).
"""

C = "A cartoon child"

PLAN = [
 # ---------------- -it ----------------
 ("bit", "bank:-it", [
   ("A red apple with one big bite taken out of it, tooth marks around the bite", "Someone bit the apple.", False),
   ("A small puppy biting a slipper, playful face, little motion lines", "The puppy bit the slipper.", False)]),
 ("lit", "bank:-it", [
   ("A birthday cake with five lit candles, little flames on each", "The candles are lit.", False),
   ("A lamp switched on and lit up, bold light rays all around the bulb", "A lit lamp.", False)]),
 ("wit", "bank:-it", [
   ("A clever cartoon fox with a sly grin tapping its head with one paw, a light bulb above its head", "A clever, witty fox.", False),
   (f"{C} grinning with a clever idea, finger raised, a light bulb above the head", "Quick wit - a bright idea.", False)]),
 ("grit", "bank:-it", [
   (f"{C} gritting their teeth with a determined face, pushing a huge heavy boulder up a hill", "Grit means not giving up.", False),
   ("A close-up of a pile of tiny rough sand and gravel grit, a few small stones", "Grit is tiny bits of sand and stone.", False)]),
 ("knit", "bank:-it", [
   ("A grandmother knitting a scarf with two knitting needles and a ball of yarn, gentle smile", "Grandma knits a scarf.", False),
   ("Two knitting needles with a half-knitted scarf hanging from them and a ball of yarn", "Knitting needles and yarn.", False)]),
 ("split", "bank:-it", [
   ("A banana split in a long dish, a banana cut in half with three scoops of ice cream and a cherry", "A banana split!", False),
   ("A log split in two halves by an axe stuck in a chopping block", "A split log.", False),
   (f"{C} doing the splits on a mat, one leg forward and one leg back, a proud grin", "Doing the splits.", False)]),
 # ---------------- -in ----------------
 ("bin", "bank:-in", [
   ("A recycling bin with a bottle and a can going into it", "A recycling bin.", False),
   ("A plastic storage bin full of toy blocks", "A toy bin.", False)]),
 ("tin", "bank:-in", [
   ("A round metal tin of cookies with the lid off, cookies inside", "A cookie tin.", False),
   ("A tin can with a label with no lettering", "A tin can.", False)]),
 ("grin", "bank:-in", [
   (f"{C} with a huge wide toothy grin from ear to ear", "A big grin.", False),
   ("A cartoon cat with a huge wide mischievous grin", "A grinning cat.", False)]),
 ("shin", "bank:-in", [
   (f"{C} pointing at their own shin on the front of the lower leg, a big bold arrow pointing at the shin", "Your shin is the front of your leg.", False),
   ("A soccer player wearing shin guards, a big bold arrow pointing at one shin guard", "Shin guards protect your shins.", False)]),
 ("thin", "bank:-in", [
   ("A very thin tall pencil next to a fat round crayon, a bold arrow pointing at the thin pencil", "Thin vs fat.", False),
   ("A very thin snake next to a fat round snake, a bold arrow pointing at the thin one", "A thin snake.", False)]),
 # ---------------- -ig ----------------
 ("fig", "bank:-ig", [
   ("A whole fig fruit next to a fig cut in half showing seeds inside", "A fig.", False),
   ("A fig tree branch with big leaves and two figs hanging", "Figs on a branch.", False)]),
 ("jig", "bank:-ig", [
   (f"{C} dancing a happy jig, kicking one leg up, arms swinging, music notes floating", "Dancing a jig.", False),
   ("A cartoon leprechaun dancing a jig with music notes floating", "A leprechaun's jig.", False)]),
 ("rig", "bank:-ig", [
   ("A big oil rig standing in the sea on tall legs", "An oil rig.", True),
   ("A big semi truck big rig with a long trailer", "A big rig truck.", False)]),
 ("twig", "bank:-ig", [
   ("A small twig with two little leaves", "A twig.", False),
   ("A little bird carrying a twig in its beak to build a nest", "A bird with a twig.", False)]),
 # ---------------- -ip ----------------
 ("nip", "bank:-ip", [
   ("A small crab nipping a surprised person's toe with its claw, little impact stars", "A crab nips a toe.", False),
   ("A puppy gently nipping at a child's sleeve, playful", "A puppy nips.", False)]),
 ("drip", "bank:-ip", [
   ("A kitchen faucet with one big water drop dripping from it, a bold arrow pointing at the drip", "A drip from the faucet.", False),
   ("An ice cream cone melting, drips running down the cone", "Ice cream drips.", False)]),
 ("grip", "bank:-ip", [
   (f"{C} gripping a monkey bar tightly with both hands, hanging, determined face", "Grip the bars!", False),
   ("A hand gripping a baseball bat handle tightly", "A tight grip.", False)]),
 ("ship", "bank:-ip", [
   ("A big ship sailing on the ocean waves", "A ship.", False),
   ("A pirate ship with sails and a flag", "A pirate ship.", False)]),
 ("whip", "bank:-ip", [
   ("A whisk whipping cream in a bowl, fluffy whipped cream peaks", "Whipping cream.", False),
   ("A big swirl of whipped cream on top of a cup of hot cocoa", "Whipped cream.", False)]),
 # ---------------- -id ----------------
 ("bid", "bank:-id", [
   ("A person at an auction holding up a numbered paddle with no lettering, an auctioneer with a gavel", "Making a bid.", False),
   ("A cartoon child raising a hand high with an eager face at a toy sale, a seller holding up a teddy bear", "Bidding on a teddy bear.", False)]),
 ("did", "bank:-id", [
   (f"{C} proudly holding up a finished drawing with a big smile, arms raised", "'I did it!'", False),
   (f"{C} cheering at the top of a climbing wall, fist raised high", "'I did it!' at the top.", False)]),
 ("hid", "bank:-id", [
   (f"{C} hiding behind a curtain with only feet and a giggling face peeking out", "She hid behind the curtain.", False),
   ("A cat hiding inside a cardboard box with only its eyes and ears peeking out", "The cat hid in the box.", False)]),
 ("kid", "bank:-id", [
   ("A happy cartoon kid waving hello", "A kid.", False),
   ("A baby goat kid jumping playfully", "A kid is also a baby goat.", False)]),
 ("rid", "bank:-id", [
   (f"{C} throwing an old broken toy into a trash can, a relieved face", "Getting rid of junk.", False),
   (f"{C} sweeping a pile of dust out the door with a broom", "Getting rid of the dust.", False)]),
 ("grid", "bank:-id", [
   ("A tic-tac-toe grid with three X marks and two O marks", "A tic-tac-toe grid.", False),
   ("A square grid of graph paper squares with one square filled solid black", "A grid.", False)]),
 ("skid", "bank:-id", [
   ("A cartoon bike skidding to a stop, long black skid marks behind the back wheel, dust puff", "Skidding on a bike.", False),
   ("A cartoon car skidding sideways with long skid marks, motion lines", "A car skids.", False)]),
 ("slid", "bank:-id", [
   (f"{C} sliding down a big playground slide, arms up, gleeful face, motion lines", "She slid down the slide.", False),
   (f"{C} sliding across a shiny floor in socks, arms out, laughing", "He slid across the floor.", False)]),
 # ---------------- -ill ----------------
 ("bill", "bank:-ill", [
   ("A duck with a big bill, a bold arrow pointing at the bill", "A duck's bill.", False),
   ("A toucan with a huge bill, a bold arrow pointing at the bill", "A toucan's big bill.", False)]),
 ("dill", "bank:-ill", [
   ("A big dill pickle in a jar with sprigs of dill", "A dill pickle.", False),
   ("A sprig of feathery dill herb", "Dill herb.", False)]),
 ("fill", "bank:-ill", [
   (f"{C} filling a glass with water from a jug, the glass almost full", "Filling a glass.", False),
   (f"{C} filling a bucket with sand on the beach using a little shovel", "Filling a bucket.", False)]),
 ("hill", "bank:-ill", [
   ("A round green hill with a little tree on top and a sun behind", "A hill.", True),
   (f"{C} rolling down a grassy hill, laughing, motion lines", "Rolling down the hill.", True)]),
 ("mill", "bank:-ill", [
   ("An old windmill with big sails", "A windmill.", True),
   ("An old water mill with a big wooden water wheel turning in a stream", "A water mill.", True)]),
 ("pill", "bank:-ill", [
   ("A small round pill and a capsule next to a glass of water", "A pill.", False),
   ("A cartoon nurse handing a small pill and a cup of water to a smiling child", "Taking a pill from the nurse.", False)]),
 ("will", "bank:-ill", [
   (f"{C} with a determined face tying their shoe laces, focused", "'I will do it myself!'", False),
   (f"{C} looking up at a tall slide with a brave determined face, fists clenched", "'I will go down the big slide.'", False)]),
 ("chill", "bank:-ill", [
   (f"{C} shivering with chattering teeth, hugging themselves, little snowflakes around", "A chill - shivering cold.", False),
   (f"{C} relaxing in a beach chair with sunglasses and a drink, calm smile", "Chill out.", False)]),
 ("drill", "bank:-ill", [
   ("A power drill tool with its drill bit", "A drill.", False),
   ("A cartoon builder drilling a hole in a wall with a power drill, little dust puff", "Drilling a hole.", False)]),
 ("grill", "bank:-ill", [
   ("A barbecue grill with burgers and hot dogs cooking, smoke rising", "A grill.", False),
   ("A dad flipping burgers on a grill with a spatula, smiling", "Grilling burgers.", False)]),
 ("skill", "bank:-ill", [
   (f"{C} juggling three balls with a proud focused face", "Juggling is a skill.", False),
   (f"{C} riding a bike with no training wheels for the first time, proud face", "A new skill.", False)]),
 ("still", "bank:-ill", [
   (f"{C} standing perfectly still as a statue in a freeze game, eyes wide, arms out", "Freeze! Stand still.", False),
   ("A calm still lake with a perfect reflection of a tree and mountain", "A still lake.", True)]),
 ("thrill", "bank:-ill", [
   ("Cartoon children screaming with joy on a roller coaster going down a big drop, arms up", "A thrill ride!", False),
   (f"{C} on a zip line with a thrilled excited face, motion lines", "The thrill of a zip line.", False)]),
 # ---------------- -ing ----------------
 ("bring", "bank:-ing", [
   ("A dog bringing a newspaper to its owner in its mouth, wagging tail", "The dog brings the paper.", False),
   (f"{C} bringing an apple to the teacher, both smiling", "Bringing an apple to the teacher.", False)]),
 ("cling", "bank:-ing", [
   ("A baby koala clinging to its mother's back", "A koala clings.", False),
   ("A little monkey clinging to a branch with arms and legs, hanging", "A clinging monkey.", False)]),
 ("fling", "bank:-ing", [
   (f"{C} flinging a frisbee far, arm stretched out, motion lines", "Flinging a frisbee.", False),
   ("A catapult flinging a ball through the air, curved motion line", "A catapult flings a ball.", False)]),
 ("sling", "bank:-ing", [
   (f"{C} with an arm in a sling, a brave little smile", "An arm in a sling.", False),
   ("A slingshot made of a forked stick and a rubber band", "A slingshot.", False)]),
 ("spring", "bank:-ing", [
   ("A metal coil spring", "A spring.", False),
   ("A springtime scene with flowers blooming, a bird, and a small tree with blossoms", "Springtime.", True),
   ("A jack-in-the-box clown springing out on a big coil spring", "Springing up.", False)]),
 ("sting", "bank:-ing", [
   ("A bee with its stinger, a bold arrow pointing at the stinger", "A bee's sting.", False),
   ("Ouch! A crying cartoon child holding a sore arm where a bee just stung, a small bee flying away", "A bee sting - ouch!", False)]),
 ("string", "bank:-ing", [
   ("A ball of string unrolling, a long loose string trailing", "A ball of string.", False),
   ("A kitten playing with a long piece of string", "A kitten with a string.", False)]),
 ("thing", "bank:-ing", [
   ("A mystery box with a big question mark on it and a strange thing peeking out", "What is that thing?", False),
   (f"{C} holding up a strange odd-shaped gadget with a puzzled face and a question mark", "What is this thing?", False)]),
 # ---------------- -ink ----------------
 ("link", "bank:-ink", [
   ("A chain of three big links joined together, a bold arrow pointing at one link", "A chain link.", False),
   ("A paper chain made of linked paper loops", "Paper chain links.", False)]),
 ("mink", "bank:-ink", [
   ("A mink, a small sleek furry animal with a long body, sitting on a rock by a stream", "A mink.", False),
   ("A mink peeking out of a hole by the river", "A mink by the river.", False)]),
 ("pink", "bank:-ink", [
   ("A flamingo standing on one leg, a pink crayon beside it", "Flamingos are pink.", False),
   (f"{C} coloring a pig with a crayon, a pink crayon in hand", "Coloring a pig pink.", False)]),
 ("rink", "bank:-ink", [
   ("Cartoon children ice skating on an ice rink with a rail around it", "An ice rink.", True),
   (f"{C} ice skating happily on a rink, arms out for balance", "Skating at the rink.", False)]),
 ("wink", "bank:-ink", [
   (f"{C} winking one eye closed with a cheeky grin and a thumbs up", "A wink.", False),
   ("A cartoon owl winking one eye", "A winking owl.", False)]),
 ("blink", "bank:-ink", [
   (f"{C} blinking, eyes shut tight, small motion lines around the eyes", "Blink!", False),
   ("Two side-by-side faces of the same child: eyes open, then eyes closed, an arrow between", "Open, closed - a blink.", False)]),
 ("drink", "bank:-ink", [
   (f"{C} drinking a glass of milk, eyes closed, happy", "Drinking milk.", False),
   (f"{C} drinking from a juice box through a straw", "A drink.", False)]),
 ("shrink", "bank:-ink", [
   ("Three sweaters in a row getting smaller and smaller, arrows between them", "Shrink - getting smaller.", False),
   ("A big balloon next to the same balloon shrunk small and wrinkly, an arrow between", "The balloon shrinks.", False)]),
 ("stink", "bank:-ink", [
   (f"{C} holding their nose with a disgusted face next to a stinky trash can with wavy stink lines", "Phew! It stinks.", False),
   ("A skunk with wavy stink lines rising, a fly buzzing around", "A stinky skunk.", False)]),
 ("think", "bank:-ink", [
   (f"{C} thinking hard with a finger on the chin, eyes looking up, a thought bubble above the head", "Thinking.", False),
   ("A cartoon owl thinking with a wing on its chin and a thought bubble", "A thinking owl.", False)]),
 # ---------------- beginning blends ----------------
 ("click", "bank:cl-", [
   ("A computer mouse with a finger clicking its button, small click lines", "Click the mouse.", False),
   ("A seat belt buckle clicking shut, small click lines", "Click! Buckle up.", False)]),
 ("cliff", "bank:cl-", [
   ("A tall rocky cliff over the sea with a lighthouse on top", "A cliff.", True),
   ("A mountain goat standing on the edge of a steep cliff", "A goat on a cliff.", False)]),
 ("clip", "bank:cl-", [
   ("A paper clip holding two sheets of paper together", "A paper clip.", False),
   ("A hair clip shaped like a bow", "A hair clip.", False),
   ("A clothespin clip on a washing line holding a sock", "A clip on the line.", False)]),
 ("slim", "bank:sl-", [
   ("A slim tall vase next to a wide round vase, a bold arrow pointing at the slim one", "Slim vs wide.", False),
   ("A slim greyhound dog standing, side view", "A slim dog.", False)]),
 ("slit", "bank:sl-", [
   ("A piggy bank with a coin going into the slit on top, a bold arrow pointing at the slit", "The coin slit.", False),
   ("A mailbox slot slit in a front door with a letter going through", "A mail slit.", False)]),
 ("brick", "bank:br-", [
   ("A single brick", "A brick.", False),
   ("A brick wall with a small bird on top", "A brick wall.", False)]),
 ("grim", "bank:gr-", [
   ("A grim, gloomy grumpy man with a deep frown under a dark rain cloud", "A grim face.", False),
   (f"{C} with a grim serious face looking at a broken vase on the floor", "A grim moment.", False)]),
 ("trick", "bank:tr-", [
   ("A magician pulling a rabbit out of a top hat, sparkles", "A magic trick.", False),
   ("A dog doing a trick, standing on its back legs to beg for a treat", "A dog trick.", False)]),
 ("trim", "bank:tr-", [
   ("A barber trimming a child's hair with scissors, little hair bits falling", "A hair trim.", False),
   ("A gardener trimming a bush with big hedge clippers", "Trimming a bush.", False)]),
 ("skin", "bank:sk-", [
   ("A banana with its skin half peeled", "Banana skin.", False),
   (f"{C} putting sunscreen lotion on the skin of their arm, a bold arrow pointing at the arm", "Skin needs sunscreen.", False)]),
 ("stick", "bank:st-", [
   ("A dog carrying a big stick in its mouth, wagging tail", "A dog with a stick.", False),
   ("A long bent tree stick", "A stick.", False)]),
 ("strip", "bank:str-", [
   ("A long paper strip curled at one end", "A strip of paper.", False),
   ("A comic strip of three empty square panels in a row", "A comic strip.", False)]),
 ("drift", "bank:dr-", [
   ("A small boat drifting on calm water, wavy lines, no one rowing", "A boat drifts.", False),
   ("A big snow drift piled against a house, a child's sled beside it", "A snow drift.", True)]),
 # ---------------- -nt / -mp / -st / -lk ----------------
 ("hint", "bank:-nt", [
   (f"{C} whispering a hint into a friend's ear during a guessing game, a question mark above", "Whispering a hint.", False),
   ("A treasure hunt clue card with an arrow and a small drawing of a tree", "A hint card.", False)]),
 ("lint", "bank:-nt", [
   ("A lint roller rolling over a sweater picking up fuzz", "A lint roller.", False),
   ("A hand pulling a fluffy piece of lint out of a dryer lint trap", "Dryer lint.", False)]),
 ("mint", "bank:-nt", [
   ("A round peppermint candy with a swirl", "A mint.", False),
   ("A sprig of mint leaves", "Mint leaves.", False)]),
 ("imp", "bank:-mp", [
   ("A small mischievous cartoon imp with little horns and a pointed tail, grinning", "An imp.", False),
   ("A cheeky little cartoon goblin imp sticking out its tongue", "A cheeky imp.", False)]),
 ("limp", "bank:-mp", [
   (f"{C} limping with one foot in a cast, using a crutch, brave face", "Limping on a sore foot.", False),
   ("A dog limping on three legs with one paw bandaged", "A limping dog.", False)]),
 ("shrimp", "bank:-mp", [
   ("A cartoon shrimp with long antennae, curled body", "A shrimp.", False),
   ("A plate of cooked shrimp with a lemon slice", "A plate of shrimp.", False)]),
 ("fist", "bank:-st", [
   ("A closed hand making a fist, a bold arrow pointing at it", "A fist.", False),
   ("Two cartoon children bumping fists, little sparkles", "A fist bump.", False)]),
 ("list", "bank:-st", [
   ("A shopping list on a notepad with wavy scribble lines and check marks, a pencil beside it", "A list.", False),
   (f"{C} checking items off a checklist on a clipboard with a pencil", "Checking a list.", False)]),
 ("mist", "bank:-st", [
   ("A spray bottle misting a plant with a fine mist of tiny dots", "Misting a plant.", False),
   ("A misty morning field with soft fog lines drifting over a fence", "Morning mist.", True)]),
 ("twist", "bank:-st", [
   (f"{C} twisting the lid off a jar with a straining face, curved arrows around the lid", "Twist the lid.", False),
   ("A twisted soft pretzel", "A twisty pretzel.", False)]),
 ("wrist", "bank:-st", [
   ("A child's arm wearing a wristwatch, a big bold arrow pointing at the wrist", "Your wrist.", False),
   (f"{C} pointing at their own wrist wearing a bracelet, a bold arrow pointing at the wrist", "The wrist.", False)]),
 ("silk", "bank:-lk", [
   ("A silkworm on a mulberry leaf with a silky cocoon beside it", "Silkworms make silk.", False),
   ("A soft silk scarf flowing in the wind", "A silk scarf.", False)]),
 # ---------------- proposed NEW words ----------------
 ("bib", "new:-ib", [
   ("A baby wearing a bib with food on it, sitting in a high chair, messy happy face", "A baby's bib.", False),
   ("A baby bib with ties", "A bib.", False)]),
 ("rib", "new:-ib", [
   ("A plate of barbecue ribs", "Ribs to eat.", False),
   ("A friendly cartoon skeleton pointing at its own rib cage, a bold arrow pointing at one rib", "Your ribs.", False)]),
 ("crib", "new:-ib", [
   ("A baby sleeping in a crib with a mobile above", "A crib.", False),
   ("An empty baby crib with a teddy bear inside", "A baby crib.", False)]),
 ("dim", "new:-im", [
   ("A lamp with a very faint dim glow in a dark room, a hand turning the dimmer knob down", "A dim light.", False),
   ("Two light bulbs side by side, one bright with big rays and one dim with tiny rays, a bold arrow pointing at the dim one", "Bright vs dim.", False)]),
 ("rim", "new:-im", [
   ("A basketball hoop with a ball rolling around the rim, a bold arrow pointing at the rim", "The hoop's rim.", False),
   ("A cup of cocoa with a bold arrow pointing at its rim", "The rim of a cup.", False)]),
 ("six", "new:-ix", [
   ("Six round apples in a neat row", "Six apples.", False),
   ("A dice showing six dots filled solid black", "Six on a die.", False)]),
 ("kick", "new:-ick", [
   (f"{C} kicking a soccer ball hard, leg swinging, motion lines behind the ball", "Kick the ball!", False),
   ("A karate kid doing a high kick, motion lines", "A karate kick.", False)]),
 ("lick", "new:-ick", [
   (f"{C} licking an ice cream cone with a big happy face", "Licking ice cream.", False),
   ("A puppy licking a child's face, the child giggling", "A puppy lick.", False)]),
 ("pick", "new:-ick", [
   (f"{C} picking a big red strawberry in a strawberry patch with a basket", "Picking strawberries.", False),
   (f"{C} picking up a toy from the floor and putting it in a toy box", "Pick up your toys.", False)]),
 ("sick", "new:-ick", [
   (f"{C} sick in bed with a thermometer in the mouth, an ice pack on the head, a sad tired face", "Sick in bed.", False),
   ("A sick cartoon teddy bear in bed with a scarf and a cup of soup", "A sick teddy.", False)]),
 ("tick", "new:-ick", [
   ("A wall clock with tick tock sound lines around it", "Tick tock goes the clock.", False),
   ("A big check mark tick on a worksheet", "A tick mark.", False)]),
 ("chick", "new:-ick", [
   ("A baby chick hatching out of an egg shell", "A chick hatches.", False),
   ("A fluffy baby chick standing", "A chick.", False)]),
 ("dish", "new:-ish", [
   ("A dish full of spaghetti", "A dish of spaghetti.", False),
   (f"{C} washing a dish at the sink with bubbles", "Washing a dish.", False)]),
 ("wish", "new:-ish", [
   (f"{C} blowing out birthday candles with eyes closed making a wish, sparkles", "Make a wish!", False),
   (f"{C} blowing a dandelion and making a wish, seeds floating away", "A dandelion wish.", False),
   (f"{C} looking up at a shooting star with hands clasped, wishing", "Wish on a star.", True)]),
 ("gift", "new:-ift", [
   ("A wrapped gift box with a big bow", "A gift.", False),
   (f"{C} handing a wrapped gift to a friend, both smiling", "Giving a gift.", False)]),
 ("lift", "new:-ift", [
   ("A strong cartoon dad lifting a child high in the air, both laughing", "Dad lifts me up.", False),
   ("A forklift lifting a stack of boxes", "A forklift lifts boxes.", False),
   (f"{C} lifting a big box with a straining face, bent knees", "Lifting a big box.", False)]),
 ("hiss", "new:-iss", [
   ("A cartoon snake hissing with its tongue out, wavy hiss lines", "Sss - a snake hisses.", False),
   ("An angry cat hissing with an arched back, puffed tail and open mouth", "A hissing cat.", False)]),
 ("kiss", "new:-iss", [
   ("A mother kissing a baby's cheek, little hearts floating", "A kiss on the cheek.", False),
   (f"{C} blowing a kiss with one hand, little hearts floating", "Blowing a kiss.", False)]),
 ("miss", "new:-iss", [
   ("A basketball bouncing off the rim and missing the hoop, a child with a disappointed face", "A miss!", False),
   (f"{C} swinging a bat and missing the ball, the ball flying past, surprised face", "Missing the ball.", False)]),
]

SKIPPED = {
  "din": "too obscure for K-1; removed from the word bank (user's call)",
  "kin": "too obscure for K-1; removed from the word bank (user's call)",
  "sin": "religious; removed from the word bank (user's call)",
  "kill": "flagged in AUDIT.md; removed from the word bank (user's call)",
  "brink": "too obscure for K-1; removed from the word bank (user's call)",
  "stint": "too obscure for K-1; removed from the word bank (user's call)",
}
DROP = set()

# ---- round 2 (after the user's round-1 picks, short-i/choices-round1.txt) ----
NOPIC = "split nip did dill will skill sting thing mink silk hiss".split()
SKIPPED.update({w: "kept as a word, no picture (user's call)" for w in NOPIC})
ROUND2 = {
 "bit": [
   ("A cartoon dog biting the leg of a mailman's trousers, the mailman with a startled yelling face, a mail bag on his shoulder and letters flying, motion lines", "Dog biting the mailman's leg.", False),
   ("A funny scene of a small angry cartoon dog clamped onto a mailman's pant leg with its teeth, the mailman in a cap hopping and yelling, letters flying out of his bag", "Small dog clamped on his pant leg.", False),
   ("A startled cartoon mailman with a cap and mail bag running away while a scruffy dog bites his trouser leg, letters scattering, motion lines", "Running mailman, dog biting.", False)],
 "knit": [
   ("A smiling grandmother sitting in a wooden rocking chair knitting a long scarf with two knitting needles, a ball of yarn on the floor beside the chair", "Grandma knitting in a rocking chair.", False),
   ("A kind grandmother with glasses rocking in a rocking chair, knitting with two needles, the scarf hanging down onto her lap, a ball of yarn at her feet", "Glasses, rocking chair, scarf on her lap.", False),
   ("A happy grandmother knitting in a rocking chair, a cat playing with the ball of yarn at the foot of the chair", "Rocking chair, cat with the yarn.", False)],
 "drip": [
   ("A kitchen faucet with two round water drops falling from the spout, one just leaving the spout and one lower down, drops filled solid black", "Faucet, two drops falling.", False),
   ("A sink faucet with exactly two water drops dripping from the spout, drops filled solid black, small splash lines in the sink below", "Two drops and a little splash.", False),
   ("A big close-up of a water faucet spout with two teardrop-shaped water drops dripping down, drops filled solid black", "Close-up of the spout, two drops.", False)],
 "whip": [
   ("A cartoon cowboy with a cowboy hat and boots cracking a long leather whip above his head, the whip curling in the air with a crack burst at the tip", "Cowboy cracking a whip.", False),
   ("A coiled cowboy leather whip with a wooden handle", "A coiled cowboy whip.", False),
   ("A friendly cartoon cowgirl in a cowboy hat swinging a long leather whip in a big loop, motion lines, a crack burst at the tip", "Cowgirl swinging a whip.", False)],
 "click": [
   (f"{C} sitting in a car seat buckling the car seat harness buckle, the two metal tongues clicking into the buckle at the child's tummy, small click lines", "Car seat buckle clicking shut.", False),
   ("A close-up of a child's car seat harness buckle, two metal tongues snapping into the buckle, small click lines around it", "Close-up of the car seat buckle.", False),
   ("A baby sitting in a car seat with the five-point harness straps buckled at the tummy, small click lines at the buckle, a bold arrow pointing at the buckle", "Baby in car seat, arrow at the buckle.", False)],
 "slim": [
   ("A very tall skinny goofy cartoon man in a striped shirt, round glasses and a bobble hat, his belt cinched super tight making his waist very slim, a big grin", "Tall striped-shirt guy, belt cinched super tight.", False),
   ("A funny tall lanky cartoon man with glasses, a striped shirt and a pom pom hat pulling his belt very tight so his middle is pinched super slim like an hourglass, a silly face", "Pulling the belt tight, hourglass middle.", False),
   ("A goofy beanpole cartoon man in a red and white striped shirt and bobble hat, round glasses, his waist cinched in super thin by a tight belt, comic squeeze lines at the waist", "Squeeze lines at the waist.", False)],
 "brick": [
   ("A brick wall", "A brick wall, nothing on top.", False),
   ("A short brick wall seen from the front, neat rows of bricks", "Neat rows of bricks.", False)],
 "fist": [
   ("A closed hand making a fist facing straight toward the viewer, knuckles in front, front view", "Fist facing the camera.", False),
   ("A cartoon child punching a fist straight toward the viewer, the big fist close up in the front, motion lines, a determined face", "Fist punching toward you.", False),
   ("A front view of a fist bump coming toward the viewer, knuckles facing forward, little sparkles", "Fist bump toward the viewer.", False)],
 "six": [
   ("A single big dice face seen straight on, a square with rounded corners and six round dots filled solid black arranged in two columns of three", "One die face: six dots, two columns of three.", False),
   ("A big square dice face, front view, exactly six solid black dots in two straight vertical columns of three dots each", "Two straight columns of three.", False)],
}
PLAN = [(w, src, opts + ROUND2.get(w, [])) for w, src, opts in PLAN if w not in SKIPPED]
DROP |= {f"{w}_{n}" for w in ("bit", "knit", "whip", "click", "slim", "brick", "fist", "six") for n in (1, 2)} | {"drip_1"}

# slim_3..5 drew a plain skinny man - Krea2 dropped the cinched belt. Lead with the squeeze.
SLIM2 = [
   ("Squeeze! A belt pulled super tight around a funny tall cartoon man's waist, pinching his middle into a tiny thin hourglass waist, his chest and hips puffing out above and below the belt, comic squeeze lines at the belt, striped shirt, bobble hat and round glasses, a silly grin", "Belt first: hourglass pinch, squeeze lines.", False),
   ("A goofy tall cartoon man in a striped shirt and bobble hat tugging the end of his belt with both hands, the belt cinched so tight his waist is pinched tiny like an hourglass, comic squeeze lines, round glasses, a silly strained grin", "Tugging the belt with both hands.", False),
   ("A cartoon man shaped like an hourglass, a tiny pinched waist where a tight belt is cinched, puffy striped shirt above, baggy pants below, a bobble hat and round glasses, a big goofy grin, a bold arrow pointing at the tiny waist", "Hourglass man, arrow at the waist.", False)]
PLAN = [(w, src, opts + (SLIM2 if w == "slim" else [])) for w, src, opts in PLAN]
DROP |= {"drip_4"}
