"""Answer wordings for Outdoors.

The right answer tends to come out longest, which gives it away. This table swaps in
wrong answers of about the same length (same order, same meaning, so the feedback still fits).
Two entries replace the wrong answers, three replace all of them.
"""
W = {
"priorities": {
 "wet": ["Giving them a snack and letting them rest", "Finding out how deep that creek really is"],
 "water-save": ["Take one small sip an hour and keep walking", "Save all of it until your mouth is really dry"]},
"cold": {
 "sit": ["Nothing, since sitting down is resting", "Your wet jacket, folded nice and flat"],
 "answer": ["Put a thick jacket over the wet shirt", "Walk faster until they feel warm again"],
 "leaves": ["Mud smeared on the outside", "Wet moss around your neck"],
 "sock": ["Yes, two pairs are always warmer", "Yes, as long as they're cotton"],
 "windy": ["The thermometer must be broken", "Wind carries tiny bits of ice"]},
"hypothermia": {
 "whiskey": ["Yes, but only one small glass to warm up", "Yes, as long as it's mixed with hot tea"],
 "answer": ["Yes, they know best how they feel", "Yes, if they can still walk along"],
 "undress": ["Their clothes had become too tight", "They wanted to go for a swim"],
 "dead": ["Assume that it's too late and wait for help", "Put them right next to a big fire at once"]},
"heat": {
 "plan": ["Start at noon, when the light is best", "Start at three, right after the peak"],
 "toomuch": ["No, more water is always better for you", "No, you sweat all of it out again"]},
"lost": {
 "dusk": ["Hurry down the nearest slope", "Climb until you see some lights"],
 "tell": ["Pack an extra knife and a very long rope", "Learn which of the wild plants you can eat"],
 "phone": ["Leave it searching for a signal all night long", "Use it as a flashlight while you're waiting"],
 "clearing": ["Under the thickest trees you can find", "In the cool shade at the foot of a cliff"]},
"first-mix": {
 "ben": ["Trust him and hurry on before the rain comes", "Split up, so that you find the trail faster"],
 "hot-day": ["Wrap him up in a warm blanket", "Give him a salty snack and wait"]},
"small": {
 "snow": ["No, it's only frozen water", "Only once it starts to melt"],
 "bag": ["Tied to a tree as a bright flag", "Spread flat on top of the roof"],
 "fire-in": ["Yes, if you keep it really small", "Yes, but only right near the door"]},
"site": {
 "cold-air": ["The moon doesn't shine down there", "Rivers are mostly made of melted ice"],
 "answer": ["Yes, but on the other bank of the creek", "Yes, but only on a dry summer night"],
 "wash": ["The sand is too soft to hold the tent", "Animals come there at night to drink"],
 "branch": ["Watch the sky for a few shooting stars", "Make sure that there's shade at noon"]},
"tarp": {
 "height": ["High, so that you can stand up in it", "At eye level, so you keep the view"],
 "run": ["A second rope tied right next to the first one", "Wiping the rope dry with a cloth every hour"],
 "condense": ["Rain creeping along the rope", "A tiny hole in the tarp"]},
"bowline": {
 "why-bow": ["It takes much longer to tie and to check", "It only works with a much thicker rope"],
 "jam": ["Cut the rope close beside the knot", "Pull even harder on the long end"],
 "climb": ["Yes, a bowline never slips under any load", "Yes, as long as the rope is thick enough"]},
"tautline": {
 "tighten": ["Down the line, against the stake", "Around the stake once more"]},
"lightning": {
 "water": ["Lie down flat inside the boat", "Paddle out to the middle"],
 "car-safe": ["Its rubber tires stop the current underneath you", "It's lower than the trees that stand around it"]},
"shelter-mix": {
 "size": ["Yes, warm air needs plenty of room", "Yes, a big one dries much faster"],
 "bed": ["As thick as one of your fingers", "One single layer of dry leaves"]},
"triangle": {
 "dirt": ["To let more air in from every side", "To make the camp look tidy and nice"],
 "tinder": ["A thick green branch with all its leaves", "A large flat piece of wet cardboard"]},
"wet-wood": {
 "split": ["Yes, it's soaked right to the core", "No, burn it whole, right on top"],
 "answer": ["Deep down under the wet leaves", "Nowhere, you wait for the sun"],
 "rotten": ["Yes, soft wood is the quickest to light", "Yes, it's already in nice small pieces"]},
"one-match": {
 "three": ["Three of them make a hotter flame", "Rangers require three of them by law"],
 "gas": ["Yes, with just a capful", "Yes, before you light it"]},
"put-out": {
 "answer": ["Yes, the fire was already out", "Yes, on any day without wind"],
 "wind-fire": ["Build it low, behind a thick bush", "Keep a cup of water right next to it"],
 "rocks": ["They're much too smooth to stack", "They make the firewood damp"]},
"safe-cuts": {
 "thigh": ["The stick could stain your best pants", "The knife goes dull on the cloth"],
 "pass": ["Blade first, while you hold the handle", "Toss it so that it lands near their feet"],
 "stuck": ["Hit the end of the handle with your hand", "Twist it sideways until something gives"]},
"sharpen": {
 "steep": ["A razor edge that lasts for years", "Exactly the same edge as before"],
 "mug": ["A piece of soft packing foam", "The flat glass of a window pane"]},
"fire-mix": {
 "shave": ["In front of it, to hold the tip of the stick", "On your knee, right under the stick"],
 "gas": ["Yes, but only one quick squirt", "Yes, if you do it from the side"]},
"stream": {
 "high": ["There are more germs in the thin air up there", "The flame up there has less air to burn with"],
 "answer": ["Yes, as long as it's ice cold", "Yes, if it's from near the middle"],
 "snow": ["Yes, always, since fresh snow is perfectly pure", "No, never, not even after you've boiled it"],
 "source": ["Right below the cow pasture", "From a still, green pool"]},
"treat": {
 "answer": ["Only a small bottle of household bleach", "Nothing at all, since it's fresh snowmelt"],
 "freeze": ["Leave it filled outside, next to the tent", "Hang it up high in the nearest tree"],
 "slow": ["Squeezing the water through harder", "A drop of dish soap in the pouch"]},
"ration": {
 "plan": ["One small bottle, which lasts for the whole day", "None at all, if there's a creek on the map"],
 "shirt": ["It hides you from the biting insects", "It makes you sweat a good deal more"]},
"wild-food": {
 "why-not": ["Plants never have any energy in them for a person", "Rangers might fine you for picking plants there"],
 "app": ["Yes, over 90% is about as good as it gets", "Yes, if a second app says the same"],
 "answer": ["Yes, since hemlock has no smell at all", "Yes, as long as the root is orange"]},
"bears": {
 "cub": ["It's lost, so stay with it until help comes", "It's safe to watch, since cubs are so small"],
 "park": ["Which bears there are friendly", "Whether bears sleep at night"],
 "dishes": ["Right behind the tent, where the ground is soft", "Straight into the creek, so it's carried away"]},
"water-mix": {
 "scum": ["Yes, if you boil it for ten minutes", "Yes, after straining it through a cloth"],
 "bear": ["Run for the tent and zip it up behind all of you", "Throw it some bread to calm it down a little"]},
"north": {
 "answer": ["Follow the mossy side of the trees", "Walk toward the sun"]},
"contours": {
 "answer": ["Yes, the shorter way is always faster", "Yes, as long as you walk quickly"],
 "camp-map": ["Where the lines touch, near the top", "In the middle of a narrow V"]},
"bearing": {
 "aim": ["Aim exactly at the car, so that you save some steps", "Walk in a wide zigzag until you can see the car"],
 "why": ["Compasses don't work well in fog", "The lake was drawn in the wrong place"]},
"timing": {
 "down": ["Yes, because gravity does all of the work", "Yes, it always takes half as long as going up"],
 "slowest": ["The group leader's", "The average of everyone"]},
"way-mix": {
 "cliff": ["A wide, flat meadow", "A large, shallow lake"],
 "phone": ["To charge it up fully", "To switch on the sound"]},
"bleeding": {
 "loosen": ["Yes, for a minute each time", "Yes, if the foot feels cold"],
 "object": ["Yes, pull it, then press on the hole", "Yes, as long as it comes out easily"],
 "small": ["A tourniquet, just to be safe", "Some mud, so that it seals"]},
"ankle": {
 "bent": ["Pull it straight first, then splint it well", "Let them try to stand on it for a moment"],
 "answer": ["Boot off, and barefoot over the grass", "Quickly, before the ankle swells up"],
 "what-splint": ["Two thin green twigs that bend easily", "A wet T-shirt wrapped around it twice"],
 "arm": ["Letting the arm hang straight down", "Holding it up over the head"]},
"burns": {
 "stuck": ["Yes, in one quick pull", "Yes, but wet it first"],
 "no-tap": ["A handful of snow, pressed onto it", "Cool mud from the edge of the creek"]},
"bites": {
 "snake-id": ["Yes, alive and in a closed bag", "Yes, but make sure to kill it first"],
 "tick-check": ["Only on the legs, where the grass touched you", "Only on the arms, since the skin is thin there"],
 "sting": ["Ice on the lips, and wait an hour", "An antihistamine and a long nap"]},
"cpr": {
 "aed-harm": ["Yes, so only doctors may use it", "Yes, if you press the wrong button"],
 "alone": ["Push for ten full minutes, and then call", "Run for help first, then come back to him"],
 "breathing": ["Start pushing on the chest right away", "Sit them up and give them some water"],
 "drown": ["Press the water out of the belly first", "Hang them head down for a minute first"],
 "choke": ["Give them a glass of water to wash it down", "Wait and see whether they can cough it out"]},
"aid-mix": {
 "kit": ["Butter, a razor blade and a bottle of whiskey", "Only a pack of small bandages"],
 "tick": ["A drop of cooking oil", "The tip of a hot needle"]},
"lost-dusk": {
 "fire": ["First of all, before you do anything else", "At once, and inside the pile of dry leaves"],
 "dawn": ["Yes, as far as you possibly can", "Yes, downhill along the water"],
 "answer-w": ["Run as fast as you can toward the sound", "Stay quiet so as not to confuse them"],
 "prevent": ["A bigger knife and a hatchet", "A heavier pack with a real tent"],
 "found": ["A good shot of whiskey, then bed", "A long run until they're warm again"]},
"blizzard": {
 "pipe": ["Turn the heater up as far as it goes", "Close all of the windows tightly"],
 "insulate": ["The metal of the car jack, warmed up in your hands", "Snow packed against the inside of all the doors"],
 "kit": ["A spare bumper and a can of good wax", "A folding table with four chairs"],
 "signal": ["Headlights and hazard lights on all night long", "Honking the horn without ever taking a break"],
 "umbles": ["They've warmed up nicely, so let them sleep", "They're only hungry"]},
"crossing": {
 "buckle": ["So that it floats and carries you across", "So that it feels lighter on your hips"],
 "night-camp": ["On the sandbar, because it's flat", "Right at the edge, to watch the water"],
 "tell": ["Nothing, since nobody would notice", "They wait for a week to be quite sure"],
 "group": ["One after the other, as quickly as possible", "All at once, side by side, and running"]},
}
