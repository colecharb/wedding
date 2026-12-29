# Cole & Clementina

A one-page wedding site based on our save-the-date. It's plain HTML and CSS with no build step.

```bash
python3 -m http.server -d site
```

Then open http://localhost:8000.

- `site/`: everything that gets deployed (`vercel.json` points Vercel here). Text lives in `index.html`.
- `source/`: the original save-the-date, and the script that cuts the drawings out of it.

## Changing things

- **Adding a section:** copy a `<section>` in `index.html`. Nothing else needs updating. The `inline` drawing above the heading only shows on screens under 1024px wide.
- **Placeholders:** text still to be written has `class="pending"`.
- **Drawing sizes:** `--w` is a drawing's width in pixels on the original 1080px card, so everything stays at the scale it was drawn. `--in` nudges a margin drawing away from the text.

## How the margins scroll

On wide screens the margin drawings are one tall composition (`.margins` in `index.html`). It's shorter than the page and scrolls slower, so the drawings and the text reach the end together. The height comes from the page itself, and the pieces spread out to fill it. Two extra pieces appear once the page passes 3200px.

`--art` in `style.css` sets how tall it is. Lower means tighter and slower, but much lower lets the urchins run into the last lines of text.

Narrow screens, and visitors who ask for reduced motion, get the same drawings without the slower scroll.

## Before sharing

- Double-check the drive times in "Getting Here".
- The page asks search engines not to index it. Remove the `robots` tag in `index.html` to change that.

Body text is set in [Cardo](https://fonts.google.com/specimen/Cardo) (SIL Open Font License). The names are traced from the card.
