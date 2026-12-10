"""Short-o clipart render plan.

Each word: (word, source, [(subject_prompt, reasoning_sentence, scene?), ...])
source = "bank:-ot" (already in the word bank, no picture yet) or "new:-ock"
(proposed addition from the audit; reject the word itself if you don't want it).
scene=True drops the "isolated on white" clause so a little setting survives.
"""

KID = ("a friendly cartoon child with clearly drawn facial features - round eyes "
       "with pupils, eyebrows, a small nose and mouth")

PLAN = [
 # ---------------- -ot ----------------
 ("cot", "bank:-ot", [
   ("A small folding camping cot bed with a pillow and a folded blanket, seen from the side", "A cot is a small fold-up bed, so the picture is just the bed itself.", False),
   (f"{KID} asleep on a small folding camping cot inside a tent", "Showing a child sleeping on it ties the cot to camping, which kids may know.", True)]),
 ("dot", "bank:-ot", [
   ("A chunky bingo dot marker stamping one big round solid black dot onto a sheet of paper, a few solid black dots already stamped", "Kindergarten rooms use dot markers, so 'dot' is the thing the marker makes.", False),
   (f"{KID} pointing a finger at one single big round solid black dot on a blank sheet of paper", "One big dot with a child pointing at it says 'this is a dot' as plainly as possible.", False),
   ("One big six-sided toy die lying flat, its top face showing a single round solid black dot", "The one-dot face of a die is a dot the children already count in math games.", False)]),
 ("got", "bank:-ot", [
   (f"{KID} holding up a just-opened gift box, arms raised high, delighted surprised face", "Teach it as 'he GOT a present' - the excited face sells receiving something.", False),
   (f"{KID} catching a ball in a baseball glove, small motion lines behind the ball", "Catching a ball is 'I got it!', a phrase kids shout on the playground.", False),
   (f"{KID} proudly holding up a big shiny first-place trophy cup", "Holding a prize says 'she got the trophy'; easy to explain in one line.", False)]),
 ("jot", "bank:-ot", [
   (f"{KID} quickly writing a short note on a small notepad with a pencil, little motion lines by the pencil", "Jot means write something down fast, so a quick note with speed lines.", False),
   ("A small square sticky note with a pencil resting on it and a short wavy scribble of handwriting", "A sticky note is the classic thing you jot on; the scribble is not real letters.", False),
   (f"{KID} holding a clipboard and writing while looking at a bird on a branch", "A child jotting down what they see, like a little scientist taking notes.", False)]),
 ("lot", "bank:-ot", [
   ("A wicker basket overflowing with a huge heap of apples, more apples spilling onto the ground", "Teach it as 'a LOT of apples' - too many to fit in the basket.", False),
   (f"{KID} wobbling while carrying a giant teetering stack of many books up to the chin", "A tower of books is 'a lot of books' and the wobble makes it funny and memorable.", False),
   ("A parking lot seen from above with rows of parked cars between painted lines", "A parking lot is the noun meaning of lot, if you prefer a concrete place.", True)]),
 ("not", "bank:-ot", [
   (f"{KID}, with a serious frowning face and a firm closed mouth, shaking head no and wagging one index finger, curved motion lines beside the head and finger", "Your own idea: a head-shake and finger-wag is the body language for 'not'.", False),
   ("A round chocolate chip cookie inside a bold circle with one thick diagonal slash across it, the universal no symbol", "The no-symbol is a sign kids see on doors; read it as 'NOT allowed'.", False),
   (f"{KID} with a grumpy frowning face, arms crossed and lips pressed shut, turning away from a plate of broccoli", "A child refusing food is 'I'm NOT eating that' - a scene every kid recognises.", False)]),
 ("rot", "bank:-ot", [
   ("A rotten apple with soft sunken patches, a worm poking out, wavy stink lines and two buzzing flies", "Stink lines and flies make it obvious the apple has gone bad, which is rot.", False),
   ("A droopy caved-in rotting jack-o-lantern pumpkin slumping to one side, with wavy stink lines", "An old squished pumpkin after Halloween is a rot example kids have seen.", False),
   ("An old fallen log rotting on the forest floor, crumbly and cracked, with mushrooms growing out of it", "A crumbly log with mushrooms shows rot in nature.", False)]),
 ("tot", "bank:-ot", [
   ("A chubby toddler in a diaper taking wobbly first steps with arms held out for balance", "A tot is a very small child, so a toddler learning to walk.", False),
   ("A tiny toddler sitting on the floor hugging a big teddy bear", "A toddler with a teddy is the cosiest way to show 'a little tot'.", False)]),
 ("blot", "bank:-ot", [
   ("A big messy solid black ink blot splat on a sheet of paper next to a tipped-over ink bottle", "A splat beside a spilled bottle shows a blot and how it got there.", False),
   ("A fountain pen with a big round solid black ink blot dripping from its tip onto paper", "The pen leaking a blob onto the page is the blot itself.", False)]),
 ("knot", "bank:-ot", [
   ("A thick rope tied in one big chunky knot", "A knot is concrete - just a rope tied in a knot.", False),
   (f"{KID} sitting and tying shoelaces into a knot", "Tying shoes is the knot every kindergartner is learning.", False)]),
 ("plot", "bank:-ot", [
   ("A small rectangular garden plot of soil with neat rows of sprouting seedlings and a little picket fence around it", "A garden plot is the concrete meaning: a small patch of ground.", True),
   (f"{KID} kneeling in a small garden patch planting seeds with a trowel", "A child planting in their own patch: 'this is my plot'.", True),
   ("An open storybook with three small pictures on its pages joined by arrows: a castle, then a dragon, then a happy prince and princess", "Story plot - beginning, middle, end - if you'd rather link it to reading.", False)]),
 ("shot", "bank:-ot", [
   (f"{KID} shooting a basketball toward a hoop, a dotted arc showing the ball's path", "A basketball shot is the most kid-friendly meaning of shot.", False),
   (f"{KID} kicking a soccer ball toward a goal net, motion lines behind the ball", "A shot on goal in soccer, the sport most of them play.", False),
   ("A friendly doctor giving a brave teddy bear a shot in the arm with a small syringe", "A doctor's shot, kept gentle by giving it to a teddy bear.", False)]),
 ("slot", "bank:-ot", [
   ("A piggy bank with a coin dropping into the slot on its back, a bold arrow pointing down into the slot", "The coin slot on a piggy bank is a slot every child knows.", False),
   ("A hand pushing an envelope into the slot of a street mailbox", "A mail slot is the other everyday slot.", False)]),
 ("trot", "bank:-ot", [
   ("A horse trotting with one front leg lifted high and bent, small motion lines behind it", "Trot is how a horse moves, so a mid-stride horse with one leg up.", False),
   (f"{KID} riding a happy pony that is trotting, motion lines behind the pony", "A child on a trotting pony adds a fun 'trot, trot, trot' moment.", False)]),
 # ---------------- -op ----------------
 ("pop", "bank:-op", [
   ("A balloon bursting with a bang - jagged burst lines, torn rubber pieces flying, a pushpin beside it", "A balloon going POP is the sound word made visible.", False),
   ("Popcorn kernels popping out of a cooking pot, fluffy popped pieces flying upward with motion lines", "Popcorn pops - kids know the sound and the snack.", False),
   (f"{KID} poking a big soap bubble with one finger as it bursts into little droplets", "Popping a bubble with a finger is a tiny pop every child has made.", False)]),
 ("crop", "bank:-op", [
   ("A farm field with neat rows of tall corn stalks growing, a small tractor at the edge", "Crops are plants a farmer grows in rows, so rows of corn.", True),
   ("A farmer in overalls holding an armful of harvested wheat and carrots beside rows of plants", "A farmer holding the harvest is 'the crop' being picked.", True)]),
 ("drop", "bank:-op", [
   ("One big teardrop-shaped water drop falling, with a small splash of droplets on the ground below", "A drop of water is the simplest picture of drop.", False),
   (f"{KID} with a surprised face accidentally dropping a toy truck, a bold arrow showing the truck falling down", "The verb: letting something fall, with an arrow like your 'sat' picture.", False),
   ("A kitchen faucet with a single drop dripping from the spout", "A dripping tap shows one drop at a time.", False)]),
 ("flop", "bank:-op", [
   ("A fish flopping on a wooden dock, body curved, curved motion lines around it", "A fish out of water flops around - funny and clear.", False),
   (f"{KID} flopping backward onto a bed with arms spread wide, motion lines", "Flopping onto your bed when you're tired - every kid does it.", False),
   ("A tired floppy-eared puppy flopping down flat on its belly, ears spread out", "A puppy flopping down is a cute way to say flop.", False)]),
 ("plop", "bank:-op", [
   ("A frog leaping into a pond with a round splash and ripple rings", "Plop is the sound a frog makes landing in water.", False),
   ("A big scoop of mashed potatoes plopping onto a plate, small splat lines", "Food plopped onto a plate - a lunch-line sound.", False),
   ("A round pebble plopping into a puddle with a small splash and ripples", "A pebble going plop in a puddle is quick to explain.", False)]),
 ("prop", "bank:-op", [
   ("A table holding a toy crown, a cape and a magic wand, ready for a school play", "Props are the things actors use in a play.", False),
   ("A cardboard box propped up on one side by a stick, held up at an angle", "To prop is to hold something up with a support, like this stick.", False),
   (f"{KID} propping up a leaning tower of blocks with both hands so it won't fall", "A child holding the tower up is 'propping' it - easy to act out.", False)]),
 # ---------------- -og ----------------
 ("bog", "bank:-og", [
   ("A small swampy bog with cattails, lily pads and a frog sitting on a mossy log", "A bog is a wet swampy place, shown with cattails and a frog.", True),
   ("A rubber boot stuck deep in thick sticky bog mud with bubbles", "Getting stuck in the mud is what a bog is famous for.", False)]),
 ("cog", "bank:-og", [
   ("A single gear wheel with square teeth all around its edge and a hole in the middle", "A cog is a gear wheel, so one gear.", False),
   ("Two gear wheels meshed together with curved arrows showing them turning", "Two gears turning shows how cogs work together.", False)]),
 ("fog", "bank:-og", [
   ("A little house and two trees half hidden behind thick horizontal wavy bands of fog", "Wavy bands hiding a house is how fog looks in line art.", True),
   ("A lighthouse shining its beam through thick wavy bands of fog over the sea", "A lighthouse exists to help ships in fog.", True),
   ("A cartoon child with a worried face walking slowly with arms stretched forward, the lower half of the picture hidden behind thick horizontal wavy bands of fog", "A child who can barely see is 'lost in the fog'.", False)]),
 ("hog", "bank:-og", [
   ("A big fat hog standing in a farmyard, round belly and curly tail", "A hog is a big pig.", False),
   ("A big happy hog rolling in a mud puddle", "A hog wallowing in mud is the picture kids expect.", False)]),
 ("smog", "bank:-og", [
   ("A city skyline with tall buildings and factory chimneys under a thick hanging cloud of dirty haze", "Smog is dirty air over a city, so chimneys and a heavy cloud.", True),
   (f"{KID} holding their nose beside a factory with puffing smokestacks", "A child pinching their nose makes 'yucky air' clear.", False)]),
 # ---------------- -ob ----------------
 ("bob", "bank:-ob", [
   ("A round fishing bobber floating on water with ripple rings, a fishing line rising from it", "A bobber bobs on the water - the thing named after the word.", False),
   (f"{KID} bobbing for apples in a tub of water", "Bobbing for apples - a party game the word comes from.", False),
   ("A small toy sailboat bobbing on waves, with a curved up-and-down arrow beside it", "Bobbing up and down on waves, the arrow showing the motion.", False)]),
 ("cob", "bank:-ob", [
   ("An ear of corn on the cob with the husk peeled halfway back", "Corn on the cob - the cob is the ear of corn.", False),
   (f"{KID} happily eating corn on the cob, holding it with both hands", "A child munching corn on the cob is familiar from summer dinners.", False)]),
 ("job", "bank:-ob", [
   (f"{KID} watering a classroom plant with a small watering can", "Classroom jobs: 'your job is plant waterer' - kids have job charts.", False),
   ("A construction worker in a hard hat and tool belt holding a hammer, ready for work", "A worker in a hard hat is a grown-up going to their job.", False),
   ("A firefighter, a doctor and a chef standing side by side smiling", "Community helpers - three people with three different jobs.", False)]),
 ("mob", "bank:-ob", [
   ("A mob of seagulls crowding and squawking around one single french fry on the ground", "A crowd of seagulls fighting over a fry is a funny, memorable mob.", False),
   ("A big crowd of excited children pushing together around an ice cream truck", "Kids mobbing the ice cream truck is a mob they'd understand.", False),
   ("A big tightly packed crowd of people all squeezed together", "Plain crowd of people, the dictionary meaning.", False)]),
 ("sob", "bank:-ob", [
   ("A crying child sobbing loudly: eyebrows tilted up in sadness, eyes squeezed shut, big tear drops streaming down both cheeks, mouth open in a wail", "Sob is crying hard, so big tears and an open mouth.", False),
   ("A very sad crying puppy with droopy ears, eyebrows tilted up, big tear drops falling from both eyes, frowning mouth", "A crying puppy is gentler for children who don't like sad faces.", False),
   ("A crying child with a sad frowning face and big tear drops on the cheeks, holding a toy robot broken into two pieces", "The broken toy tells the reason for the sobbing.", False)]),
 ("glob", "bank:-ob", [
   ("An open hand holding a big gooey blob of slime that oozes and drips down between the fingers in long drips", "Slime is the glob kids love - gooey and drippy.", False),
   ("A glue bottle squeezing out one big round glob of glue onto paper", "A glob of glue is classroom-familiar (and a lesson in 'too much glue').", False),
   ("A toothbrush with a huge fat swirl of toothpaste piled on top of the bristles, a toothpaste tube beside it", "A fat glob of toothpaste is an everyday glob.", False)]),
 ("knob", "bank:-ob", [
   ("A round door knob on a wooden door", "A door knob is the clearest knob.", False),
   ("A hand turning a round door knob, a curved arrow showing the turn", "Adding the hand and arrow shows what a knob is for.", False)]),
 ("slob", "bank:-ob", [
   ("A boy lounging on a couch in a messy room surrounded by scattered clothes, socks and snack wrappers", "A slob is someone very messy, so the mess does the talking.", False),
   ("A cartoon pig at a dinner table eating messily, crumbs flying and food on its face", "A pig making a mess at the table is a playful, non-mean slob.", False),
   ("A cartoon child at a table with spaghetti sauce smeared all over the cheeks, noodles on the head, food splats all over the shirt, grinning", "A happy messy eater - silly, not insulting.", False)]),
 # ---------------- -ong ----------------
 ("gong", "bank:-ong", [
   ("A large round gong hanging in a wooden frame being struck with a padded mallet, sound lines around it", "A gong is an object; the sound lines show it ringing.", False),
   (f"{KID} hitting a big round gong with a mallet, covering one ear, sound lines", "A child banging the gong is a fun, loud picture.", False)]),
 ("song", "bank:-ong", [
   (f"{KID} singing with mouth open wide and music notes floating out", "Music notes coming out of a mouth means singing a song.", False),
   ("A little bird on a branch singing with music notes floating up", "A bird singing is the classic song picture.", False)]),
 ("prong", "bank:-ong", [
   ("A dinner fork, close up, showing its long pointed prongs", "Prongs are the points on a fork.", False),
   ("A farmer's pitchfork with long prongs stuck into a pile of hay", "A pitchfork has big obvious prongs.", False)]),
 ("strong", "bank:-ong", [
   ("A full-body cartoon child standing in a strongman pose, both arms raised and bent at the elbow, flexing big round bicep muscles, proud grin", "Flexing muscles is the universal 'strong' pose.", False),
   (f"{KID} lifting a big toy barbell over the head", "Lifting something heavy shows strength in action.", False),
   ("A cartoon ant with six legs and two antennae, standing on its back legs and lifting a huge leaf high above its head", "An ant lifting something huge is the 'strongest bug' fact kids love.", False)]),
 ("wrong", "bank:-ong", [
   ("A full-body cartoon child with a puzzled frowning face looking down at their sneakers, which are on the wrong feet so the toes curve outward away from each other", "Shoes on the wrong feet - every kindergartner has done it.", False),
   ("A cartoon child with a frustrated frowning face pressing a big jigsaw puzzle piece against a puzzle where the hole is a completely different shape", "A puzzle piece that won't fit is 'the wrong piece'.", False),
   ("A hand giving a big thumbs down", "Thumbs down is the hand sign for 'that's wrong'.", False)]),
 # ------------- short o in other lists (cl-, fl-, -st ...) -------------
 ("clock", "bank:cl-", [
   ("A round wall clock with numbers shown as simple tick marks and two hands", "A clock is concrete; tick marks instead of numbers keep it text-free.", False),
   ("A classic twin-bell alarm clock with tick marks on the face", "The alarm clock is the cartoon-classic clock.", False)]),
 ("cloth", "bank:cl-", [
   ("A neatly folded square of cloth with stitched edges", "A folded piece of cloth is the plain noun.", False),
   (f"{KID} wiping a table with a cloth, small sparkle lines on the clean part", "Wiping the table with a cloth shows what cloth is for.", False)]),
 ("flock", "bank:fl-", [
   ("A flock of birds flying together in a V shape", "A flock is a group of birds flying together.", False),
   ("A flock of fluffy sheep grazing together in a group", "A flock of sheep is the other common flock.", False)]),
 ("slop", "bank:sl-", [
   ("A farmer pouring a bucket of slop into a trough while happy pigs eat", "Slop is the mushy food pigs eat.", False),
   ("A bowl of soup sloshing and slopping over its edge as it is carried, drips flying", "Slopping soup over the bowl's edge shows the verb.", False)]),
 ("cross", "bank:cr-", [
   (f"A crossing guard holding up a stop paddle while {KID} walks across a striped crosswalk", "Crossing the street with the crossing guard is school-routine.", False),
   (f"{KID} crossing a little wooden bridge over a stream, an arrow showing the way across", "Walking across a bridge shows the verb 'cross'.", False),
   (f"{KID} with arms folded and a grumpy cross frown", "Cross also means grumpy - a cross face.", False)]),
 ("frost", "bank:fr-", [
   ("A square window with four panes, each pane covered in frost drawn as simple outlined feathery fern-like ice crystal shapes", "Frost is the icy pattern on a cold window.", False),
   ("Blades of grass and a leaf covered in spiky frost crystals, a small snowflake above", "Frost on grass is what they see on a cold morning walk.", False),
   (f"{KID} in a winter hat scraping frost off a car windshield with an ice scraper", "Scraping frost off the car is a winter morning job.", False)]),
 ("snob", "bank:sn-", [
   ("A cat with its nose in the air and eyes closed, turning away from a plain food bowl", "A snooty cat refusing ordinary food is a gentle snob.", False),
   ("A cartoon child in profile with the chin and nose tilted high up toward the sky, eyes closed, a snooty unimpressed pout, arms crossed", "Nose in the air is the classic 'snob' pose.", False)]),
 ("bond", "bank:-nd", [
   ("Two children hugging each other with small hearts floating above them", "A bond is a close friendship, shown as two friends hugging.", False),
   ("Two hands clasped together in a handshake", "A handshake is a promise or bond.", False),
   ("A glue bottle squeezing glue between two wooden blocks being pressed together", "Glue bonds things together - the 'stick together' meaning.", False)]),
 ("fond", "bank:-nd", [
   (f"{KID} hugging a happy puppy with little hearts floating above", "Fond means you really like something - hugging a puppy with hearts.", False),
   (f"{KID} cuddling a favourite worn teddy bear and smiling with eyes closed", "A treasured teddy is 'I'm fond of my bear'.", False),
   (f"A grandmother and {KID} hugging, small hearts above", "A grandparent hug for a warm 'fond' feeling.", False)]),
 ("lost", "bank:-st", [
   ("A small puppy sitting alone looking around with big sad eyes and a question mark above its head", "A lost puppy who doesn't know where home is.", False),
   ("A single mitten lying alone in the snow", "A lost mitten - every winter classroom has one.", False),
   (f"{KID} with a worried confused face standing at a fork in a forest path, a question mark above the head", "A child who doesn't know which way to go is lost.", False)]),
 ("stomp", "bank:-mp", [
   (f"{KID} in rain boots stomping in a puddle with a big splash", "Puddle stomping is the joyful version of stomp.", False),
   ("A cartoon dinosaur stomping with one foot raised and big footprints behind it", "Dinosaurs stomp - kids will act it out.", False),
   ("A full-body cartoon child having a tantrum: angry frowning face, fists clenched at the sides, one knee raised high and the foot slamming down, jagged impact lines under that foot", "An angry stomp, if you want the emotion version.", False)]),
 ("chomp", "bank:-mp", [
   ("Close-up of a cartoon child taking a huge bite out of a big apple, teeth sunk into the apple, a large bite-shaped chunk missing from it, cheeks puffed out", "Chomp is a big bite - a child biting an apple.", False),
   ("A cartoon alligator snapping its jaws shut with motion lines", "Alligator jaws going CHOMP - kids already do the arm motion.", False),
   ("A cartoon shark with a big open toothy grin chomping toward a fish", "A shark chomp is very memorable.", False)]),
 ("romp", "bank:-mp", [
   ("Two playful puppies romping and tumbling together, motion lines", "Romp means rough happy play, like puppies tumbling.", False),
   ("Two children jumping and playing in a big pile of autumn leaves, leaves flying", "Playing wildly in leaves is a romp.", False),
   ("Two kittens wrestling and tumbling playfully", "Kittens playing rough is another romp.", False)]),
 # ---------------- proposed NEW words ----------------
 ("dock", "new:-ock", [
   ("A wooden dock on a lake with a small rowboat tied to a post", "A dock is where boats tie up.", True),
   (f"{KID} sitting on the end of a wooden dock fishing", "Fishing off a dock is a summer memory.", True)]),
 ("lock", "new:-ock", [
   ("A closed padlock with a key beside it", "A padlock is the clearest lock.", False),
   ("A key turning in the keyhole of a door lock, a curved arrow showing the turn", "A key in a lock shows what locks do.", False)]),
 ("rock", "new:-ock", [
   ("A big rock boulder sitting on the ground with a few small pebbles around it", "A rock is just a rock.", False),
   (f"{KID} holding up a smooth round rock and looking at it closely", "Rock collecting is a kid favourite.", False)]),
 ("sock", "new:-ock", [
   ("A single striped sock", "One sock is the whole word.", False),
   ("Two socks hanging on a clothesline with clothespins", "A pair of socks on the line, if you want two.", False)]),
 ("block", "new:-ock", [
   ("A stack of toy wooden building blocks, square cubes and a triangle on top", "Toy blocks from the block centre.", False),
   (f"{KID} building a tower of toy blocks", "A child stacking blocks shows them in use.", False)]),
 ("shock", "new:-ock", [
   (f"{KID} with a shocked face - eyes wide, mouth a round O, hair standing straight up", "Shock is a huge surprise, shown with a cartoon shocked face.", False),
   ("A cartoon child with a startled wide-eyed face jerking one finger back from a door knob, a small zigzag lightning spark jumping between the fingertip and the knob, hair sticking up", "A static shock from a door knob - they all know the zap.", False),
   ("A cartoon cat with all its fur standing on end in shock", "A puffed-up startled cat is a classic shock picture.", False)]),
 ("ox", "new:-ox", [
   ("A big ox with long curved horns standing", "An ox is an animal; horns tell it apart from a cow.", False),
   ("An ox with a wooden yoke pulling a small wooden cart", "An ox pulling a cart is how oxen are pictured in stories.", False)]),
 ("nod", "new:-od", [
   (f"{KID} nodding yes with a smile, small up-and-down curved motion arrows beside the head", "Nodding yes, with arrows like your 'sat' picture.", False),
   ("A sleepy cartoon child sitting at a school desk with eyes closed and head drooping forward onto one hand, falling asleep", "'Nodding off' - a sleepy head dropping forward.", False),
   ("A dog nodding its head, small up-and-down curved motion arrows beside its head", "A nodding dog for a sillier version.", False)]),
 ("pod", "new:-od", [
   ("An open pea pod showing a row of round peas inside", "A pea pod is the everyday pod.", False),
   ("A pod of three dolphins leaping out of the waves together", "A group of dolphins is called a pod.", False)]),
 ("rod", "new:-od", [
   ("A fishing rod with a reel and a line curving down to a hook", "A fishing rod is the clearest rod.", False),
   (f"{KID} holding a bent fishing rod with a fish on the line", "A child with a fishing rod and a catch.", False)]),
 ("cod", "new:-od", [
   ("A cod fish swimming, side view, with fins and a little chin barbel", "A cod is a type of fish.", False),
   ("A smiling fisherman holding up a big cod fish", "A fisherman with his catch, 'he caught a cod'.", False)]),
 ("prod", "new:-od", [
   (f"{KID} gently prodding a sleeping dog with one finger", "To prod is to poke - a gentle poke at a sleepy dog.", False),
   (f"{KID} prodding a jellyfish on the beach with a long stick", "Poking something with a stick is the textbook prod.", False),
   ("A cartoon child poking the shoulder of another child with one pointed finger; the poked child turns around looking surprised", "A poke on the shoulder: 'he prodded me'.", False)]),
 ("boss", "new:-oss", [
   ("A bear in a necktie standing and pointing, giving directions to two smaller bears carrying boxes", "The boss is the one who tells others what to do.", False),
   (f"{KID} wearing a hard hat and pointing, directing two other kids building a sandcastle", "A child in charge of the sandcastle team is a kid-sized boss.", False),
   ("A head chef in a tall chef's hat pointing at two cooks working in a kitchen", "The head chef is boss of the kitchen.", False)]),
 ("moss", "new:-oss", [
   ("A big rounded stone with a thick fuzzy cushion of moss on top, the moss drawn as many tiny curly tufts, a few small stones nearby", "Moss is the soft green fuzz on rocks.", False),
   ("A tree trunk with patches of fuzzy moss growing up one side", "Moss on a tree, as seen on nature walks.", False)]),
 ("toss", "new:-oss", [
   (f"{KID} tossing a ball up into the air, a curved dotted line showing the ball's path", "Toss means throw gently up - a ball and its arc.", False),
   (f"{KID} tossing a pancake up from a frying pan", "Tossing a pancake is a fun toss.", False)]),
 ("floss", "new:-oss", [
   ("Close-up of a cartoon child with a big open-mouthed grin showing teeth, both hands holding a thin string of dental floss stretched between two front teeth", "Flossing your teeth - the dentist-visit word.", False),
   ("A small round dental floss container with a thin strand of floss pulled out of its lid, next to a toothbrush", "The floss itself, if you'd rather show the thing.", False)]),
 ("soft", "new:-oft", [
   (f"{KID} hugging a big fluffy pillow with a dreamy smile", "Hugging a fluffy pillow is how 'soft' feels.", False),
   (f"{KID} gently petting a fluffy kitten", "A fluffy kitten is the softest thing kids touch.", False),
   ("A single fluffy feather floating down gently", "A feather is a classic 'soft as a feather'.", False)]),
 ("moth", "new:-oth", [
   ("A moth with fuzzy wings spread wide and feathery antennae", "A moth is an insect; feathery antennae tell it from a butterfly.", False),
   ("Two moths fluttering around a glowing porch light", "Moths around a light is how kids usually see them.", False)]),
 ("broth", "new:-oth", [
   ("A bowl of steaming broth with a spoon, wavy steam lines", "Broth is a thin soup, so a steaming bowl.", False),
   ("A big cooking pot of broth steaming on a stove with a ladle", "A soup pot of broth for a kitchen version.", False)]),
 ("golf", "new:-olf", [
   (f"{KID} swinging a golf club at a golf ball on a tee", "Golf is a sport: a child mid-swing.", False),
   ("A golf ball on a tee beside a golf club, a flag on a hole in the background", "Ball, club and flag together say golf.", False)]),
 ("doll", "new:-oll", [
   ("A rag doll with yarn hair and a dress, sitting", "A rag doll is the clearest doll.", False),
   (f"{KID} hugging a doll", "A child hugging a doll shows it as a toy.", False)]),
 ("honk", "new:-onk", [
   ("A small cartoon car honking its horn with bold sound lines coming from the front", "Honk is the car horn sound, shown with sound lines.", False),
   ("A goose with its beak open honking, sound lines coming out", "Geese honk too - a funny farm sound.", False)]),
]

# Flagged in the audit; deliberately NOT rendered.
SKIPPED = {
  "bong": "drug-paraphernalia meaning; recommend removing from the -ong list",
  "gob":  "British slang (mouth / spit); recommend removing from the -ob list",
  "throng": "too obscure for K-1; recommend removing from the -ong list",
}

# Rendered twice and still wrong (Krea2 drew a plain smiling kid / hollow shape);
# hidden from review. Every one of these words still has a good option left.
DROP = {"dot_2", "blot_2", "sob_1", "glob_1", "slob_3", "floss_1"}

# ---------------- Round 2 (after review 2026-12-10) ----------------
# Rejected round-1 options are hidden; new options continue the numbering.
DROP |= {"rot_1", "rot_2", "rot_3", "tot_1", "tot_2", "bog_1", "bog_2", "glob_2", "glob_3",
         "romp_1", "romp_2", "romp_3", "shock_1", "shock_2", "shock_3", "nod_1", "nod_2",
         "nod_3", "floss_2"}
ROUND2 = {
 "rot": [
   ("A rotten old banana lying on its side, the peel covered in solid black spots and patches, the whole banana limp, wilted and drooping in the middle", "Your idea: a spotty, wilted banana is the rot every kid has seen in the fruit bowl.", False),
   ("A single overripe banana, peel freckled all over with solid black spots, the stem end bent and floppy, two small wavy stink lines above it", "Same banana with stink lines added, in case the spots alone don't say 'rotten'.", False)],
 "tot": [
   ("Three tater tots on a small round plate: little golden cylinder-shaped potato nuggets with a bumpy crispy texture", "Your idea: three tater tots, the cafeteria food they all know.", False),
   ("Three tater tots lined up in a neat row next to a small cup of ketchup", "Tater tots with ketchup, if the plate version looks like plain rocks.", False)],
 "frost": [
   ("One obvious single square window in a wooden frame, a simple six-pointed snowflake floating outside behind the glass, and fogged-up frost creeping in from the four corners of the glass", "Your idea: one window, a snowflake behind it, frost in the corners.", False),
   ("A simple arched window with a big six-pointed snowflake behind the glass, frosty curled ice patches in each corner of the glass", "Same idea with a rounder window and bigger snowflake.", False)],
 "shock": [
   ("Pikachu from Pokemon standing and smiling, a bold zigzag lightning-bolt electric shock crackling off the tip of his tail", "Your idea: Pikachu with an electric shock coming off his tail.", False),
   ("Pikachu from Pokemon in a cheerful pose, jagged electric sparks and zigzag lightning shooting out from his lightning-bolt-shaped tail", "Pikachu again, with more sparks so 'shock' reads instantly.", False)],
 "nod": [
   ("A cartoon child's head and shoulders, smiling, with exactly two bold curved arrows beside the head - one pointing up and one pointing down - and small wiggle motion lines under the chin", "Your idea: a nodding head, one up arrow, one down arrow, wiggle under the chin.", False),
   ("A smiling cartoon child's head tilted slightly forward, one curved arrow above the forehead pointing up and one curved arrow below the chin pointing down, short wiggle lines just under the chin", "Same nod, with the arrows placed above and below the head instead of beside it.", False)],
 "floss": [
   ("A cartoon boy flossing his teeth: both hands hold a strand of dental floss that goes between two of his front teeth, mouth open wide in a big grin", "Your idea: a boy flossing with both hands, the floss between his teeth.", False),
   ("Close-up of a cartoon boy's face and hands, each hand pinching one end of a thin string of dental floss, the floss slipped down between his top front teeth", "A closer view so the floss between the teeth is easy to see.", False)],
 "bog": [
   ("Shrek standing happily in his muddy swamp with cattails and a wooden outhouse behind him", "Shrek's swamp is the most famous bog kids know - 'Shrek lives in a bog'.", True),
   ("A cartoon child with a surprised face sinking up to the knees in squishy bog mud, cattails around, bubbles in the mud", "Getting stuck in a bog, told from a child's point of view.", False),
   ("An alligator's eyes and snout peeking out of a murky swamp with cattails, lily pads and a dead tree stump", "A swamp with an alligator peeking out says 'wet, mucky place'.", True)],
 "glob": [
   ("A spoon with a big wobbly glob of jello sliding off it, wobble lines around the jello", "A wobbly glob of jello falling off a spoon is funny and clear.", False),
   ("A ketchup bottle squirting one big glob of ketchup onto a pile of french fries", "A glob of ketchup on fries - kids know the 'splort'.", False),
   ("An open tub of slime with a big gooey glob oozing over the rim and dripping down the side", "Slime oozing out of its tub, since the hand version failed.", False)],
 "romp": [
   ("Bluey and Bingo from Bluey romping and tumbling playfully in the backyard grass, laughing", "Bluey and Bingo's rough-and-tumble play is exactly what a romp is.", True),
   ("A laughing cartoon child and a happy dog rolling and wrestling together in the grass, motion lines", "A kid and dog rolling around shows rowdy play.", False),
   ("Three laughing cartoon children chasing each other around a playground, one jumping, motion lines everywhere", "Kids running wild at recess is a romp.", False)],
}
PLAN = [(w, src, opts + ROUND2.get(w, [])) for w, src, opts in PLAN]

DROP |= {"shock_4", "nod_5", "glob_4", "floss_4"}
PLAN = [(w, src, opts + ([
   ("A cartoon boy with his mouth open wide showing a clear row of big square white teeth, his two hands up at his mouth pulling a long thin line of dental floss tight, the floss line passing down between two of the top front teeth", "Your idea again, with the teeth drawn big so the floss between them shows.", False),
   ("A big friendly cartoon tooth character with arms, holding a long thin strand of dental floss in both hands and flossing beside a second smiling tooth", "A backup: tooth characters flossing, like the dentist posters.", False),
 ] if w == "floss" else [])) for w, src, opts in PLAN]
DROP |= {"floss_5"}
