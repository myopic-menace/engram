"""Answer wordings for Home repair.

The right answer tends to come out longest, which gives it away. This table swaps in
wrong answers of about the same length (same order, same meaning, so the feedback still fits).
Two entries replace the wrong answers, three replace all of them.
"""
W = {
"nail-holes": {
 "answer": ["Add more filler, then paint again", "Buy a slightly darker paint"],
 "roller": ["Brushes hold much less color", "The wall was still a little wet"],
 "toothpaste": ["It makes the paint over it look shiny", "It slowly dissolves the drywall"]},
"find-stud": {
 "drill-where": ["Making the outlet run too hot", "Weakening the outlet's plastic box"],
 "pops": ["The soft middle of a stud", "A steel plate over a pipe"]},
"doorknob-hole": {
 "strips": ["Keep sound from passing through the wall", "Stop damp from getting behind the patch"],
 "answer": ["Spackle, packed in deep and smoothed", "A whole new sheet of drywall"],
 "trailer": ["It has to reach down to the floor", "It keeps the hole square while you work"]},
"mudding": {
 "why-crack": ["It's too heavy to hang on the wall", "It soaks up water from the air"],
 "why-wider": ["To make the wall stronger than before", "To use up the mud before it dries"],
 "old-house": ["Open all the windows and start", "Sand fast to get it over with"],
 "answer": ["Yes, if you dry it with a strong fan", "Yes, on small seams like this"],
 "lake": ["The sun burned the surface", "Rain washed some parts away"],
 "deep": ["Bucket mud, all in one go", "Several thick coats of wall paint"]},
"hold-tv": {
 "toggle": ["It's made of a much harder material", "It reaches through into the stud"],
 "tipping": ["It keeps the wall behind it straight", "It stops the drawers from sticking shut"],
 "loose": ["Pack toothpicks into the hole and hope", "Keep turning it until it bites again"]},
"stain": {
 "shower": ["A supply pipe in the wall", "The roof or a gutter"],
 "why-back": ["The paint was too thin to cover it", "White paint always turns yellow"],
 "answer": ["Which white paint was used", "How many coats went on"],
 "knot": ["No, wood just needs more coats of paint", "No, sand the knot out of the board"],
 "soft": ["Prime it twice, then paint it white", "Leave it alone, it's dry now"],
 "rain": ["The pipes in the bathroom above it", "The water heater in the basement"],
 "circle": ["To mark where to cut later", "To help the primer stick to it"]},
"walls-mix": {
 "sixties": ["Use thicker mud and wider tape", "Skip the primer, old walls don't need it"],
 "shelf": ["The anchors rusted through inside", "The wall had too much paint on it"]},
"shutoff": {
 "which-valve": ["Close the main valve in the basement", "Flush to empty the tank"],
 "answer": ["How good your mop and bucket are", "How soon a plumber can come over"],
 "vacation": ["Leave one tap open a little", "Unplug the washing machine"]},
"toilet": {
 "answer": ["The tank has to drop before the float reacts", "The valve needs a few minutes to warm up again", "The bowl keeps filling and emptying by itself"],
 "jiggle": ["The house's water pressure is too low", "The bowl is slightly clogged"],
 "floor-water": ["Yes, replace it with a new one", "No, the float is set too low"]},
"clog": {
 "why-water": ["Water softens the rubber of the cup", "Water slowly dissolves the clog"],
 "overflow": ["Push much harder on the plunger", "Let more water run into the tub"],
 "no-plunge": ["Plunge right away, before it dries", "Add some bleach to help it along"],
 "grease": ["It makes the water in the pipe boil", "It ruins the rubber of the plunger"]},
"trap": {
 "floor-drain": ["Tape it shut with plastic wrap", "Pour in a bottle of drain cleaner"],
 "answer": ["The pipes were clogged with hair", "Mold grew in the dry sink"],
 "oil": ["Leave the lights off and the door closed", "Stuff a wet towel down into the drain"],
 "no-sink": ["The water runs off too slowly", "The tap loses its pressure"],
 "flush-smell": ["Replace the old shower head", "Seal the window and the door"]},
"drip": {
 "forgot": ["To check the color of the water", "To rinse the drain before you start"],
 "answer": ["Yes, until the drip stops", "Yes, but only for the night"],
 "weak": ["The drain below it", "The seal in the handle"],
 "photo": ["To show the store how old it is", "To prove it was already broken"]},
"frozen": {
 "where": ["Right in the middle of the ice", "Close to the water meter in the basement"],
 "answer": ["Pipes only break in daylight", "The water pressure was lower at night"],
 "split-found": ["Warm it with a hair dryer", "Wrap it tightly in tape"]},
"hot-water": {
 "plug": ["Screw a cap on it so that it stays dry", "Turn the heat up to dry it out"],
 "rumble": ["Air that came in through the taps", "Screws that have worked loose"],
 "coffee": ["It's cool enough to be safe", "Only boiling water burns skin"],
 "wet-floor": ["The dial is set far too low", "The trap under it has dried out"]},
"water-mix": {
 "where-valve": ["To the drain under the kitchen sink", "To the electrical panel in the hall"],
 "cause": ["The drain clogged and backed up", "The washer in the faucet wore out"],
 "slow": ["Bleach and hot water", "A wrench for the trap"]},
"breaker": {
 "again": ["Hold it in the ON position for a minute", "Swap in a 30-amp breaker"],
 "strip": ["A heater needs the strip's third wire", "Long cords make a heater run slower"],
 "kitchen": ["Turn both of them to low", "Unplug the refrigerator first"]},
"gfci": {
 "garage": ["The light bulbs in the garage", "The dial on the water heater"],
 "answer": ["To save power when it's not in use", "To dry the outlet after a shower"],
 "both": ["When you're standing barefoot", "When it's raining outside"],
 "water-first": ["Grab it quickly with a dry towel", "Pull the plug of the bath to drain it"]},
"dead-wire": {
 "why-third": ["The outlet may have changed by now", "It charges the tester's battery"],
 "alu": ["Clean the ends and carry on", "Wrap each of them in black tape"],
 "two-circuits": ["The tester has stopped working", "The third wire is a bit thicker"],
 "wet": ["Stand on a dry towel and work fast", "Keep one hand in your pocket and flip the breaker"]},
"three-wires": {
 "round-pin": ["A third of the power to the appliance", "Nothing important, the pin is a spare"],
 "adapter": ["Break off the round pin", "Use a thinner cord"]},
"dead-outlet": {
 "half": ["A new breaker", "A much brighter lamp"],
 "warm": ["Plug the phone charger in somewhere else", "Leave the cover off so that it can cool"],
 "answer": ["All four wore out that day", "The lamp you tried is broken"],
 "neighbors": ["Every outlet, one after another", "The light bulbs in the hall"],
 "tingle": ["Normal static from the clothes", "Metal that feels cold"],
 "reset-again": ["You need to press the button much harder", "It's too cold in the room for it"]},
"power-mix": {
 "why": ["The GFCI found current leaking", "A fuse blew inside the toaster"]},
"gas-smell": {
 "search": ["Yes, start by looking behind the stove", "Yes, but take a flashlight with you"],
 "propane": ["Up under the ceiling", "Evenly through the whole house"]},
"co": {
 "why-tired": ["It burns the inside of your lungs", "It cools your body from the inside out"],
 "clue": ["One person in the house has a fever", "The cough lasts for more than a week"],
 "answer": ["Take a painkiller and see how it is tomorrow", "Open a window in the bedroom and sleep"],
 "smoke-same": ["No, smoke alarms catch that as well", "No, CO is just very thin smoke"],
 "charcoal": ["Yes, no flame means no dangerous gas", "Yes, as long as the lights are off"]},
"pan-fire": {
 "carry": ["The burning oil would ruin the grass", "The pan would cool down much too fast"],
 "oven": ["Open it and quickly pull out the food", "Spray in water from the side"],
 "micro": ["Open the door and blow it out", "Carry it over to the sink"],
 "exit": ["So the smoke has somewhere to go", "So you can see the fire better"]},
"smoke-alarm": {
 "low": ["Fast and standing upright", "Backward, along the wall"],
 "closed-door": ["It keeps the room much warmer", "It keeps the alarm from ringing"],
 "hot-door": ["Open it quickly and run for the stairs", "Open it a little to take a look"],
 "plan": ["The garage by the kitchen", "The hall at the back door"],
 "yellow": ["It has detected a lot of smoke", "It needs a new coat of paint"],
 "all-ring": ["It saves the batteries of all the others", "It scares burglars away from the house"]},
"furnace": {
 "why-cold": ["Dust cools down the passing air", "The thermostat gets dirty too"],
 "cycle": ["The house is already warm enough", "The gas in the street has run out"],
 "blocked": ["A gas leak behind the wall", "A broken lock on the window"],
 "closing": ["Yes, all of them, every winter", "Yes, and tape them tightly shut"],
 "vacuum": ["Its cord is much too long", "The carpet is too thin"]},
"mold": {
 "fan-time": ["As soon as you've dried off", "Right before you start the water"],
 "wardrobe": ["Push it closer so no air gets in", "Put a thick rug in front of it"],
 "laundry": ["Down through the drain in the floor", "Nowhere, it simply disappears"],
 "flooded": ["About a week", "About a month"],
 "window": ["The glass has a small leak", "Rain got in through the frame"]},
"draft": {
 "hotter": ["The furnace blows out more cold air", "Heat makes the window frames open up"],
 "insulation": ["Sealing is cheaper by the pound", "The attic looks tidier that way"]},
"air-mix": {
 "ten": ["Open a window and wait an hour", "Take out the battery"],
 "cause": ["The snow cooled the furnace down", "The filter got wet from the snow"],
 "two": ["A gas leak in the kitchen", "The thermostat in the hall"],
 "spots": ["Two more coats of paint", "A colder room at night"],
 "sleeve": ["The fire goes out right away", "The oil sinks under the water"]},
"screws": {
 "why-split": ["The wood is always much drier near the end", "The screw is too short to hold the wood"],
 "size": ["Like the whole screw, with its threads", "About half as thick as the screw's head"],
 "rattle": ["Go faster so that it can't slip", "Push at it from the side"],
 "loose-hole": ["Use a shorter screw in the same hole", "Put a drop of oil on the screw"],
 "soap": ["Make the wood wet first", "Hammer it in the rest of the way"],
 "outside": ["Black drywall screws", "Any kind, if you paint them"]},
"door": {
 "lift": ["Knock on the door next to each hinge", "Close it hard and listen for a rattle"],
 "answer": ["Yes, right away, while it's open", "Yes, a little on both sides"],
 "latch": ["The knob is too big for the door", "The lock has frozen solid"],
 "swing": ["There's a draft coming through the lock", "The door is too light for its frame"],
 "cabinet": ["A new door of the same size", "A plane to trim the edge"]},
"glue": {
 "thick": ["Yes, twice as thick is twice as strong", "Yes, if you let it dry for much longer"],
 "why-fail": ["The glue in the bottle was too fresh", "The chair was too heavy for any glue"],
 "answer": ["Superglue again, but a lot more of it", "Strong tape wrapped around the leg"],
 "noclamp": ["Holding it with your hands for a minute", "Twice as much glue on both sides"],
 "plastic": ["The plastic is much too thin", "It's kept in a cold place"],
 "dishwasher": ["The glue makes the coffee taste sour", "The mug shrinks around the handle"],
 "endgrain": ["The glue came off clean and whole", "It broke without any noise"]},
"caulk": {
 "over": ["The old line is much too thick", "The two colors don't quite match"],
 "alcohol": ["To get rid of the moldy smell", "To soften the tile a little"],
 "which": ["Clear pure silicone caulk", "Waterproof wood glue"],
 "grout": ["Caulk is a lot cheaper than grout", "Grout isn't made in white"],
 "soft-wall": ["Caulk over it before it gets worse", "Paint the wall with two coats"]},
"level": {
 "reference": ["The floor, at both ends", "The ceiling, at both ends"],
 "answer": ["Both ends by their height above the floor", "By eye, from across the room"],
 "fridge": ["Raise the back feet a little", "Leave a level inside the door"]},
"ladder": {
 "top-step": ["Yes, if someone strong holds it", "Yes, but only for a moment"],
 "closed": ["Yes, it's steadier when it's closed", "Yes, as long as it's on carpet"],
 "soft": ["Put a flat brick under that one foot", "Climb quickly before it sinks more"],
 "alone": ["Lie down and take a nap", "Finish the gutter first"]},
"fix-mix": {
 "first": ["The ones up on the wall, like the shelf", "The ones with a screwdriver"],
 "chair": ["A much thicker second coat", "A little water to soften it"]},
"new-house": {
 "valve": ["Force it open with a long pipe", "Forget about it, since it's open"],
 "smell": ["Call a plumber to replace the drain", "Pour bleach into the toilet"],
 "silver": ["You can work faster than planned", "Nothing at all, if the lights work"],
 "stain": ["Tear down that part of the ceiling", "Paint it white today and forget it"],
 "gfci-fail": ["The outlet passed its test", "Its breaker has been switched off"]},
"ceiling-leak": {
 "switch": ["Yes, off means off everywhere", "Yes, if the switch itself is dry"],
 "source": ["A supply pipe in the wall", "The roof above the bathroom"],
 "caulk": ["Run a thick new line right over it", "Cover it with a strip of waterproof tape"],
 "musty": ["The paint you used was too old", "The new lamp gets too hot"],
 "house-1970": ["Whether the new color will match it", "Whether the blade of the saw is new"],
 "dry-fan": ["A big bucket of salt in the room", "Keeping all the windows closed"]},
"winter-outage": {
 "oven": ["Yes, it's just a big heater", "Yes, but for an hour at most"],
 "generator": ["In the garage, with the big door wide open", "In the basement, right next to an open window"],
 "backfeed": ["Yes, that's what generators are made for", "Yes, as long as the breakers are all on"],
 "room": ["Each in their own room, with a blanket", "In the garage, inside the car"],
 "fridge": ["Yes, for about three days if it's closed", "Yes, as long as it still smells good"],
 "frozen-tap": ["Blowtorch, from the middle of the pipe", "Boiling water, poured over the tap"],
 "heater": ["The air in the rooms gets too dry", "Nothing, as long as you're awake"]},
}
