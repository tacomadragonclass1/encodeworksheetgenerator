"""Short-u clipart render plan. Same shape as plan_short_a.py:
(word, source, [(subject_prompt, reasoning_sentence, scene?), ...])
source = "bank:<list>" (in the word bank, no picture yet) or "new:-ub" (proposed
addition from AUDIT.md section 2; reject the word on the page to keep it out).

Lessons carried over from short o / e / a:
- People prompts OPEN with the action and the facial expression.
- "solid black" keeps small marks (dots, bumps, spots) from vanishing at threshold.
- A bold arrow pointing at the part that IS the word worked well (wax, grass).
- No letters anywhere unless quoted.
"""

C = "A cartoon child"

PLAN = [
 # ---------------- -ut ----------------
 ("but", "bank:-ut", [
   (f"{C} reaching for a cookie jar with an eager face, but a parent's hand is gently stopping the child's hand", "'I wanted a cookie, but...' - a wish that gets stopped.", False),
   (f"{C} in a raincoat looking sad at a window with rain falling outside, a ball and a bike waiting by the door", "'I want to play, but it is raining.'", False)]),
 ("gut", "bank:-ut", [
   (f"{C} patting their round full tummy with both hands after a big meal, a satisfied smile, an empty plate on the table", "Your gut is your tummy.", False),
   ("A cartoon bear lying on its back rubbing its big round belly, a satisfied face, an empty honey pot beside it", "A bear rubbing its full gut.", False)]),
 ("jut", "bank:-ut", [
   ("A tall cliff with one big rock ledge jutting far out over the sea, a bold arrow pointing at the ledge", "A rock that juts out.", True),
   ("A wooden pier jutting out into a lake, a bold arrow pointing along the pier", "A pier juts out into the water.", True)]),
 ("rut", "bank:-ut", [
   ("A muddy dirt road with two deep wheel ruts running along it, a bold arrow pointing at one rut", "Ruts are deep wheel tracks in mud.", True),
   ("A wagon wheel stuck deep in a muddy rut, a farmer pushing the wagon with a straining face", "A wheel stuck in a rut.", False)]),
 ("shut", "bank:-ut", [
   (f"{C} pushing a door shut with both hands, a bold arrow showing the door closing", "Shutting the door.", False),
   ("A cartoon child with eyes squeezed shut and a big grin, hands over the eyes, counting in hide and seek", "Eyes shut tight.", False),
   ("A cartoon turtle shut inside its shell, only the shell showing, a closed box beside it", "Shut in its shell.", False)]),
 ("strut", "bank:-ut", [
   ("A proud rooster strutting with its chest puffed out and head high, little motion lines at its feet", "A rooster struts.", False),
   (f"{C} strutting with a cool proud face, chest out, wearing sunglasses, little motion lines at the feet", "Strutting like you're cool.", False),
   ("A proud peacock strutting with its tail fanned out", "A peacock struts.", False)]),
 # ---------------- -un ----------------
 ("nun", "bank:-un", [
   ("A smiling nun in a habit and veil holding a small book", "A nun.", False),
   ("A kind smiling nun in a habit waving hello", "A friendly nun.", False)]),
 ("pun", "bank:-un", [
   (f"{C} laughing hard at a slice of cheese wearing a tiny crown, a silly grin", "A cheesy joke - puns are silly word jokes.", False),
   ("Two cartoon children laughing together, one pointing at a cartoon cow on the moon, both giggling", "Kids laughing at a silly joke.", False)]),
 ("spun", "bank:-un", [
   ("A spinning top spinning on a table with curved spin lines around it", "The top spun.", False),
   (f"{C} spinning in a circle with arms out and a dizzy happy face, curved spin lines all around", "She spun around.", False)]),
 ("stun", "bank:-un", [
   (f"{C} with a stunned amazed face, jaw dropped and eyes wide, staring at a huge birthday cake", "Stunned!", False),
   ("A cartoon bird that just bumped into a window, sitting dazed with little stars circling its head", "A stunned bird with stars.", False)]),
 # ---------------- -ug ----------------
 ("jug", "bank:-ug", [
   ("A big jug of milk with a handle", "A jug.", False),
   ("A clay water jug with a handle, a little water pouring out of its spout into a cup", "Pouring from a jug.", False)]),
 ("lug", "bank:-ug", [
   (f"{C} lugging a huge heavy suitcase with both hands, leaning back with a straining face, sweat drops", "Lugging a heavy suitcase.", False),
   ("An ant lugging a giant crumb much bigger than itself, effortful face", "An ant lugs a big crumb.", False)]),
 ("mug", "bank:-ug", [
   ("A coffee mug with steam rising out of it", "A mug.", False),
   ("A big mug of hot cocoa with marshmallows on top and a little steam", "A mug of hot cocoa.", False)]),
 ("tug", "bank:-ug", [
   ("Two teams of cartoon children in a tug of war pulling a rope, leaning back with straining faces", "Tug of war.", False),
   ("A puppy tugging on a sock with its teeth, determined face, motion lines", "A puppy tugs a sock.", False),
   ("A small tugboat pulling a big ship with a rope", "A tugboat.", False)]),
 ("plug", "bank:-ug", [
   ("An electric plug with two prongs and its cord", "A plug.", False),
   (f"{C} pulling a plug out of a bathtub drain, water swirling down", "Pulling the bath plug.", False)]),
 ("shrug", "bank:-ug", [
   (f"{C} shrugging, both shoulders raised and both palms turned up, eyebrows raised, a small question mark above the head", "A shrug - 'I don't know.'", False),
   ("A cartoon puppy shrugging with both paws turned up and a puzzled face", "A shrugging puppy.", False)]),
 ("snug", "bank:-ug", [
   (f"{C} snug in bed under a thick blanket up to the chin, a teddy bear tucked in too, a cozy sleepy smile", "Snug in bed.", False),
   ("A kitten curled up snug inside a knitted hat, sleeping", "A kitten snug in a hat.", False),
   ("A bug snug in a little rug, rolled up with only its smiling head poking out", "Snug as a bug in a rug!", False)]),
 # ---------------- -ud ----------------
 ("bud", "bank:-ud", [
   ("A flower stem with one small closed flower bud at the top and two leaves, a bold arrow pointing at the bud", "A flower bud.", False),
   ("A branch with little leaf buds and one flower bud just starting to open", "Buds on a branch.", False)]),
 ("dud", "bank:-ud", [
   ("A firework rocket lying on the ground with a tiny puff of smoke, it didn't go off, a disappointed child looking at it", "A dud - it didn't work.", False),
   (f"{C} holding a flat party popper with only a tiny limp ribbon drooping out, a disappointed face", "A dud party popper.", False)]),
 ("spud", "bank:-ud", [
   ("A cartoon potato with a happy face", "A spud is a potato.", False),
   ("A pile of potatoes in a basket with one held up", "Spuds in a basket.", False)]),
 ("stud", "bank:-ud", [
   ("A soccer cleat boot turned upside down showing its studs, a bold arrow pointing at one stud", "Studs on a soccer boot.", False),
   ("A small round stud earring", "A stud earring.", False)]),
 ("thud", "bank:-ud", [
   ("A big heavy book falling flat on the floor with a thud, impact lines and dust puff", "Thud! A heavy book lands.", False),
   ("A big round watermelon dropping onto the ground with a thud, impact lines and a small dust cloud", "A melon lands with a thud.", False)]),
 # ---------------- -uck ----------------
 ("buck", "bank:-uck", [
   ("A buck deer with big antlers standing proudly", "A buck is a male deer.", False),
   ("A bucking horse kicking its back legs up high, a cowboy holding on", "A bucking horse.", False)]),
 ("luck", "bank:-uck", [
   ("A four-leaf clover", "A four-leaf clover for luck.", False),
   (f"{C} with crossed fingers on both hands and a hopeful face", "Fingers crossed for luck.", False),
   ("A horseshoe hanging over a door, open end up", "A lucky horseshoe.", False)]),
 ("muck", "bank:-uck", [
   ("A happy pig rolling in thick muck in a pigpen, splashes of mud", "A pig in the muck.", False),
   (f"{C} in rain boots stuck in thick muck in a muddy field, surprised face", "Stuck in the muck.", True)]),
 ("puck", "bank:-uck", [
   ("A hockey puck on the ice next to a hockey stick", "A hockey puck.", False),
   (f"{C} in skates hitting a hockey puck with a stick, motion lines behind the puck", "Hitting the puck.", False)]),
 ("tuck", "bank:-uck", [
   ("A parent tucking a sleepy child into bed, pulling the blanket up", "Tucking in at bedtime.", False),
   (f"{C} tucking a shirt into their pants, a bold arrow showing it going in", "Tuck in your shirt.", False)]),
 ("cluck", "bank:-uck", [
   ("A hen clucking with its beak open, sound lines, three little chicks around her", "Cluck cluck goes the hen.", False),
   ("A plump hen sitting on a nest of eggs clucking, sound lines", "A clucking hen.", False)]),
 ("pluck", "bank:-uck", [
   (f"{C} plucking a daisy from a field, a gentle smile", "Plucking a flower.", False),
   (f"{C} plucking an apple from a low tree branch", "Plucking an apple.", False),
   ("A hand plucking one guitar string, little sound lines", "Plucking a guitar string.", False)]),
 ("stuck", "bank:-uck", [
   ("A cat stuck up a tall tree clinging to a branch with a scared face", "A cat stuck in a tree.", False),
   ("A cartoon bear with its head stuck in a honey pot, arms waving", "Stuck in the honey pot.", False),
   (f"{C} stuck in a sweater with arms tangled and head halfway through, a puzzled face", "Stuck in a sweater.", False)]),
 # ---------------- -unk ----------------
 ("bunk", "bank:-unk", [
   ("A bunk bed with a ladder, two pillows", "A bunk bed.", False),
   ("Two cartoon children in bunk beds, one on top waving down and one on the bottom smiling up", "Kids in bunk beds.", False)]),
 ("dunk", "bank:-unk", [
   ("A cookie being dunked into a glass of milk, milk drops splashing", "Dunking a cookie.", False),
   ("A basketball player slam dunking the ball through the hoop", "A slam dunk.", False)]),
 ("hunk", "bank:-unk", [
   ("A big hunk of cheese with holes in it, a little mouse looking at it", "A hunk of cheese.", False),
   ("A big hunk of bread torn off a loaf", "A hunk of bread.", False)]),
 ("junk", "bank:-unk", [
   ("A big messy pile of junk: an old tire, a broken chair, a dented can and an old boot", "A pile of junk.", False),
   ("A junk drawer stuffed with odd things: keys, string, batteries and a rubber duck", "The junk drawer.", False)]),
 ("sunk", "bank:-unk", [
   ("An old sunken pirate ship resting on the ocean floor with fish swimming around it", "A sunk ship.", False),
   ("A toy rubber duck sunk at the bottom of a bathtub, bubbles above", "The duck has sunk.", False)]),
 ("chunk", "bank:-unk", [
   ("A big chunk of chocolate broken off a chocolate bar", "A chunk of chocolate.", False),
   ("A big chunk of ice broken off an iceberg floating in the water, a penguin on it", "A chunk of ice.", False)]),
 # ---------------- -ump ----------------
 ("bump", "bank:-ump", [
   (f"{C} rubbing a big round bump on their forehead, a wincing face, small stars", "A bump on the head.", False),
   ("A car bouncing over a speed bump in the road, motion lines", "A bump in the road.", False)]),
 ("dump", "bank:-ump", [
   ("A dump truck tipping up and dumping a load of sand, sand pouring out", "A dump truck dumps sand.", False),
   (f"{C} dumping a bucket of toys out onto the floor, toys tumbling", "Dumping out the toys.", False)]),
 ("lump", "bank:-ump", [
   ("A lumpy pile of mashed potatoes on a plate with a big lump, a bold arrow pointing at the lump", "A lump.", False),
   ("A lump of clay on a table with a child's hands about to shape it", "A lump of clay.", False)]),
 ("clump", "bank:-ump", [
   ("A clump of tall grass and flowers growing together", "A clump of flowers.", False),
   ("A clump of dirt with roots hanging off a pulled-up plant", "A clump of dirt.", False)]),
 ("grump", "bank:-ump", [
   ("A grumpy old man with arms crossed and a scowl, a little scribble cloud above his head", "A grump.", False),
   ("A grumpy cartoon cat with a frown sitting with arms crossed", "A grumpy cat.", False)]),
 ("plump", "bank:-ump", [
   ("A plump round happy hen", "A plump hen.", False),
   ("A plump round juicy peach", "A plump peach.", False),
   ("A plump round cartoon pig smiling", "A plump pig.", False)]),
 ("slump", "bank:-ump", [
   (f"{C} slumped in a chair, shoulders drooping and head down, a tired bored face", "Slumped in a chair.", False),
   ("A snowman slumping and melting in the sun, droopy", "A slumping snowman.", False)]),
 # ---------------- beginning blends ----------------
 ("club", "bank:cl-", [
   ("A cartoon caveman holding a big wooden club over his shoulder, friendly face", "A caveman's club.", False),
   ("A group of four cartoon children in a treehouse clubhouse waving from the window", "A kids' club.", False)]),
 ("plum", "bank:pl-", [
   ("A round plum with a stem and one leaf", "A plum.", False),
   ("A bowl of plums", "A bowl of plums.", False)]),
 ("crumb", "bank:cr-", [
   ("A cookie with crumbs falling off it onto a plate, a bold arrow pointing at the crumbs", "Cookie crumbs.", False),
   ("A little mouse carrying a big crumb of bread", "A mouse with a crumb.", False)]),
 ("crush", "bank:cr-", [
   ("A big foot stepping on and crushing an empty soda can flat", "Crushing a can.", False),
   (f"{C} crushing a paper cup in one fist, a strong proud face", "Crushing a cup.", False)]),
 ("gruff", "bank:gr-", [
   ("A grumpy gruff billy goat with horns and a beard, scowling, standing on a bridge", "The Three Billy Goats Gruff.", False),
   ("A gruff big bear with a frown and a deep growl, arms crossed", "A gruff bear.", False)]),
 ("trust", "bank:tr-", [
   (f"{C} falling backward with arms crossed and eyes closed, trusting a friend behind to catch them", "A trust fall.", False),
   ("A child and a dog shaking paw and hand, warm smiles", "Friends you trust.", False)]),
 ("smug", "bank:sm-", [
   (f"{C} with a smug grin and half-closed eyes, arms crossed, chin up", "A smug face.", False),
   ("A smug cat with half-closed eyes and a sly grin, sitting next to a knocked-over cup", "A smug cat.", False)]),
 ("stub", "bank:st-", [
   (f"{C} hopping on one foot holding a stubbed toe, an ouch face, small stars by the toe", "Stubbing a toe.", False),
   ("A short stub of a pencil, worn down tiny, next to a long new pencil", "A pencil stub.", False)]),
 ("stuff", "bank:st-", [
   (f"{C} stuffing a teddy bear with fluffy stuffing", "Stuffing a teddy bear.", False),
   ("A big pile of stuff: toys, books, a ball, shoes and a hat", "A pile of stuff.", False)]),
 ("struck", "bank:str-", [
   ("A lightning bolt striking a tree, impact lines", "Lightning struck the tree.", True),
   ("A match struck and lit with a small flame", "A struck match.", False)]),
 ("strum", "bank:str-", [
   (f"{C} strumming a guitar with a happy face, music notes floating", "Strumming a guitar.", False),
   ("A hand strumming the strings of a ukulele, music notes", "Strumming a ukulele.", False)]),
 ("scrub", "bank:scr-", [
   (f"{C} scrubbing a dirty pot with a brush and soap bubbles, determined face", "Scrubbing a pot.", False),
   (f"{C} in a bubble bath scrubbing their back with a long brush, happy face", "Scrub in the tub.", False)]),
 ("scruff", "bank:scr-", [
   ("A mother cat carrying her kitten by the scruff of its neck in her mouth", "Carried by the scruff.", False),
   ("A scruffy messy-haired dog with tangled fur, a happy face", "A scruffy dog.", False)]),
 # ---------------- -nd / -nt / -st / -lk ----------------
 ("fund", "bank:-nd", [
   ("A clear jar full of coins with a heart shape on it, a hand dropping in one more coin", "A fund jar - saving money together.", False),
   ("A piggy bank with coins going into the slot", "Saving into a fund.", False)]),
 ("blunt", "bank:-nt", [
   ("A blunt pencil with a flat dull tip next to a sharp pencil, a bold arrow pointing at the blunt one", "Blunt vs sharp.", False),
   ("A pair of round-tipped child safety scissors with blunt ends, a bold arrow pointing at the round tips", "Blunt safety scissors.", False)]),
 ("grunt", "bank:-nt", [
   ("A cartoon weightlifter grunting while lifting a heavy barbell over his head, straining face, sweat drops", "A grunt while lifting.", False),
   ("A pig grunting with its snout up and sound lines", "A pig grunts.", False)]),
 ("hunt", "bank:-nt", [
   (f"{C} on an Easter egg hunt finding an egg in the grass, holding a basket, excited face", "An egg hunt.", False),
   (f"{C} with a magnifying glass hunting for bugs under a leaf, curious face", "Bug hunt.", False)]),
 ("runt", "bank:-nt", [
   ("A litter of five puppies with one much smaller puppy at the end, a bold arrow pointing at the tiny one", "The runt of the litter.", False),
   ("A mother pig with piglets, one very tiny piglet at the end, a bold arrow pointing at it", "The runt piglet.", False)]),
 ("bust", "bank:-st", [
   ("A stone statue bust of a man's head and shoulders on a pedestal", "A statue bust.", False),
   ("A balloon busting with a pop, pieces flying and pop lines", "The balloon went bust.", False)]),
 ("crust", "bank:-st", [
   ("A slice of bread with the crust around its edge, a bold arrow pointing at the crust", "The crust on bread.", False),
   ("A pie with a golden crust and a slice cut out", "Pie crust.", False),
   ("A sandwich with the crusts cut off lying next to it", "Cutting off the crusts.", False)]),
 ("dust", "bank:-st", [
   (f"{C} dusting a shelf with a feather duster, dust clouds puffing", "Dusting.", False),
   ("A dusty old book with a puff of dust as it is opened", "A dusty book.", False)]),
 ("gust", "bank:-st", [
   ("A gust of wind blowing a man's umbrella inside out, swirling wind lines", "A gust of wind.", False),
   ("A gust of wind blowing a hat off a child's head, swirling wind lines", "A gust blows the hat off.", False)]),
 ("just", "bank:-st", [
   ("A cartoon child jumping over a puddle, just barely making it, heel just touching the edge", "Just made it!", False),
   ("A cartoon child catching a falling glass just before it hits the floor, relieved face", "Just in time!", False)]),
 ("must", "bank:-st", [
   (f"{C} brushing teeth in front of a mirror, a checklist on the wall with a toothbrush picture", "You must brush your teeth.", False),
   (f"{C} buckling a car seat belt with a serious face", "You must buckle up.", False)]),
 ("rust", "bank:-st", [
   ("An old rusty bike with rust spots drawn as solid black patches and flakes", "A rusty bike.", False),
   ("A rusty old tin can with rust patches filled solid black and a hole", "Rust on a can.", False)]),
 ("bulk", "bank:-lk", [
   ("A huge stack of toilet paper rolls and big boxes in a shopping cart", "Buying in bulk.", False),
   ("Big bulk bins of nuts and candy in a store with scoops", "Bulk bins.", False)]),
 ("hulk", "bank:-lk", [
   ("A big muscly green superhero flexing both arms with an angry face, torn shirt", "The Hulk.", False),
   ("A huge hulking ogre standing tall with big shoulders", "A big hulk.", False)]),
 ("sulk", "bank:-lk", [
   (f"{C} sulking in a corner with arms crossed, pouting lip and a grumpy face", "Sulking.", False),
   (f"{C} sulking on a stair, chin on fists, pouty face", "A sulky kid.", False)]),
 # ---------------- proposed NEW words ----------------
 ("cub", "new:-ub", [
   ("A cute lion cub sitting", "A lion cub.", False),
   ("A bear cub climbing a tree", "A bear cub.", False)]),
 ("rub", "new:-ub", [
   ("A cartoon puppy getting a belly rub from a child, happy face", "A belly rub.", False),
   (f"{C} rubbing their sleepy eyes with both fists, a yawning face", "Rubbing your eyes.", False)]),
 ("sub", "new:-ub", [
   ("A long submarine sandwich with lettuce, cheese and tomato", "A sub sandwich.", False),
   ("A yellow submarine under the sea with bubbles and a fish", "A sub under the sea.", False)]),
 ("tub", "new:-ub", [
   (f"{C} in a bathtub full of bubbles playing with a rubber duck, happy face", "A bath tub.", False),
   ("A big tub of ice cream with a scoop", "A tub of ice cream.", False)]),
 ("sum", "new:-um", [
   ("Three apples plus two apples equals five apples, drawn with plus and equals signs", "A sum.", False),
   ("A cartoon child pointing at a big written sum on a chalkboard, \"2+3=5\"", "A sum on the board.", False)]),
 ("pup", "new:-up", [
   ("A cute puppy sitting with a wagging tail", "A pup.", False),
   ("A seal pup lying on the ice", "A seal pup.", False)]),
 ("cuff", "new:-uff", [
   ("A shirt sleeve with a buttoned cuff, a bold arrow pointing at the cuff", "A sleeve cuff.", False),
   ("A pair of jeans with rolled-up cuffs at the bottom", "Rolled-up cuffs.", False)]),
 ("puff", "new:-uff", [
   ("A cartoon wolf huffing and puffing at a straw house, wind lines from his mouth", "Huff and puff!", False),
   ("A dandelion puff with seeds blowing away", "A dandelion puff.", False)]),
 ("fluff", "new:-uff", [
   ("A fluffy baby chick made of soft fluff", "Fluffy chick.", False),
   ("A fluffy cloud of cotton candy on a stick", "Cotton candy fluff.", False)]),
 ("hush", "new:-ush", [
   (f"{C} with a finger on their lips saying shh, by a sleeping baby in a crib", "Hush, the baby is sleeping.", False),
   ("A librarian holding a finger to her lips, books behind her", "Hush in the library.", False)]),
 ("mush", "new:-ush", [
   ("A bowl of mushy oatmeal with a spoon standing up in it", "A bowl of mush.", False),
   ("A dog sled team pulling a sled across the snow, the driver calling out", "Mush! A dog sled.", True)]),
 ("rush", "new:-ush", [
   (f"{C} rushing to school with a backpack bouncing, speed lines, a worried face looking at a watch", "Rushing to school.", False),
   ("A cartoon rabbit rushing with a pocket watch, speed lines", "A rabbit in a rush.", False)]),
 ("blush", "new:-ush", [
   (f"{C} blushing shyly with cheeks covered in little lines, hands on cheeks, a shy smile", "Blushing.", False),
   ("A shy cartoon kitten blushing with small hatched lines on its cheeks", "A blushing kitten.", False)]),
 ("dull", "new:-ull", [
   (f"{C} with a bored dull face, chin on hand, staring at a wall", "A dull day - boring.", False),
   ("A dull pencil with a flat tip next to a sharp one, an arrow pointing at the dull one", "A dull pencil.", False)]),
 ("gull", "new:-ull", [
   ("A seagull standing on a wooden post by the sea", "A gull.", False),
   ("A seagull flying over waves", "A flying gull.", False)]),
 ("buzz", "new:-uzz", [
   ("A bee buzzing around a flower with a dotted flight path and buzz lines", "A bee buzzes.", False),
   ("An alarm clock ringing and buzzing on a nightstand, sound lines", "The alarm buzzes.", False)]),
 ("fuzz", "new:-uzz", [
   ("A fuzzy peach with tiny fuzz lines on its skin", "Peach fuzz.", False),
   ("A fuzzy caterpillar covered in fuzz on a leaf", "A fuzzy caterpillar.", False)]),
 ("lunch", "new:-unch", [
   (f"{C} opening a lunch box with a sandwich, an apple and a juice box inside, happy face", "Lunch time!", False),
   ("A lunch tray with a sandwich, apple, carrot sticks and milk carton", "A school lunch tray.", False)]),
 ("bunch", "new:-unch", [
   ("A bunch of bananas", "A bunch of bananas.", False),
   ("A bunch of grapes", "A bunch of grapes.", False),
   ("A bunch of balloons tied together", "A bunch of balloons.", False)]),
 ("punch", "new:-unch", [
   ("A bowl of fruit punch with a ladle and cups", "A bowl of punch.", False),
   ("A hole punch punching holes in a sheet of paper, little paper dots falling", "A hole punch.", False)]),
 ("crunch", "new:-unch", [
   (f"{C} biting a big crunchy apple, crunch lines, happy face", "Crunch! A crunchy apple.", False),
   ("A boot stepping on dry autumn leaves, crunch lines", "Crunchy leaves.", False)]),
 ("munch", "new:-unch", [
   ("A rabbit munching a carrot, little crumbs", "A rabbit munches a carrot.", False),
   ("A caterpillar munching a hole in a leaf", "A caterpillar munches a leaf.", False)]),
]

SKIPPED = {
  "drug": "flagged in AUDIT.md; removed from the word bank (user's call)",
  "thug": "flagged in AUDIT.md; removed from the word bank (user's call)",
  "suck": "flagged in AUDIT.md; removed from the word bank (user's call)",
  "drunk": "flagged in AUDIT.md; removed from the word bank (user's call)",
  "gun": "not for a K-1 worksheet; removed from the word bank (user's call)",
  "glut": "too obscure for K-1; removed from the word bank (user's call)",
  "rump": "rude-adjacent; removed from the word bank (user's call)",
  "slum": "not a K-1 word; removed from the word bank (user's call)",
  "punk": "slang; removed from the word bank (user's call)",
  "funk": "slang / obscure; removed from the word bank (user's call)",
}
DROP = set()

# ---- round 2 (after the user's round-1 picks, short-u/choices-round1.txt) ----
NOPIC = "but pun shrug stud thud hunk chunk lump clump plump slump crush trust scruff blunt runt just must bulk hulk fluff blush dull gull fuzz bunch crunch".split()
SKIPPED.update({w: "kept as a word, no picture (user's call)" for w in NOPIC})
K = "A cartoon child"
ROUND2 = {
 "rut": [
   ("A wooden wagon wheel stuck deep in a muddy rut on a dirt road, a farmer with a sad unhappy frowning face pushing the wagon, a big bold arrow pointing at the rut", "The wheel in the rut, an arrow at the rut, and a sad farmer.", False),
   ("A sad frowning farmer standing beside his wagon whose back wheel is sunk in a deep muddy rut, a big bold arrow pointing down at the rut", "Sad farmer, arrow at the rut.", False),
   ("A farmer with a sad droopy face pushing hard on a wagon with one wheel stuck in a long deep rut in the mud, a big bold arrow pointing at the rut beside the wheel", "Pushing the stuck wagon; arrow at the rut.", False)],
 "shut": [
   (f"{K} pushing an open door shut with both hands, a big bold curved arrow pointing left from the edge of the door toward the door frame, showing the door swinging closed", "Same picture, arrow turned the other way: toward the frame.", False),
   (f"{K} closing a door, the door almost shut, a bold arrow pointing left toward the door frame showing which way the door is moving", "Arrow shows the door moving shut.", False),
   (f"{K} pushing a door closed, a big curved arrow pointing from the open door edge back toward the frame on the left", "Curved arrow toward the frame.", False)],
 "club": [
   ("A cartoon caveman with a friendly face holding a big wooden club over his shoulder, a big bold arrow pointing at the club", "The caveman with an arrow at the club.", False),
   ("A friendly cartoon caveman in a spotted fur outfit holding up a big knobby wooden club in one hand, a bold arrow pointing at the club", "Arrow at the club, held up.", False),
   ("A friendly cartoon caveman leaning on a big wooden club, a big bold arrow pointing at the club", "Leaning on the club; arrow at the club.", False)],
 "stub": [
   ("A cartoon person in a t-shirt and shorts hopping on one foot right next to the corner of a wooden table, holding their other knee up high with both hands, mouth open yelling ouch, a big swollen sore toe with bold comic throb lines and little stars bursting off the toe", "Stubbed toe on the table corner, knee up, throbbing toe.", False),
   ("A barefoot cartoon person who just stubbed a big swollen toe on the leg of a table, standing on one leg clutching the raised knee, wincing yelling face, a big jagged comic pain burst and throb lines coming off the huge sore toe", "Big sore toe with a comic pain burst.", False),
   ("A cartoon man hopping on one foot beside a table corner, lifting his knee to his chest, eyes squeezed shut and mouth wide open in an ouch, his big toe huge and swollen with bold throb lines and small stars around it", "Hopping, knee up, huge throbbing toe.", False)],
 "rust": [
   ("A friendly old cartoon tow truck with big eyes on its windshield and a big buck-toothed grin, like Mater from Cars, big rust patches filled solid black along the bottom of its doors and fenders, a big bold arrow pointing at the rust", "A Mater-style rusty tow truck, arrow at the rust.", False),
   ("A goofy grinning old cartoon tow truck with eyes in the windshield and a tow hook, one missing headlight, the bottom of the truck covered in ragged rust patches filled solid black with holes", "Mater-style truck, rust along the bottom.", False),
   ("A happy rusty old cartoon tow truck with a face, eyes in the windshield and buck teeth, like Mater from Cars, rust spots filled solid black all along the lower half of the truck", "Rusty bottom half.", False)],
 "cub": [
   ("A big grown-up lion with a full mane standing next to a small baby lion cub, a big bold arrow pointing at the cub", "Lion and cub - arrow at the baby.", False),
   ("A mother lion lying down with a tiny lion cub playing beside her paws, a big bold arrow pointing at the cub", "Mama lion with the cub, arrow at the cub.", False),
   ("A big lion with a mane sitting proudly with a small lion cub sitting next to it, a big bold arrow pointing at the small cub", "Big lion, small cub, arrow.", False)],
}
PLAN = [(w, src, opts + ROUND2.get(w, [])) for w, src, opts in PLAN if w not in SKIPPED]
DROP |= {f"{w}_{n}" for w, k in [("rut", 2), ("shut", 3), ("club", 2), ("stub", 2), ("rust", 2), ("cub", 2)] for n in range(1, k + 1)}

# stub_3..5 came out as smiling kids (Krea2 dropped the pain) -> lead with the pain and the toe
STUB3 = [
   ("Ouch! A screaming cartoon man in pain, mouth wide open yelling, eyes squeezed shut, hopping on one bare foot and clutching his other foot up near his chest with both hands, his big toe huge, red and swollen with bold throb lines and little stars bursting off it, the corner of a table right next to his foot", "Pain first: yelling, hopping, huge throbbing toe.", False),
   ("A big close-up of a cartoon bare foot whose big toe has just hit the corner of a wooden table leg, the toe huge and swollen, a jagged comic pain burst star at the toe, bold throb lines and little stars around it", "Close-up: the toe hitting the table corner.", False),
   ("Ow ow ow! A cartoon kid crying out in pain with tears flying, hopping on one leg while holding the other knee up high, the bare big toe huge and swollen with throb lines and stars, a table corner just behind the foot", "Crying, hopping, knee up, throbbing toe.", False)]
PLAN = [(w, src, opts + (STUB3 if w == "stub" else [])) for w, src, opts in PLAN]
DROP |= {"stub_3", "stub_4", "stub_5"}
