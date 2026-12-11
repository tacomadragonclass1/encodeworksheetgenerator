"""Short-a clipart render plan. Same shape as plan_short_e.py:
(word, source, [(subject_prompt, reasoning_sentence, scene?), ...])
source = "bank:<list>" (in the word bank, no picture yet) or "new:-ad" (proposed
addition from AUDIT.md section 2; reject the word on the page to keep it out).

Lessons carried over from short o / e:
- People prompts OPEN with the action and the facial expression, or Krea2 draws a smiling portrait.
- "solid black" in a subject keeps that shape filled.
- No letters anywhere unless quoted.
"""

C = "A cartoon child"

PLAN = [
 # ---------------- -an ----------------
 ("ban", "bank:-an", [
   ("A round no-entry sign with a thick diagonal slash across a drawing of an ice cream cone", "A 'no' sign over a thing means it is banned.", False),
   (f"{C} with a stern frowning face holding up one hand in a stop gesture in front of a dog trying to get onto a sofa, a round no sign with a diagonal slash over a small paw print on the wall", "'No dogs on the sofa' - dogs are banned.", False)]),
 ("tan", "bank:-an", [
   (f"{C} relaxing on a beach towel under a sun, a sunglasses tan line shape left around the eyes, happy face", "Getting a tan at the beach.", True),
   ("A smiling sun wearing sunglasses lying on a beach towel next to a sun lotion bottle", "Sun, towel and lotion say 'tan' to kids.", False)]),
 ("plan", "bank:-an", [
   (f"{C} with a thinking face pointing at a big drawn map pinned to a wall, a dotted path with an arrow leading to a treasure X", "Making a plan - a map with the path drawn out.", False),
   ("Two cartoon children kneeling over a big sheet of paper on the floor, drawing a plan of a treehouse with a pencil, excited faces", "Planning a treehouse together.", False)]),
 ("than", "bank:-an", [
   ("A tall giraffe standing next to a small mouse, a bold arrow from the mouse up to the giraffe's head", "'The giraffe is taller than the mouse' - a comparison picture.", False),
   ("A big elephant and a small cat side by side on a seesaw, the elephant's end down on the ground and the cat high in the air", "'The elephant is heavier than the cat.'", False)]),
 # ---------------- -ap ----------------
 ("lap", "bank:-ap", [
   ("A cat curled up asleep on a grandmother's lap as she sits in a rocking chair, peaceful smile", "A cat asleep on Grandma's lap.", False),
   (f"{C} sitting on a chair with a smile, a small puppy asleep on the child's lap", "A puppy in a child's lap.", False)]),
 ("rap", "bank:-ap", [
   (f"{C} knocking on a wooden front door with a fist, small impact lines where the knuckles hit the door, curious face", "A rap is a quick knock on the door.", False),
   (f"{C} with a big grin rapping into a microphone, one hand making a cool pointing gesture, music notes floating", "Rapping a song into a microphone.", False)]),
 ("sap", "bank:-ap", [
   ("A tree trunk with a small metal spout tapped into it and drops of sap dripping into a bucket hanging below", "Collecting maple sap from a tree.", False),
   ("A thick drop of sticky sap oozing down the bark of a tree trunk, a curious ant looking at it", "Sap is the sticky stuff that oozes out of trees.", False)]),
 ("yap", "bank:-ap", [
   ("A tiny fluffy dog barking loudly with its mouth wide open, short sound lines coming from its mouth", "A little dog that yaps.", False),
   (f"A tiny dog yapping up at a mail carrier holding a letter, the mail carrier with a startled face, sound lines from the dog's mouth", "A small dog yapping at the mail carrier.", False)]),
 # ---------------- -ag ----------------
 ("gag", "bank:-ag", [
   (f"{C} laughing hard with eyes squeezed shut as a jack-in-the-box springs out of its box with a silly clown head", "A gag is a joke or prank - a joke toy surprise.", False),
   ("A cartoon child wearing silly joke glasses with a big fake nose and moustache, a big goofy grin", "Joke glasses are a classic gag.", False)]),
 ("lag", "bank:-ag", [
   ("A line of three ducklings following their mother duck, the last little duckling lagging far behind with a tired face", "The last duckling lags behind.", False),
   ("Two cartoon children running a race, one far ahead and one lagging behind out of breath", "Lagging behind in a race.", False)]),
 ("nag", "bank:-ag", [
   (f"{C} tugging on a parent's sleeve and pleading with an open whining mouth, pointing at a toy on a store shelf, the parent looking tired", "'Can I have it? Can I? Can I?' - nagging.", False),
   ("A cartoon cat meowing up at its owner beside an empty food bowl, the owner covering their ears", "A cat that nags for dinner.", False)]),
 ("sag", "bank:-ag", [
   ("A hammock between two trees sagging deeply in the middle under a big heavy sleeping bear", "A hammock sagging under a heavy bear.", False),
   ("A long bookshelf sagging into a deep curve in the middle under a big pile of heavy books", "A shelf that sags in the middle.", False)]),
 ("drag", "bank:-ag", [
   (f"{C} with a straining effortful face dragging a big heavy sack across the ground with both hands, drag marks behind it", "Dragging a heavy sack.", False),
   ("A puppy pulling hard on one end of a blanket, dragging it across the floor, a determined face", "A puppy dragging a blanket.", False),
   (f"{C} pulling a sled loaded with a snowman up a snowy hill, effortful face, sled tracks behind", "Dragging a sled up the hill.", True)]),
 # ---------------- -am ----------------
 ("dam", "bank:-am", [
   ("A beaver standing proudly on top of its dam made of stacked sticks and logs across a small stream", "A beaver dam - the dam kids know best.", True),
   ("A big curved concrete dam holding back a lake, water pouring out of the bottom into a river", "A big dam holding back water.", True)]),
 ("ram", "bank:-am", [
   ("A ram, a male sheep with big curled horns and woolly coat, standing proudly, side view", "A ram is a sheep with curly horns.", False),
   ("Two rams butting their curly horned heads together, small impact stars between them", "Rams butt heads.", False)]),
 ("gram", "bank:-am", [
   ("A small kitchen scale with one single paperclip resting on its tray, the dial needle barely moving", "A gram is very light - one paperclip.", False),
   ("A grandmother with glasses and a cardigan giving a big hug to a happy child", "'Gram' is another name for Grandma.", False)]),
 # ---------------- -ab ----------------
 ("cab", "bank:-ab", [
   ("A taxi cab car with a roof sign that has no lettering, checkered stripe along the side", "A taxi cab.", False),
   (f"{C} with a raised arm waving down a taxi cab at a street curb, the cab pulling over", "Hailing a cab.", True)]),
 ("jab", "bank:-ab", [
   ("A cartoon kangaroo wearing boxing gloves throwing a quick straight jab, motion lines behind the glove", "A boxing jab - a quick straight punch.", False),
   (f"{C} jabbing a fork into a meatball on a plate, motion lines at the fork", "Jabbing a meatball with a fork.", False)]),
 ("lab", "bank:-ab", [
   (f"{C} in safety goggles and a lab coat with an excited face, pouring a bubbling liquid from one flask into another on a lab table", "A science lab.", False),
   ("A friendly Labrador retriever dog sitting with its tongue out, wagging tail", "A Lab is a Labrador dog.", False)]),
 ("tab", "bank:-ab", [
   ("A soda can with its pull tab lifted up, a big arrow pointing at the tab", "The tab on a soda can.", False),
   (f"{C} pulling the paper tab of a pop-up book, a dragon popping up from the page, delighted face", "Pull-tab books - kids love the tabs.", False)]),
 ("grab", "bank:-ab", [
   (f"{C} with an eager grin reaching into a big cookie jar to grab a cookie", "Grabbing a cookie from the jar.", False),
   ("A claw arcade machine whose metal claw is grabbing a teddy bear", "The claw machine grabs a toy.", False),
   ("A cartoon crab grabbing a little fish's tail with one claw, the fish looking surprised", "A crab grabs!", False)]),
 ("scab", "bank:-ab", [
   (f"{C} sitting and looking curiously at a small round scab on their knee, the scab filled solid black", "A scab on a knee.", False),
   ("A close-up cartoon elbow with one small round scab filled solid black and a bandage beside it", "A scab on an elbow.", False)]),
 # ---------------- -ack ----------------
 ("hack", "bank:-ack", [
   ("A woodcutter hacking at a thick tree branch with an axe, wood chips flying", "To hack is to chop roughly.", False),
   ("An explorer swinging a long knife to hack a path through thick jungle vines", "Hacking through the jungle.", True)]),
 ("jack", "bank:-ack", [
   ("A jack-in-the-box toy with a smiling clown head springing out of its box on a spring", "A jack-in-the-box.", False),
   ("A car jack lifting one corner of a small car off the ground, a mechanic turning its handle", "A car jack lifts the car.", False),
   ("A small pile of metal six-pointed jacks and a little rubber ball, the classic game", "Playing jacks.", False)]),
 ("lack", "bank:-ack", [
   ("A sad cartoon dog looking down into a completely empty food bowl", "Lacking food - the bowl is empty.", False),
   (f"{C} with a disappointed face holding a box of crayons that is completely empty", "An empty crayon box - a lack of crayons.", False)]),
 ("pack", "bank:-ack", [
   (f"{C} packing a suitcase, folding a shirt into it, excited face, a teddy bear already inside", "Packing a suitcase for a trip.", False),
   ("A wolf pack of four wolves standing together howling at a full moon", "A wolf pack.", True),
   (f"{C} wearing a big backpack with a happy face, walking to school", "A backpack (a pack).", False)]),
 ("rack", "bank:-ack", [
   ("A coat rack stand with a coat, a hat and a scarf hanging on its hooks", "A coat rack.", False),
   ("A bicycle rack with two bicycles parked in it", "A bike rack at school.", False),
   ("A wire cooling rack with six round cookies cooling on it, little steam lines", "Cookies on a cooling rack.", False)]),
 ("tack", "bank:-ack", [
   ("A thumbtack pushpin with a round head, shown large", "A tack holds papers on the board.", False),
   (f"{C} pinning a drawing to a cork bulletin board with a thumbtack, proud face", "Tacking a drawing up on the board.", False)]),
 ("black", "bank:-ack", [
   ("A black cat filled solid black sitting with white eyes, side by side with an empty outline of a white cat", "Black next to white makes 'black' clear.", False),
   (f"{C} coloring a big crayon drawing of a spider solid black with a crayon", "Coloring a spider black.", False),
   ("A black crayon with its body filled solid black, lying next to a solid black scribble", "A black crayon and its scribble.", False)]),
 ("crack", "bank:-ack", [
   ("An egg with a zigzag crack across its shell and a baby chick's beak poking out", "A cracked egg with a chick coming out.", False),
   ("A drinking glass on a table with one big zigzag crack running down it", "A cracked glass.", False),
   ("A sidewalk with a long zigzag crack and a little flower growing out of the crack", "A crack in the sidewalk.", False)]),
 ("stack", "bank:-ack", [
   ("A tall stack of pancakes with butter on top and syrup dripping down", "A stack of pancakes.", False),
   (f"{C} carefully stacking colorful wooden blocks into a tall tower, concentrating face", "Stacking blocks.", False),
   ("A tall wobbly stack of books", "A stack of books.", False)]),
 ("track", "bank:-ack", [
   ("A toy train on a curved wooden train track", "A train track.", False),
   ("A line of animal paw print tracks crossing the snow toward a fox", "Animal tracks in the snow.", True),
   ("Cartoon children running on a running track with lanes", "A running track.", False)]),
 # ---------------- -ang ----------------
 ("bang", "bank:-ang", [
   (f"{C} banging a big drum with two drumsticks, loud sound lines bursting out, gleeful face", "Bang the drum!", False),
   ("A big cooking pot and a metal spoon being banged together by a toddler, sound lines bursting out", "Banging pots and pans.", False)]),
 ("fang", "bank:-ang", [
   ("A snake with its mouth wide open showing two long sharp fangs", "Snake fangs.", False),
   ("A friendly cartoon vampire bat smiling to show two little pointed fangs", "A bat with little fangs.", False)]),
 ("gang", "bank:-ang", [
   ("A happy gang of five cartoon friends walking together arm in arm, big smiles", "'The whole gang' - a group of friends.", False),
   ("A gang of six ducklings and puppies walking together in a line, cheerful", "A little gang of animal friends.", False)]),
 ("rang", "bank:-ang", [
   ("An old-fashioned telephone ringing and jumping on a table, sound lines all around it", "The phone rang.", False),
   (f"{C} pressing a doorbell button with a finger, sound lines coming from the bell, excited face", "She rang the doorbell.", False)]),
 ("sang", "bank:-ang", [
   (f"{C} singing joyfully with mouth wide open and eyes closed, music notes floating out", "He sang a song.", False),
   ("A small bird on a branch singing with its beak open, music notes floating out", "The bird sang.", False)]),
 # ---------------- -ank ----------------
 ("rank", "bank:-ank", [
   ("Three cartoon children on a winners' podium with steps of three heights, each holding a medal", "Ranks: first, second, third.", False),
   ("A line of toy soldiers standing in a straight rank", "Soldiers in a rank.", False)]),
 ("sank", "bank:-ank", [
   ("A small toy sailboat sinking under water, only the top of its sail above the waves, bubbles rising", "The boat sank.", False),
   ("A rock sinking down to the bottom of a fish tank, bubbles and a bold down arrow", "The rock sank to the bottom.", False)]),
 ("yank", "bank:-ank", [
   (f"{C} yanking hard on a big carrot stuck in the ground, leaning back with a straining face, motion lines", "Yanking a carrot out of the ground.", False),
   ("A dog yanking a rope toy hard in a tug of war with a child, motion lines", "A dog yanking a rope toy.", False)]),
 ("blank", "bank:-ank", [
   (f"{C} with a puzzled face holding up a completely blank sheet of paper", "A blank page.", False),
   ("An empty picture frame on a wall with nothing inside it", "A blank frame.", False)]),
 ("crank", "bank:-ank", [
   (f"{C} turning the crank handle of a jack-in-the-box, music notes floating out", "Turning the crank on a toy.", False),
   ("A hand turning the crank handle of a pencil sharpener mounted on a desk, pencil shavings falling", "Cranking a pencil sharpener.", False)]),
 ("plank", "bank:-ank", [
   ("A cartoon pirate walking the plank off the side of a pirate ship, a shark waiting below", "Walking the plank!", True),
   (f"{C} doing a plank exercise on a mat, body straight and arms straight under the shoulders, determined face", "The plank exercise.", False),
   ("A long flat wooden plank board", "A plank of wood.", False)]),
 ("clank", "bank:-nk", [
   ("A metal pot lid falling onto a kitchen floor, loud sound lines bursting out", "Clank! A metal lid hits the floor.", False),
   ("A cartoon knight in armor walking with a clanking sound, sound lines around the armor", "Clanking armor.", False)]),
 # ---------------- beginning blends ----------------
 ("clash", "bank:cl-", [
   ("A cartoon drummer crashing two big cymbals together, loud sound lines bursting out", "Clash! Cymbals crash together.", False),
   ("Two cartoon knights clashing swords, impact stars where the swords meet", "Swords clash.", False)]),
 ("class", "bank:cl-", [
   ("A kindergarten class of five children sitting on a carpet in front of a smiling teacher reading a big picture book", "A class on the carpet - just like theirs.", True),
   ("A classroom with small desks, a chalkboard and a teacher, children raising hands", "A class with hands up.", True)]),
 ("flap", "bank:fl-", [
   ("A bird flapping its wings hard, motion lines around the wings", "A bird flaps its wings.", False),
   (f"{C} flapping their arms like a bird with a big laughing face, motion lines", "Flapping arms like a bird.", False),
   ("A cat walking through a small pet door flap in a house door", "A cat flap.", False)]),
 ("flash", "bank:fl-", [
   ("A camera taking a photo with a bright flash burst of light lines", "The camera flash.", False),
   ("A lightning bolt flashing from a dark cloud", "A flash of lightning.", False),
   (f"{C} shining a flashlight beam in a dark tent, delighted face", "A flashlight.", False)]),
 ("slab", "bank:sl-", [
   ("A big thick flat slab of stone lying on the ground with a few small rocks around it", "A stone slab.", False),
   ("A thick slab of chocolate bar with squares", "A slab of chocolate.", False)]),
 ("slam", "bank:sl-", [
   ("A door slamming shut with big bang lines and a breeze of motion lines", "Slam! A door slams.", False),
   ("A basketball player jumping up and slam dunking the ball into a hoop, motion lines", "A slam dunk.", False)]),
 ("slap", "bank:sl-", [
   ("Two cartoon children giving each other a high five, hands slapping together, impact stars and big grins", "Slap a high five!", False),
   ("A seal slapping its flippers together, clapping happily", "A seal slaps its flippers.", False)]),
 ("slash", "bank:sl-", [
   ("A cartoon pirate slashing a sword through the air, a long curved swoosh line", "Slash! A sword swoosh.", False),
   ("A cartoon ninja cutting a watermelon in half with one slash, a curved swoosh line", "A ninja slash cuts the melon.", False)]),
 ("brag", "bank:br-", [
   (f"{C} with a smug nose-in-the-air face showing off a trophy to a friend who rolls their eyes", "Bragging about a trophy.", False),
   (f"{C} puffing out their chest and pointing at a big muscle on their arm, show-off grin, a friend looking unimpressed", "Bragging - 'look how strong I am!'", False)]),
 ("brand", "bank:br-", [
   (f"{C} unwrapping a brand-new shiny bicycle with a big bow, sparkles around it, amazed face", "Brand new!", False),
   ("A cowboy hat and a branding iron next to a cow with a star shape on its side", "A ranch brand.", False)]),
 ("craft", "bank:cr-", [
   (f"{C} at a table making a paper craft with scissors, glue stick and a paper crown, focused happy face", "Craft time.", False),
   ("A paper-plate lion craft with a mane of paper strips, glue and scissors beside it", "A paper-plate craft.", False)]),
 ("cram", "bank:cr-", [
   (f"{C} cramming too many toys into an overflowing toy box, pushing the lid down with both hands, straining face", "Cramming toys in the box.", False),
   ("A hamster with cheeks stuffed huge, cramming one more seed into its mouth", "A hamster crams its cheeks.", False)]),
 ("crash", "bank:cr-", [
   ("Two toy cars crashing into each other, crash stars at the bump", "A toy car crash.", False),
   ("A tall block tower crashing down, blocks flying, a surprised child beside it", "Crash! The tower falls.", False),
   ("A big wave crashing on the beach rocks, spray flying", "Waves crash.", False)]),
 ("grand", "bank:gr-", [
   ("A grand piano with its lid open", "A grand piano.", False),
   ("A grand fairy-tale castle with tall towers and flags", "A grand castle.", False)]),
 ("grasp", "bank:gr-", [
   ("A baby's small hand tightly grasping an adult's finger", "A baby grasps a finger.", False),
   (f"{C} tightly grasping the string of a balloon, the balloon pulling up in the wind", "Grasping a balloon string.", False)]),
 ("grass", "bank:gr-", [
   ("A patch of tall grass with a few blades and a small ladybug on one blade", "Grass.", False),
   (f"{C} lying on their back in the grass looking at clouds, peaceful smile", "Lying in the grass.", False),
   ("A cow eating grass in a field", "A cow eats grass.", True)]),
 ("scan", "bank:sc-", [
   ("A grocery checkout scanner beeping at a box of cereal, a red scan line", "Scanning at the checkout.", False),
   (f"{C} scanning the horizon with binoculars, a curious face", "Scanning with binoculars.", False)]),
 ("smash", "bank:sm-", [
   ("A hammer smashing a walnut, shell pieces flying", "Smash! The hammer cracks a nut.", False),
   (f"{C} wearing a blindfold swinging a stick to smash a hanging pinata, candy flying out", "Smashing the pinata.", False),
   ("A big tennis racket smashing a ball, motion lines", "A tennis smash.", False)]),
 ("snag", "bank:sn-", [
   ("A sweater snagged on a nail on a wooden fence, a pulled thread stretching", "A snag - a sweater caught on a nail.", False),
   ("A kite snagged in the branches of a tree, a child pointing up at it", "A kite snagged in a tree.", False)]),
 ("span", "bank:sp-", [
   ("A long bridge spanning across a river from one bank to the other", "A bridge spans the river.", True),
   ("A bird with its wings spread wide, arrows at each wingtip showing the span", "The wingspan of a bird.", False)]),
 ("stag", "bank:st-", [
   ("A proud stag deer with big branching antlers standing in a forest", "A stag is a male deer.", False),
   ("A stag beetle with big pincer jaws", "A stag beetle.", False)]),
 ("swam", "bank:sw-", [
   (f"{C} swimming in a pool with goggles and a happy face, splashing", "She swam in the pool.", False),
   ("A fish swimming with bubbles and a dotted path behind it", "The fish swam.", False)]),
 ("swap", "bank:sw-", [
   ("Two cartoon children swapping toys, each handing a toy to the other at once, curved arrows between them", "Swapping toys.", False),
   ("Two cartoon children swapping lunches, a sandwich going one way and an apple going the other, curved arrows", "Swapping lunches.", False)]),
 ("strap", "bank:str-", [
   (f"{C} buckling the strap of a bicycle helmet under their chin", "A helmet strap.", False),
   ("A backpack with its shoulder straps shown, an arrow pointing to one strap", "Backpack straps.", False)]),
 ("scram", "bank:scr-", [
   ("A grumpy cat with arched back hissing as a mouse scurries away fast, motion lines", "Scram! The cat chases the mouse away.", False),
   ("A farmer waving a hat to shoo crows away from a corn field, crows flying off fast", "Scram, crows!", True)]),
 ("scrap", "bank:scr-", [
   ("A small pile of paper scraps, torn bits of paper and ribbon", "Scraps of paper.", False),
   ("A dog begging by a table for a scrap of food, a hand dropping a small piece", "A dog gets a scrap.", False)]),
 ("scratch", "bank:scr-", [
   ("A dog scratching behind its ear with its back leg, motion lines", "A dog scratches an itch.", False),
   ("A cat scratching a scratching post, claws out, little scratch lines", "A cat at a scratching post.", False),
   (f"{C} scratching their head with a puzzled face", "Scratching your head.", False)]),
 # ---------------- -nd / -nt / -mp / -st ----------------
 ("and", "bank:-nd", [
   ("A peanut butter jar and a jelly jar side by side with a big plus sign between them", "Peanut butter AND jelly - things that go together.", False),
   ("A cat and a dog sitting side by side, a big plus sign between them", "A cat and a dog.", False)]),
 ("band", "bank:-nd", [
   ("A school marching band of three children playing a drum, a trumpet and a tuba", "A marching band.", False),
   ("A rubber band stretched between two fingers", "A rubber band.", False)]),
 ("land", "bank:-nd", [
   ("An airplane landing on a runway, wheels down, a curved arrow showing the descent", "The plane lands.", True),
   ("A small island of land with a palm tree surrounded by sea", "Land in the sea.", False)]),
 ("chant", "bank:-nt", [
   ("A crowd of children at a ball game cheering and chanting with fists pumping, mouths wide open", "Fans chanting.", False),
   ("Children in a circle clapping and chanting a rhyme together", "Chanting a rhyme.", False)]),
 ("grant", "bank:-nt", [
   ("A fairy godmother with a magic wand granting a wish to a happy child, sparkles", "Granting a wish.", False),
   ("A genie coming out of a lamp granting a wish, sparkles", "The genie grants wishes.", False)]),
 ("pant", "bank:-nt", [
   ("A tired dog panting with its tongue hanging out, sweat drops", "A dog pants.", False),
   (f"{C} panting after a race, hands on knees, tired face, sweat drops", "Panting after running.", False)]),
 ("rant", "bank:-nt", [
   ("A grumpy old man shaking his fist and ranting loudly with a scribble cloud above his head", "A rant - shouting and grumbling.", False),
   (f"{C} stomping and complaining loudly with angry face and waving arms, a scribble cloud above the head", "Ranting about it.", False)]),
 ("slant", "bank:-nt", [
   ("A slanted ramp with a toy car rolling down it, arrow showing direction", "A slant.", False),
   ("A tall leaning tower slanting to one side", "A slanted tower.", False)]),
 ("amp", "bank:-mp", [
   ("A guitar amplifier speaker box with a guitar plugged in, loud sound lines", "A guitar amp.", False),
   (f"{C} playing an electric guitar plugged into an amp, sound lines, rocking out", "Playing through an amp.", False)]),
 ("clamp", "bank:-mp", [
   ("A metal C-clamp holding two pieces of wood together", "A clamp.", False),
   ("A crab clamping its claw on a stick, impact stars", "A crab clamps on.", False)]),
 ("cramp", "bank:-mp", [
   (f"{C} holding their calf with a painful face, sitting on grass", "A leg cramp.", False),
   ("A cartoon person clutching their stomach with a pained face", "A stomach cramp.", False)]),
 ("damp", "bank:-mp", [
   ("A damp towel hanging on a line, a few water drops dripping off", "A damp towel.", False),
   ("A cartoon dog that just came out of a bath, slightly damp fur with water drops", "A damp dog.", False)]),
 ("swamp", "bank:-mp", [
   ("A swamp with cattails, lily pads and an alligator peeking out of murky water", "A swamp.", True),
   ("A frog sitting on a lily pad in a swamp with cattails", "A frog in the swamp.", True)]),
 ("blast", "bank:-st", [
   ("A rocket blasting off from a launch pad, flames and smoke clouds", "Blast off!", False),
   ("A party popper blasting confetti, a delighted child holding it", "A confetti blast.", False)]),
 ("fast", "bank:-st", [
   ("A cheetah running fast, speed lines behind", "A cheetah is fast.", False),
   (f"{C} running fast in a race with speed lines behind, determined face", "Running fast.", False),
   ("A race car zooming fast with speed lines", "A fast race car.", False)]),
 ("last", "bank:-st", [
   ("A line of four ducklings following their mother, a bold arrow pointing at the last duckling at the end", "The last duckling.", False),
   ("A plate with only one last cookie on it, a child looking at it hopefully", "The last cookie.", False)]),
 ("mast", "bank:-st", [
   ("A sailboat with a tall mast and sail, an arrow pointing at the mast", "The mast holds up the sail.", False),
   ("A pirate ship with a tall mast and a crow's nest at the top", "A pirate ship's mast.", False)]),
 ("past", "bank:-st", [
   ("A car driving past a house, motion lines and a curved arrow", "Driving past.", True),
   ("A dinosaur next to an old cave painting, an arrow pointing back in time", "Long ago in the past.", False)]),
 # ---------------- proposed NEW words ----------------
 ("bad", "new:-ad", [
   ("A guilty-looking puppy sitting next to a chewed-up shoe and torn pillow, feathers everywhere", "A bad puppy.", False),
   ("A cartoon apple with a bite rotting and a worm poking out, flies buzzing", "A bad apple.", False)]),
 ("dad", "new:-ad", [
   ("A smiling dad giving a happy child a piggyback ride", "A dad and kid.", False),
   ("A dad pushing a child on a swing, both smiling", "Dad pushing the swing.", False)]),
 ("had", "new:-ad", [
   ("A child holding an empty ice cream cone with a satisfied face, a drip on the chin", "'I had ice cream.'", False),
   ("A child holding a balloon string with the balloon floating away, sad face", "'I had a balloon.'", False)]),
 ("mad", "new:-ad", [
   (f"{C} with a mad angry face, arms crossed, steam puffing from ears", "A mad face.", False),
   ("An angry cartoon cat with arched back and puffed tail, mad face", "A mad cat.", False)]),
 ("pad", "new:-ad", [
   ("A frog sitting on a lily pad in a pond", "A lily pad.", False),
   ("A notepad with a pencil", "A notepad.", False),
   ("A dog's paw showing its paw pads", "Paw pads.", False)]),
 ("sad", "new:-ad", [
   (f"{C} with a sad face, tears and a frown, holding a broken toy", "A sad face.", False),
   ("A sad puppy with droopy ears and a tear, looking at the rain through the window", "A sad puppy.", False)]),
 ("glad", "new:-ad", [
   (f"{C} with a glad grateful smile hugging a friend who just gave them a present", "Glad to get a gift.", False),
   (f"{C} jumping with a glad joyful face, arms in the air", "Glad and happy.", False)]),
 ("wax", "new:-ax", [
   ("A lit candle with wax dripping down its side", "Candle wax.", False),
   ("A pile of crayons with one wax crayon held up", "Wax crayons.", False)]),
 ("tax", "new:-ax", [
   ("A cartoon king collecting gold coins in a bag from a worried villager", "A king collects tax.", False),
   ("A receipt and coins on a table", "Tax on a receipt.", False)]),
 ("cash", "new:-ash", [
   ("A stack of paper money bills and coins", "Cash money.", False),
   ("A toy cash register with its drawer open showing coins", "A cash register.", False)]),
 ("dash", "new:-ash", [
   (f"{C} dashing to catch a school bus, speed lines, determined face", "Dashing to the bus.", False),
   ("A rabbit dashing across a field, motion lines", "A rabbit dashes.", False)]),
 ("mash", "new:-ash", [
   ("A potato masher mashing potatoes in a bowl", "Mashed potatoes.", False),
   (f"{C} mashing a banana in a bowl with a fork, happy face", "Mashing a banana.", False)]),
 ("rash", "new:-ash", [
   (f"{C} scratching an itchy arm covered in little bumps, itchy lines", "An itchy rash.", False),
   ("A cartoon arm with a rash of tiny dots and a tube of cream", "A rash and cream.", False)]),
 ("splash", "new:-ash", [
   (f"{C} jumping into a puddle with a giant splash, gleeful face", "Splash in a puddle.", False),
   ("A whale splashing its tail on the water, big splash", "A whale tail splash.", False)]),
 ("trash", "bank:tr-", [
   ("A trash can overflowing with garbage, a banana peel on the lid", "Trash.", False),
   (f"{C} throwing a crumpled paper into a trash can, proud face", "Throw away your trash.", False)]),
 ("pass", "new:-ass", [
   (f"{C} passing a soccer ball to a friend, dotted arrow showing the ball path", "Passing the ball.", False),
   ("Two children passing a bowl of food to each other at the table", "Pass the bowl.", False)]),
 ("glass", "new:-ass", [
   ("A glass of milk", "A glass.", False),
   ("A drinking glass half full of water with a straw", "A glass of water.", False)]),
 ("math", "new:-ath", [
   (f"{C} counting on fingers with a thinking face, plus and equals signs floating", "Doing math.", False),
   ("An abacus counting frame with beads", "Math beads.", False)]),
 ("path", "new:-ath", [
   ("A winding stone path through a garden leading to a little house", "A garden path.", True),
   ("A forest path with trees on each side", "A path through the woods.", True)]),
 ("mask", "new:-ask", [
   ("A superhero eye mask", "A superhero mask.", False),
   (f"{C} wearing a lion mask and roaring playfully", "A lion mask.", False)]),
 ("task", "new:-ask", [
   (f"{C} sweeping the floor with a broom, determined face, a checklist on the wall", "Doing a task.", False),
   ("A checklist chart with check marks next to picture icons of a bed, toothbrush and backpack", "A task list.", False)]),
 ("raft", "new:-aft", [
   ("A small log raft floating on a river with a little sail", "A log raft.", False),
   (f"{C} paddling a raft down a river with an excited face", "Rafting.", True)]),
]

SKIPPED = {
  "sham": "removed from the word bank (user's call)",
  "tang": "removed from the word bank (user's call)",
  "dank": "removed from the word bank (user's call)",
  "spank": "removed from the word bank (user's call)",
  "vamp": "removed from the word bank (user's call)",
  "tramp": "removed from the word bank (user's call)",
}
DROP = set()

# ---- round 2 (after the user's round-1 picks, short-a/choices-round1.txt) ----
# "do not include image": kept as words with no picture, shown in the "not drawn" box.
NOPIC = "than scab lack clank clash slab brand cram grand grasp snag span stag scram scrap and chant grant pant rant amp cramp damp swamp past had tax mash".split()
SKIPPED.update({w: "kept as a word, no picture (user's call)" for w in NOPIC})
K = "A cartoon child"
ROUND2 = {
 "sap": [
   ("A big obvious tree with a thick trunk, rough bark and a full leafy top, a small metal spout tapped into the trunk with thick drops of sap dripping out of the spout into a metal bucket hanging under it", "A whole tree, with the sap clearly dripping into the bucket.", False),
   ("A tall maple tree with a leafy crown and a wide trunk, a metal bucket hanging on a spout in the trunk, big drops of sticky sap falling from the spout into the bucket, a bold arrow pointing at the dripping sap", "Tree, spout, bucket, and an arrow at the sap.", False),
   ("A cartoon child with a curious delighted face looking into a bucket hanging on a big leafy tree, thick drops of sap dripping from a spout in the trunk into the bucket", "A child watching the sap drip into the bucket.", False)],
 "lag": [
   ("A mother duck followed closely by three ducklings in a tight line on the left side of the picture, and one last tiny duckling all alone far away on the right edge of the picture, lagging far behind with a tired face, a long empty gap between them", "Same ducks, but the last one is much further behind.", False),
   ("A mother duck and three ducklings walking in a tight group at the far left, a long dotted line across the empty middle of the picture, and one small duckling way back at the far right, tired and slow", "The dotted line shows how far behind the last duckling is.", False)],
 "fang": [
   ("A cartoon snake with its mouth wide open showing two super large long sharp fangs, the fangs huge compared to its head, coiled body", "A snake with super large fangs.", False),
   ("A close-up cartoon snake head with its jaws open wide, two giant curved pointed fangs as long as its head, a forked tongue", "A close-up so the fangs fill the picture.", False),
   ("A cartoon snake rearing up with its mouth stretched open, two enormous long white fangs hanging down from the top jaw", "Giant fangs on a rearing snake.", False)],
 "slap": [
   ("A cartoon child with a big friendly smile kindly slapping a friend on the back with an open hand, the friend smiling proudly, small motion lines at the hand", "A friendly 'good job' slap on the back.", False),
   ("Two cartoon children side by side, one giving the other a friendly pat-slap on the back with an open palm, both laughing, small impact lines on the back", "A kind slap on the back between friends.", False),
   ("A cartoon child congratulating a teammate holding a trophy with a kind slap on the back, open hand on the back, both grinning", "A 'well done!' slap on the back.", False)],
 "slash": [
   ("A cartoon ninja swinging a sword in a big slash, a wide bold curved swoosh arc trailing behind the sword blade, a watermelon split cleanly into two halves flying apart", "Same ninja, with a big swoosh arc so the slash is clear.", False),
   ("A cartoon ninja in mid-jump slashing a sword downward through a watermelon, a thick curved motion streak following the blade, the two melon halves separating", "The sword's path is drawn as a thick streak.", False),
   ("A cartoon ninja finishing a sword slash, sword stretched out to the side, a long bold crescent swoosh line through the air, a watermelon in two halves falling, small pieces flying", "The slash just happened - melon falling in halves.", False)],
 "crash": [
   ("Two cartoon toy cars crashing head-on into each other, a big spiky cartoon crash burst star between them, little stars, motion lines behind both cars and bits flying", "Cars crashing with a big cartoon crash burst.", False),
   ("Two cartoon cars smashing into each other from opposite sides, a big jagged explosion-shaped crash cloud where they meet, small stars and spinning bolts flying off, speed lines behind each car", "A cartoon crash cloud with flying bits.", False),
   ("Two cartoon race cars bumping nose to nose, both hoods crumpled, a large spiky crash star burst and little circling stars above them", "Crumpled hoods plus the crash star.", False)],
 "grass": [
   ("A cow eating grass in a field, a patch of tall grass in front of its mouth, a big bold arrow pointing at the grass", "The cow with an arrow pointing at the grass.", True),
   ("A cow grazing with its head down to a patch of tall grass, a big bold arrow pointing down at the grass", "Arrow points at the grass, not the cow.", False),
   ("A cow munching a mouthful of grass with blades sticking out of its mouth, a tuft of tall grass on the ground with a big bold arrow pointing at it", "Grass in the mouth and on the ground, arrow at the grass.", False)],
 "mad": [
   ("A furious cartoon girl with arms folded tightly across her chest, a really really mad face: eyebrows slanted sharply down in a deep V, narrowed glaring eyes, gritted teeth in a big frown, steam puffing out of her ears, stomping one foot", "Folded arms, and the face is really, really mad.", False),
   ("A very angry cartoon girl with arms crossed, scowling hard with thick angry eyebrows pulled down into a V, eyes squinted, mouth in a tight jagged frown, cheeks puffed, little angry steam clouds above her head", "A scowling, cross-armed girl.", False),
   ("A cartoon girl absolutely furious with arms folded, face scrunched in rage, eyebrows slammed down, teeth clenched and bared, a small dark scribble storm cloud over her head", "Rage face plus a scribble cloud.", False)],
 "wax": [
   ("A lit candle with thick drips of melted wax running down its side and a small puddle of wax at its base, a big bold arrow pointing at the dripping wax", "Candle with an arrow at the wax.", False),
   ("A tall lit candle on a plate, wax drips running down the side, a big bold arrow pointing at the wax drips", "Arrow points at the wax drips.", False),
   ("A short lit candle with lots of melted wax dripping down and pooling on a holder, two bold arrows pointing at the dripping wax", "Lots of wax, two arrows.", False)],
 "rash": [
   ("A cartoon child in a short-sleeved t-shirt scratching the bare skin of their forearm, a rash of many small round bumps drawn on the skin of the arm, itchy lines, uncomfortable face", "The bumps are on the bare arm, not the shirt.", False),
   ("A close-up cartoon bare forearm and hand with a patch of tiny round bumps on the skin, another hand scratching it, itchy squiggle lines", "A close-up of a rash on bare skin.", False),
   ("A cartoon child in shorts and a tank top with an itchy face scratching a bare leg covered in a rash of small bumps on the skin, itchy lines", "Rash on a bare leg.", False)],
 "math": [
   ("A cartoon child with a thinking face and exactly two arms, one hand held up counting on its fingers and the other hand resting on the chin, a big plus sign and equals sign floating beside the head", "Same idea, with regular arms (two).", False),
   ("A cartoon child with exactly two arms sitting at a desk with a thinking face, holding a pencil over a worksheet, a plus sign, a minus sign and an equals sign floating above the head", "Doing math at a desk - two arms.", False),
   ("A cartoon child with exactly two normal arms standing beside a chalkboard, pointing at the chalkboard which shows \"2+2=4\"", "A math problem on the board.", False)],
}
PLAN = [(w, src, opts + ROUND2.get(w, [])) for w, src, opts in PLAN if w not in SKIPPED]
# old options hidden for redo words (slash_2 stays: it was picked)
DROP |= {f"{w}_{n}" for w, k in [("sap", 2), ("lag", 2), ("fang", 2), ("slap", 2), ("crash", 3), ("grass", 3), ("mad", 2), ("wax", 2), ("rash", 2), ("math", 2)] for n in range(1, k + 1)}
DROP |= {"slash_1"}

# rash_3..5 lost their bumps (thin outlines vanish at threshold) -> solid black dots on bare skin
RASH3 = [
   ("A cartoon child in a short-sleeved t-shirt with an itchy uncomfortable face scratching a bare forearm that is covered in a patch of many small solid black dots on the skin, itchy squiggle lines", "The rash is drawn as black dots on the bare arm.", False),
   ("A big close-up of a bare cartoon forearm with a patch of many small solid black dots on the skin, a hand scratching it, itchy squiggle lines", "Close-up of the rash dots on bare skin.", False),
   ("A cartoon child in shorts with an itchy face scratching a bare lower leg covered in a patch of many small solid black dots on the skin, itchy lines", "Rash dots on a bare leg.", False)]
PLAN = [(w, src, opts + (RASH3 if w == "rash" else [])) for w, src, opts in PLAN]
DROP |= {"rash_3", "rash_4", "rash_5"}
