"""Course texts and versions: name -> (folder in course-src, unit file prefix, head of course.json)."""
HEADS = {
    "home": ("home-repair", "home", {
        "format": 1, "id": "ev.home-repair", "version": "1.0.2", "title": "Home repair",
        "subtitle": "Walls, water, power, and what to do when something breaks",
        "description": "Each lesson fixes one real problem with moving pictures, starting with a hole in the wall. No experience needed.\n\n"
                       "**Where it ends up:** something in the house breaks, and you can say what's wrong, make it safe, and either fix it or know exactly who to call.\n\n"
                       "**In six parts:** walls, water and pipes, electricity, gas, air and fire, doors and fasteners, and a last part where you work through whole jobs. "
                       "It's written for homes in the United States. Local rules on electrical, gas and plumbing work differ, so check yours before starting.",
        "author": "Claude", "icon": "🛠️", "accent": "#A8E4F2", "suggestedFolder": "Fundamentals",
        "tags": ["home repair", "skills"], "subject": "Practical skills", "sequential": False}),
    "outdoors": ("outdoors", "out", {
        "format": 1, "id": "ev.outdoors", "version": "1.0.2", "title": "Bushcraft and survival",
        "subtitle": "Warmth, fire, water, finding your way, and first aid",
        "description": "Each lesson works out one real problem outdoors with moving pictures. No experience needed.\n\n"
                       "**Where it ends up:** a day outside goes wrong, and you know what matters first, what can wait, and what to do with what's in your pack.\n\n"
                       "**In seven parts:** the first hour, shelter and knots, fire and knives, water and food, finding your way, first aid, and a last part where you work through whole situations. "
                       "It's a starting point, not a replacement for a hands-on first aid class or for practice close to home.",
        "author": "Claude", "icon": "🏕️", "accent": "#86DCCB", "suggestedFolder": "Interests",
        "tags": ["bushcraft", "survival"], "subject": "Practical skills", "sequential": False}),
}
