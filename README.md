# Cole & Clementina

A one-page wedding site based on our save-the-date. It's plain HTML and CSS with no build step.

```bash
python3 -m http.server -d site
```

Then open http://localhost:8000.

- `site/`: everything that gets deployed (`vercel.json` points Vercel here). Text lives in `index.html`.
- `source/`: the original save-the-date, and the script that cuts the drawings out of it.

## Changing things

- **Adding a section:** copy a `<section>` in `index.html`. Each one carries its own pair of margin drawings. On screens under 1024px wide, only the first is shown, above the heading.
- **Placeholders:** text still to be written has `class="pending"`.
- **Drawing sizes:** `--w` is a drawing's width in pixels on the original 1080px card, so everything stays at the scale it was drawn. `--y` nudges it up or down.

## Before sharing

- Double-check the drive times in "Getting Here".
- The page asks search engines not to index it. Remove the `robots` tag in `index.html` to change that.

Body text is set in [Cardo](https://fonts.google.com/specimen/Cardo) (SIL Open Font License). The names are traced from the card.
