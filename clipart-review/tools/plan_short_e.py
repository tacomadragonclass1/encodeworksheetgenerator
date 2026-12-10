"""Short-e clipart render plan. Same shape as plan_short_o.py:
(word, source, [(subject_prompt, reasoning_sentence, scene?), ...])

Lessons carried over from short o:
- Krea2 draws a smiling kid portrait and DROPS the action unless the prompt
  opens with the action and the facial expression, so people prompts lead with both.
- "solid black" in a subject keeps that shape filled (dots, spots, blots).
- No letters anywhere (no z's for sleep, no N/E/S/W on a compass, no L-hand for left).
"""

PLAN = [
 # ---------------- -et ----------------
 ("bet", "bank:-et", [
   ("Two cartoon children crouched at a finish line, each excitedly pointing at a different snail in a two-snail race, one child cheering", "'I bet my snail wins!' - two kids each betting on a snail.", False),
   ("Two cartoon children shaking hands with confident grins while one points at a big glass jar full of jellybeans", "Betting on how many jellybeans are in the jar, like the class estimation jar.", False),
   ("A cartoon child with a sly confident grin and arms crossed, standing beside a basketball hoop, holding a basketball under one arm", "'I bet I can make it!' - a confident kid before the shot.", False)]),
 ("get", "bank:-et", [
   ("A cartoon child standing on tiptoes, stretching one arm up high to get a cookie jar from a tall kitchen shelf", "Reaching up to get the cookie jar is 'get' as an action.", False),
   ("A happy dog running at full speed to get a thrown stick, motion lines behind the dog, a child's arm in the corner having just thrown it", "'Go get it!' - a dog playing fetch.", False),
   ("A cartoon child opening a mailbox and pulling out a letter with a delighted face", "Getting the mail: 'I got a letter!'", False)]),
 ("let", "bank:-et", [
   ("A cartoon child holding a front door wide open to let a happy dog run inside, an arrow showing the dog going in", "'Let the dog in' - the child allowing the dog through.", False),
   ("A cartoon child with a gentle smile opening a little birdcage door and letting a small bird fly out free", "Letting the bird go free is a kind, clear 'let'.", False),
   ("A cartoon child stepping aside and waving another child ahead of them through a doorway, polite smile", "'Let her go first' - stepping aside for a friend.", False)]),
 ("met", "bank:-et", [
   ("Two cartoon children meeting for the first time, both waving hello with friendly surprised smiles", "'We met today' - two kids saying hi for the first time.", False),
   ("A cartoon child kneeling and meeting a small puppy nose to nose, both curious", "Meeting a new puppy, nose to nose.", False)]),
 ("set", "bank:-et", [
   ("A dinner table neatly set for one: a round plate in the middle, a fork on the left, a knife and spoon on the right, a cup at the top", "A set table - kids help 'set the table' at home.", False),
   ("A big round sun setting behind rolling hills, half the sun hidden, with a few rays", "The sun 'sets' at night - a sunset.", False),
   ("A cartoon child carefully setting a flower vase down on a table with both hands, a short arrow pointing down", "Setting something down gently, with an arrow like your 'sat' picture.", False)]),
 # ---------------- -en ----------------
 ("den", "bank:-en", [
   ("A mother fox and two baby foxes peeking out of their cosy den, a hole dug under big tree roots", "A den is an animal's home - a fox family in theirs.", False),
   ("A bear curled up asleep inside its den, a small rocky cave", "A sleeping bear in its den, like in winter stories.", False)]),
 ("when", "bank:-en", [
   ("A cartoon child with a curious puzzled face pointing at a big wall clock, a large question mark floating above the child's head", "'When?' is a time question, so a child asking the clock.", False),
   ("A cartoon child sitting with chin in hands, waiting at a window, looking at a wall calendar with a question mark above the head", "'When is my birthday?' - waiting and checking the calendar.", False),
   ("A cartoon child with an eager face staring through an oven window at cookies baking, a kitchen timer beside the oven, a question mark above the head", "'When will they be ready?' - waiting for cookies.", False)]),
 ("then", "bank:-en", [
   ("Two panels side by side with a bold arrow between them: on the left a cartoon child brushing teeth, on the right the same child asleep in bed", "A 'first, then' board: first brush teeth, then bed.", False),
   ("Two panels side by side with a bold arrow between them: on the left a small seed in soil, on the right a tall flower blooming", "First a seed, then a flower - 'then' as what comes next.", False),
   ("Two panels side by side with a bold arrow between them: on the left a cartoon child with muddy hands, on the right the same child washing hands at a sink", "First muddy hands, then washing - a routine they know.", False)]),
 # ---------------- -ed ----------------
 ("led", "bank:-ed", [
   ("A cartoon child proudly walking at the front of a line of classmates down a school hallway, the line leader", "Line leader! The child at the front led the class.", False),
   ("A mother duck leading a line of four little ducklings, a curved arrow showing the way", "A mama duck who led her ducklings.", False),
   ("A cartoon child walking ahead and leading a pony by a rope", "Leading a pony by the rope.", False)]),
 ("red", "bank:-ed", [
   ("A traffic light with the top light filled solid black and the middle and bottom lights empty white circles, a bold arrow pointing at the top light", "In black and white, red becomes 'the stop light at the top'.", False),
   ("A group of red things together: a fire truck, a strawberry, an apple and a ladybug", "Things kids know are red - you name the color.", False),
   ("A cartoon child coloring a big heart with a crayon, the heart filled solid black", "Coloring a heart - 'she colored it red'.", False)]),
 ("wed", "bank:-ed", [
   ("A happy bride in a veil and a groom in a suit holding hands in front of a tiered wedding cake", "To wed is to get married - a bride and groom.", False),
   ("A tall tiered wedding cake with two small bride and groom figures on top", "A wedding cake says 'wedding' without any people.", False)]),
 ("bled", "bank:-ed", [
   ("A cartoon child sitting on the ground with a brave little frown looking at a scraped knee with one small drop, a parent's hand putting on a bandage", "Kept gentle: a scraped knee getting a bandage.", False),
   ("A cartoon child's hand holding up one finger wrapped in a bandage, a small brave smile", "A bandaged finger - 'my finger bled'.", False)]),
 ("fled", "bank:-ed", [
   ("Three little mice running away fast from a cat, big motion lines behind the mice, the cat pouncing", "Mice fleeing a cat - fled means ran away.", False),
   ("A flock of birds flying away fast from a cat that is leaping at them, motion lines", "Birds that fled from the cat.", False),
   ("Two laughing cartoon children running away from a lawn sprinkler spraying water, motion lines", "Kids running from the sprinkler - a happy 'fled'.", False)]),
 # ---------------- -eg ----------------
 ("keg", "bank:-eg", [
   ("A small wooden keg barrel with metal bands lying on its side, a little tap on the front", "A keg is a small barrel.", False),
   ("A cartoon pirate sitting on a wooden keg barrel on a ship deck", "A pirate on a keg - kids picture kegs on pirate ships.", False)]),
 ("peg", "bank:-eg", [
   ("A row of coat pegs on a classroom wall with a backpack and a jacket hanging on two of them", "Coat pegs, like the ones in their classroom.", False),
   ("A wooden pegboard toy with round pegs standing in some of its holes", "A peg toy from the fine-motor table.", False),
   ("A wooden clothes peg clipping a shirt to a washing line", "A clothes peg on the washing line.", False)]),
 # ---------------- -est ----------------
 ("best", "bank:-est", [
   ("A cartoon child with a huge proud smile standing on the top step of a three-step winners' podium, holding up a medal on a ribbon", "First place - the best!", False),
   ("Two cartoon best friends with arms around each other's shoulders, big smiles", "Best friends - a kind of 'best' kids say every day.", False),
   ("A cartoon child giving two big thumbs up next to a big five-pointed star", "Thumbs up and a gold star: 'the best'.", False)]),
 ("pest", "bank:-est", [
   ("A cartoon child with an annoyed frowning face swatting at a buzzing fly circling their head, dotted flight path", "A fly buzzing around your head is a pest.", False),
   ("A sneaky raccoon digging in a tipped-over trash can, garbage spilling out", "A raccoon in the trash is the classic pest.", False),
   ("A little mouse nibbling a wedge of cheese on a kitchen counter", "A mouse in the kitchen is a pest.", False)]),
 ("rest", "bank:-est", [
   ("A cartoon child lying on a nap mat with a small pillow, eyes closed and a peaceful smile, a teddy bear beside them", "Rest time on a nap mat, like in class.", False),
   ("A cartoon child relaxing in a hammock between two trees, eyes closed, peaceful", "Resting in a hammock.", False),
   ("A tired dog lying down resting its head on its paws, eyes half closed", "A dog resting its head on its paws.", False)]),
 ("test", "bank:-est", [
   ("A cartoon child sitting at a desk with a focused face, filling in bubbles on a test paper with a pencil", "Taking a test at a desk.", False),
   ("A cartoon child in safety goggles with a curious face holding up a bubbling test tube", "A science test - testing what's in the tube.", False),
   ("A cartoon child dipping one toe into a swimming pool to test the water, a shivering face", "Testing the water with a toe.", False)]),
 ("vest", "bank:-est", [
   ("A puffy zip-up vest with no sleeves", "A vest is a jacket with no sleeves.", False),
   ("A cartoon child wearing a sleeveless puffy vest over a long-sleeve shirt, smiling", "A child wearing a vest so it's clear it has no sleeves.", False)]),
 ("west", "bank:-est", [
   ("A cowboy on a horse riding toward a big setting sun over a desert with cactus, an arrow pointing toward the sun", "The sun sets in the west - riding off into the sunset.", True),
   ("A compass rose with four arrow points and no lettering, the left-pointing arrow filled solid black and the other three empty", "A compass with west filled in, no letters.", False),
   ("A covered wagon pulled by horses heading toward a setting sun", "Wagons going west, like in pioneer stories.", True)]),
 ("zest", "bank:-est", [
   ("A hand rubbing a lemon on a small grater, thin curls of lemon peel falling into a bowl", "Zest is the grated peel of a lemon.", False),
   ("A lemon with a few curly strips of peel coming off it, a small grater beside it", "Lemon zest curls next to the lemon.", False)]),
 ("chest", "bank:-est", [
   ("An open wooden pirate treasure chest overflowing with round coins, pearls and jewels", "A treasure chest - every kid knows one.", False),
   ("A cartoon child pointing to the middle of their own chest with one finger, a proud smile", "Your chest is a body part too.", False)]),
 ("crest", "bank:-est", [
   ("A big ocean wave curling over at its crest, foam on top", "The crest is the top of a wave.", False),
   ("A proud rooster with a big crest on its head, side view", "A rooster's crest is the bumpy comb on its head.", False),
   ("A cartoon child standing on the crest of a hill with arms raised, hills below", "Standing on the crest, the very top of a hill.", False)]),
 # ---------------- -end ----------------
 ("lend", "bank:-end", [
   ("A cartoon child with a kind smile handing a pencil to a classmate who has an empty hand held out", "'Can you lend me a pencil?' - a classroom moment.", False),
   ("A cartoon child holding an umbrella over a friend in the rain, sharing it", "Lending a friend your umbrella.", False)]),
 ("mend", "bank:-end", [
   ("A grandmother with glasses sewing a patch onto the knee of torn pants with a needle and thread", "Mending is fixing - Grandma sewing a patch.", False),
   ("A cartoon child carefully putting a bandage on a teddy bear's torn arm", "Mending a teddy bear's arm.", False),
   ("A cartoon child with a focused face taping a broken toy car back together", "Fixing a broken toy.", False)]),
 ("send", "bank:-end", [
   ("A cartoon child dropping a letter into a street mailbox, an arrow showing the letter going in", "Sending a letter.", False),
   ("A cartoon child throwing a paper airplane toward a friend, a dotted line showing its path", "Sending a paper-airplane note to a friend.", False)]),
 ("tend", "bank:-end", [
   ("A cartoon child kneeling in a flower garden, watering plants with a small watering can", "Tending a garden means looking after it.", False),
   ("A shepherd with a crook looking after a few sheep on a hill", "A shepherd tends his sheep.", False),
   ("A cartoon child sprinkling food into a goldfish bowl", "Tending a pet - feeding the goldfish.", False)]),
 ("blend", "bank:-end", [
   ("A kitchen blender full of fruit spinning into a smoothie, swirl lines inside the jar, a banana and strawberries beside it", "A blender blends fruit together.", False),
   ("Two blobs of paint on a palette swirling together where they meet, a paintbrush mixing them", "Blending two paints together.", False)]),
 ("spend", "bank:-end", [
   ("A cartoon child handing a few coins across a counter to a smiling shopkeeper in a candy shop", "Spending money at the candy store.", False),
   ("A cartoon child shaking an empty piggy bank upside down beside a new toy", "Spent all the money on a toy.", False)]),
 ("trend", "bank:-end", [
   ("A group of four cartoon children all wearing the same big star-shaped sunglasses, posing", "A trend is when everyone does the same thing - matching sunglasses.", False),
   ("A simple line graph on paper with a line going up and up, a bold arrow on the end pointing up", "A trend line going up - if you ever teach graphs.", False),
   ("Several cartoon children all doing the same dance move together, motion lines", "Everyone doing the same dance is a trend.", False)]),
 # ------------- short e in other lists -------------
 ("end", "bank:-nd", [
   ("A cartoon child bursting through a finish line ribbon at the end of a race, arms up", "The end of the race - the finish line.", False),
   ("The last car at the end of a toy train, a bold arrow pointing at it", "The end of the train - the caboose.", False),
   ("A closed storybook with a cartoon child hugging it and a satisfied smile", "Finishing a book - the end of the story.", False)]),
 ("dress", "bank:dr-", [
   ("A girl's party dress on a hanger", "A dress, plain and simple.", False),
   ("A cartoon girl twirling in a dress, the skirt flaring out, motion lines", "Twirling in a dress.", False)]),
 ("fresh", "bank:fr-", [
   ("A loaf of fresh bread straight from the oven with wavy steam lines rising", "Fresh bread, still warm.", False),
   ("A basket of fresh fruit and vegetables with water droplets on them", "Fresh food from the farmers' market.", False),
   ("A cartoon child taking a deep happy breath of fresh air in a meadow, eyes closed, arms out", "Fresh air - a deep happy breath outside.", False)]),
 ("press", "bank:pr-", [
   ("A finger pressing a big round button, small press lines around it", "Pressing a button.", False),
   ("Two cartoon hands pressing a ball of play-dough flat on a table", "Pressing play-dough flat.", False)]),
 ("sketch", "bank:sk-", [
   ("A cartoon child with a focused face sketching a cat on a sketch pad with a pencil", "Sketching is quick drawing.", False),
   ("A sketch pad with a quick pencil sketch of a tree, a pencil resting on it", "A sketch on a sketch pad.", False)]),
 ("smell", "bank:sm-", [
   ("A cartoon child with eyes closed and a happy face sniffing a flower, wavy smell lines rising from it", "Smelling a flower.", False),
   ("A cartoon child with a disgusted scrunched-up face pinching their nose with one hand while holding a smelly sock out at arm's length with the other, wavy stink lines rising from the sock", "A bad smell - holding your nose.", False)]),
 ("step", "bank:st-", [
   ("A cartoon child stepping up onto the first step of a staircase, one foot raised, a small arrow up", "Taking a step up the stairs.", False),
   ("A small wooden step stool with a cartoon child standing on it to reach a sink", "A step stool, like at the classroom sink.", False)]),
 ("stretch", "bank:str-", [
   ("A cartoon child standing on tiptoes stretching both arms high over the head, a big yawn", "A morning stretch.", False),
   ("A cat stretching with its front legs out and its back arched", "Cats stretch the most.", False)]),
 ("elk", "bank:-lk", [
   ("A big elk with huge branching antlers standing in a forest", "An elk - huge antlers tell it from a deer.", True),
   ("A big elk with huge branching antlers, side view", "Just the elk, no background.", False)]),
 ("bent", "bank:-nt", [
   ("A bent nail next to a straight nail and a hammer", "A bent nail next to a straight one.", False),
   ("A metal spoon with its handle bent sharply into a V shape in the middle", "A bent spoon - silly and clear.", False),
   ("A cartoon child bent over touching their toes", "Bending over to touch your toes.", False)]),
 ("cent", "bank:-nt", [
   ("One single round penny coin, close up, with a simple profile face on it and no lettering", "A cent is one penny.", False),
   ("A cartoon child holding up one shiny penny between finger and thumb with a proud smile", "'I have one cent!'", False)]),
 ("dent", "bank:-nt", [
   ("A cartoon car with its side door badly caved in by a deep round dent, crumpled lines curving into the dent, a small impact star beside it", "A dent in a toy car.", False),
   ("A soda can crushed with a deep V-shaped dent squeezed into its middle, the can bent inward", "A dented can.", False)]),
 ("rent", "bank:-nt", [
   ("A cartoon child handing coins over a counter to get a pair of roller skates at a skate rental desk", "Renting skates - you pay to use them for a while.", False),
   ("A row of bicycles at a bike rental stand, a cartoon child taking one with a smile", "Renting a bike for the day.", False),
   ("An apartment building with a big key floating in front of it", "You pay rent to live in an apartment.", False)]),
 ("sent", "bank:-nt", [
   ("A mail truck driving away with a letter sticking out of its back, motion lines, a cartoon child waving goodbye", "The letter has been sent - off goes the mail truck.", False),
   ("An envelope with little wings flying away from a cartoon child's hand toward a faraway house", "A letter sent flying to Grandma's house.", False)]),
 ("spent", "bank:-nt", [
   ("An exhausted cartoon child flopped sideways across a couch, eyes half closed with droopy eyelids, mouth hanging open in a tired sigh, one arm dangling to the floor", "Spent means all tired out.", False),
   ("An empty coin purse turned upside down with nothing falling out, beside a shopping bag of toys", "All the money spent.", False)]),
 ("vent", "bank:-nt", [
   ("A floor heating vent grate with wavy warm air lines rising from it", "A vent where warm air comes out.", False),
   ("A wall air vent with a ribbon tied to it blowing in the breeze", "Air blowing from a vent, shown with a ribbon.", False)]),
 ("went", "bank:-nt", [
   ("A family car driving away from a house down a winding road, motion lines, a bold arrow pointing away", "Went is the past of 'go' - they went away.", False),
   ("A cartoon child waving goodbye while walking out of a front door, a bold arrow pointing out the door", "'She went outside.'", False),
   ("A cartoon child going down a playground slide, a bold curved arrow following the slide", "'He went down the slide.'", False)]),
 ("quest", "bank:-st", [
   ("A cartoon child dressed as a knight with a cardboard sword setting off down a path toward a faraway castle", "A quest is a big adventure - a knight off to the castle.", True),
   ("A cartoon child explorer holding a treasure map and a magnifying glass, following a dotted path", "A treasure-hunt quest.", False)]),
 # ---------------- proposed NEW words ----------------
 ("bell", "new:-ell", [
   ("A classic brass handbell ringing, sound lines around it", "A bell, like the teacher's handbell.", False),
   ("A cartoon child shaking a handbell, sound lines, happy face", "Ringing a bell.", False)]),
 ("fell", "new:-ell", [
   ("Humpty Dumpty falling off a brick wall, a bold arrow pointing down", "Humpty Dumpty had a great fall - the nursery rhyme.", False),
   ("A red apple falling from a tree branch, a dotted line and arrow showing it dropping down", "An apple fell from the tree.", False),
   ("A cartoon child sitting on the ground with a surprised face next to a tipped-over bike", "'I fell off my bike.'", False)]),
 ("sell", "new:-ell", [
   ("A cartoon child behind a lemonade stand handing a cup of lemonade to a customer, a pitcher on the table", "Selling lemonade at a lemonade stand.", False),
   ("A farmer behind a market stall of vegetables handing a bag to a customer", "Selling vegetables at the market.", False)]),
 ("tell", "new:-ell", [
   ("A cartoon child with a cupped hand whispering into a friend's ear, the friend's eyes wide", "Telling a secret.", False),
   ("A grandfather in an armchair telling a story to two children sitting at his feet, looking up", "Telling a story.", False)]),
 ("well", "new:-ell", [
   ("A round stone wishing well with a little roof and a bucket on a rope", "A wishing well.", False),
   ("A cartoon child tossing a coin into a stone wishing well, eyes closed making a wish", "Making a wish at the well.", False)]),
 ("yell", "new:-ell", [
   ("A cartoon child yelling with mouth wide open and both hands cupped around the mouth, bold sound lines", "Yelling, with hands cupped.", False),
   ("A cartoon coach yelling through a megaphone, sound lines", "A coach yelling through a megaphone.", False)]),
 ("shell", "new:-ell", [
   ("A classic beach seashell: a cone-shaped spiral conch shell with ridges, lying on its side", "A seashell from the beach.", False),
   ("A cartoon child holding a big spiral conch seashell pressed against one ear, eyes looking up, listening with a curious smile", "Listening to the ocean in a shell.", False),
   ("A turtle with a big patterned shell", "A turtle carries its shell.", False)]),
 ("spell", "new:-ell", [
   ("A friendly cartoon wizard in a starry hat waving a magic wand, sparkles and stars swirling out", "A wizard casting a spell.", False),
   ("A friendly cartoon witch stirring a bubbling cauldron, sparkles rising", "Making a magic spell in a cauldron.", False)]),
 ("mess", "new:-ess", [
   ("A laughing toddler in a high chair covered in food: spaghetti on the head, sauce smeared on the face, a bowl tipped over on the tray and food splats dripping to the floor", "A big messy toddler mess.", False),
   ("A tipped-over paint pot with paint splashed across the floor and a guilty puppy with paint on its paws", "A paint mess and the puppy who made it.", False)]),
 ("less", "new:-ess", [
   ("Two plates side by side: the left plate piled with many cookies, the right plate with just one cookie, a bold arrow pointing at the plate with one cookie", "Less: the plate with fewer cookies.", False),
   ("Two glasses of milk side by side: the left glass filled to the top with milk drawn as a solid black liquid, the right glass with only a thin solid black layer at the bottom, a bold arrow pointing at the right glass", "Less milk in one glass.", False),
   ("Two towers of blocks side by side: a tall tower and a short tower of only two blocks, a bold arrow pointing at the short tower", "Less blocks - math-centre language.", False)]),
 ("chess", "new:-ess", [
   ("A chess knight piece and a chess king piece standing on a checkered chessboard", "Chess pieces on a chessboard.", False),
   ("Two cartoon children playing chess at a table, one thinking hard with a hand on the chin", "Kids playing chess.", False)]),
 ("deck", "new:-eck", [
   ("A small stack of playing cards fanned out, each card showing a simple heart or spade symbol and no numbers or letters", "A deck of cards.", False),
   ("A cartoon pirate standing on the wooden deck of a pirate ship", "The deck of a ship.", False)]),
 ("peck", "new:-eck", [
   ("A hen pecking at seeds on the ground, little motion lines by its beak", "A chicken pecks at food.", False),
   ("A woodpecker pecking a hole in a tree trunk, small wood chips flying", "A woodpecker pecking.", False),
   ("A grandmother giving a cartoon child a little peck of a kiss on the cheek, a small heart", "A peck on the cheek is a tiny kiss.", False)]),
 ("check", "new:-eck", [
   ("A clipboard with a checklist of empty boxes, three of them ticked with bold check marks, no words", "Checking things off a list.", False),
   ("A friendly doctor checking a cartoon child's heartbeat with a stethoscope", "The doctor checks your heart.", False),
   ("A cartoon child with a curious face shining a flashlight under a bed to check for monsters", "Checking under the bed.", False)]),
 ("speck", "new:-eck", [
   ("A cartoon child holding one finger up in front of a big magnifying glass, the lens showing a single tiny solid black speck on the fingertip, curious face", "A speck is so small you need a magnifying glass.", False),
   ("A big blank sheet of paper with one tiny solid black speck near the middle and a finger pointing at it", "One tiny speck on a big page.", False)]),
 ("belt", "new:-elt", [
   ("A leather belt with a buckle, curled", "A belt.", False),
   ("A cartoon child in a karate uniform tying a belt, proud face", "A karate belt.", False)]),
 ("melt", "new:-elt", [
   ("A snowman melting into a puddle under a hot sun, droopy carrot nose", "A snowman melting in the sun.", False),
   ("An ice cream cone melting under a hot sun: the scoop sagging and drooping over the edge, long drips running down the cone and a puddle below", "Ice cream melting on a hot day.", False)]),
 ("felt", "new:-elt", [
   ("A cartoon child with eyes wide in surprise reaching one hand into a mystery box with a hole in the top", "'What did you feel?' - the mystery box game.", False),
   ("A cartoon child gently stroking a fluffy bunny with a soft happy smile", "'It felt soft.'", False),
   ("A felt board with simple cut-out felt shapes stuck on it: a sun, a tree and a house", "Felt is also the fuzzy cloth on felt boards.", False)]),
 ("help", "new:-elp", [
   ("A kind cartoon child reaching down to help another child up off the ground", "Helping a friend up.", False),
   ("A cartoon child helping a grandmother carry a bag of groceries", "Helping Grandma with the groceries.", False)]),
 ("yelp", "new:-elp", [
   ("A startled puppy jumping up with a yelp after stepping on a pinecone, sound lines, ears up", "A yelp is a sudden little cry.", False),
   ("A dog yelping as a small crab pinches its tail on the beach, sound lines", "A crab pinch makes the dog yelp.", False)]),
 ("hem", "new:-em", [
   ("A tailor kneeling and pinning up the hem of a long pair of trousers", "The hem is the folded bottom edge of clothes.", False),
   ("A skirt with a needle and thread sewing along its bottom edge, a bold arrow pointing at the hem", "The arrow points at the hem.", False)]),
 ("stem", "new:-em", [
   ("A single flower with a long stem and two leaves", "The stem holds up the flower.", False),
   ("Two cherries hanging from their joined stems", "Cherry stems.", False)]),
 ("slept", "new:-ept", [
   ("A cartoon child sound asleep in bed under a blanket hugging a teddy bear, a crescent moon and stars in the window", "Slept - a child asleep, moon in the window.", False),
   ("A cat curled up asleep in a basket", "A curled-up sleeping cat.", False)]),
 ("wept", "new:-ept", [
   ("A crying cartoon child with eyebrows tilted up in sadness and big tear drops on both cheeks", "Wept means cried.", False),
   ("A very sad cartoon puppy crying: eyebrows tilted up, eyes squeezed, two streams of big tear drops running down its face, frowning mouth", "A crying puppy for a gentler version.", False)]),
 ("kept", "new:-ept", [
   ("A cartoon child happily holding up a glass jar with a ladybug inside", "'She kept the ladybug' (for a little while!).", False),
   ("A cartoon child hugging a small treasure box full of shells and rocks", "Keeping your treasures in a box.", False)]),
 ("bench", "new:-ench", [
   ("A wooden park bench", "A bench.", False),
   ("Two cartoon children sitting on a park bench eating ice cream", "Sitting on a bench.", False)]),
 ("elf", "new:-elf", [
   ("A cheerful Christmas elf in a pointy hat with pointy ears wrapping a present", "One of Santa's elves.", False),
   ("A cheerful Christmas elf sitting on a shelf with legs dangling", "An elf on a shelf.", False)]),
 ("shelf", "new:-elf", [
   ("A wall bookshelf filled with books standing upright", "A shelf of books.", False),
   ("A cartoon child putting a toy onto a low wall shelf with other toys", "Putting toys back on the shelf.", False)]),
 ("left", "new:-eft", [
   ("A cartoon child pointing to the side with one arm, a big bold arrow pointing the same way to the left", "Left as a direction - pointing and an arrow.", False),
   ("A plate with crumbs and just one cookie left on it", "'One cookie left' - left as in what remains.", False),
   ("A road sign with a bold arrow curving to the left and a small car turning that way", "A left-turn sign.", False)]),
 ("next", "new:-ext", [
   ("A line of children waiting at a slide, the child at the top sliding down while the next child steps up, a bold arrow pointing at the next child", "'You're next!' - waiting for your turn.", False),
   ("A cat sitting right next to a dog, both smiling", "'The cat is next to the dog.'", False)]),
 ("egg", "new:-eg", [
   ("A single chicken egg", "An egg.", False),
   ("A cracked egg with a fluffy baby chick hatching out", "A chick hatching from an egg.", False),
   ("A fried egg sunny side up in a frying pan", "A fried egg for breakfast.", False)]),
 ("yes", "new:-es", [
   ("A cartoon child with a huge excited smile giving two big thumbs up", "Two thumbs up means yes!", False),
   ("A cartoon child eagerly raising one hand high in class, bouncing in the seat", "'Yes! Pick me!' - hand up in class.", False)]),
 ("yet", "new:-et", [
   ("A cartoon child in a car seat looking out the window with an impatient face and a question mark above the head", "'Are we there yet?' - every car trip.", False),
   ("An egg with a jagged crack across it and a baby chick's little beak and one eye peeking out through the crack", "'Not hatched yet' - almost, but not yet.", False),
   ("A cartoon child staring through an oven window at a cake rising, a kitchen timer ticking", "'Is it ready yet?'", False)]),
]

SKIPPED = {
  "fend": "too obscure for K-1; recommend removing from -end",
  "rend": "too obscure for K-1; recommend removing from -end",
  "lent": "religious / obscure; recommend removing from -nt",
}
DROP = {"bled_2"}   # could read as a rude gesture at worksheet size

# Krea2 will not draw a dent in a smooth object; try a crash and a squashed hat instead.
DROP |= {"dent_1", "dent_2", "speck_1", "melt_2", "wept_2"}
PLAN = [(w, src, opts + ([
   ("Two cartoon toy cars that just bumped into each other, the front bumper of one car crumpled and crinkled, small crash stars around the bump", "A little fender-bender: the crumpled bumper is the dent.", False),
   ("A metal bucket with one side badly smashed in, crinkled zigzag fold lines across the smashed side, a baseball lying next to it", "A ball hit the bucket and left a dent.", False),
 ] if w == "dent" else [])) for w, src, opts in PLAN]

# ---- round 2 (after the user's round-1 picks, choices-round1.txt) ----
# Decided without new art: shown in the "not drawn" box, removed from the page.
SKIPPED.update({
  "trend": "dropped from the word list (user's call)",
  "sent": "will use the same picture as send",
  "spent": "kept as a word, no picture",
  "went": "kept as a word, no picture",
  "yelp": "no picture",
  "kept": "no picture",
})
ROUND2 = {
 "met": [
   ("Two cartoon children facing each other reaching out and shaking hands, meeting for the first time, shy friendly smiles, side view, their clasped hands in the middle of the picture", "'Nice to meet you!' - a handshake when you first meet.", False),
   ("Two cartoon children standing face to face, each stretching one hand out toward the other for a handshake, the two hands about to touch in the middle, curious friendly faces", "The moment two kids meet and reach out to shake hands.", False)],
 "end": [
   ("An open storybook lying flat, showing its last page; on the right-hand page the big bold printed letters \"THE E\" are visible and a child's thumb covers the rest of the word", "The last page of a story says THE END - the thumb hides the ND so kids sound it out.", False),
   ("An open storybook lying flat on its last page; the right-hand page shows the big bold printed letters \"THE E\" followed by a solid black ink blot hiding the rest of the word", "THE END with the ND blotted out - kids finish the word.", False),
   ("An open storybook lying flat on its last page; the right-hand page shows two printed words, \"THE\" and then a capital \"E\" with a space between them, and just to the right of that second E a cartoon hand rests flat on the page hiding the rest of the word", "A hand covers the ND of THE END - kids guess the hidden letters.", False)],
 "stem": [
   ("A single tall daisy flower with a long stem and two leaves, and a big bold arrow beside it pointing straight at the middle of the stem", "The arrow points at the stem.", False),
   ("A single tulip with a long thick stem and one leaf, a bold curved arrow coming from the side pointing at the stem", "Flower with an arrow showing which part is the stem.", False)],
}
PLAN = [(w, src, opts + ROUND2.get(w, [])) for w, src, opts in PLAN if w not in SKIPPED]
DROP |= {f"{w}_{n}" for w, n in [("met", 1), ("met", 2), ("end", 1), ("end", 2), ("end", 3), ("stem", 1), ("stem", 2)]}
DROP |= {"end_6"}   # Krea2 will not draw the E next to a covering hand
