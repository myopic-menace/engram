# Engram deck file

One `.zip` is one flashcard deck, pictures included. Engram opens it from Library, the + button, "Import a deck or course file". It needs Engram 2.16 or later; older versions say it has no units.

## What is in the zip

```
course.json
img/trilobite.jpg
img/fault.png
```

`course.json` sits at the top of the zip:

```json
{
  "format": 1,
  "deck": true,
  "id": "deck.earth-and-dinosaurs",
  "title": "Earth and dinosaurs",
  "cards": [
    { "id": "trilobite", "front": "Trilobite", "back": "Extinct sea animal with a hard shell in three parts", "img": "img/trilobite.jpg" },
    { "id": "mantle", "front": "Mantle", "back": "The hot, thick layer of rock under Earth's crust" }
  ]
}
```

## Rules

- `front` is the word to learn. `back` is its description. `img` is optional.
- A card needs at least two of the three. Leave out what it doesn't have.
- Text is plain text. No Markdown, HTML or `$` math. Line breaks (`\n`) are kept.
- `id` of the deck: lowercase letters, digits, dots and dashes, starting `deck.`. Use the same one every time to add to a deck already on the phone.
- `id` of a card: short, unique in the deck, no `|`. Never change it later, because progress is tied to it.
- Pictures: `.webp`, `.png`, `.jpg` or `.gif`, in `img/`, names in plain letters, digits, dots and dashes. About 1200 pixels on the long side is plenty.
- Importing a deck again updates the cards that match by `id`, adds new ones, and keeps the cards that were added on the phone. It never removes a card.

## Good cards

- One idea per card. Keep the description to a sentence or two, so it can be recalled and also fits the quiz and games.
- Don't put the word itself in its description, because the quiz and games show the description and ask for the word.
- Only use what is in the notes. Leave out anything unreadable and say so, rather than guessing.

## Check it

`node assets/web/js/validate.js my-deck.zip`
