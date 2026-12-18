# GoBottle Lid Try-on

GoBottle is made by humangear. See the campaign on Kickstarter: [GoBottle by humangear](https://www.kickstarter.com/projects/gobottle/gobottle-by-humangear/description).

A single-page "try-on" for the humangear GoBottle: pick one of the four bottle colors (Gray, Green, Blue, Orange) and one of the nine lids (Loop, Grip and Pivot, three colors each) to see that combination as a photo. A grid below shows all 36 combinations, and a short note explains what each lid style is built for.

## About

I built this page with Claude, Anthropic's AI assistant, while backing the GoBottle Kickstarter. With 4 bottle colors and 9 lid options, I couldn't picture which combination I wanted, so I made a way to try them all on side by side. I hope it helps other backers decide too. — Ken Wallace

## Run it

Open `index.html` in a browser. It has no build step or dependencies.

## How the photos are made

Each image in `img/` is a composite of humangear's product photos in `source/`. The bottle body comes from `bottle-colors.jpg` and the lid with its collar from `lids.jpg`. Both are cut where the collar meets the bottle, and the lid is scaled to the body's width.

To rebuild them (needs Python with Pillow and NumPy), run from the repo root:

```
python3 tools/build_composites.py
```

Images are named `<bottle>-<lid style>-<lid color>.jpg`. In file names the bottle colors are `charcoal` (Gray), `forest` (Green), `aqua` (Blue) and `orange`.

## Photo credit

The product photos in `source/` and the composites built from them in `img/` are humangear's own images of GoBottle, and humangear, inc. holds all rights to them. They're used here only to show the bottle and lid combinations. GoBottle, Loop, Grip, Pivot and humangear are humangear's names. This is an unofficial fan project and isn't affiliated with or endorsed by humangear.

## Icons

The favicon is a stylized Loop lid. `favicon.svg` is the source; `favicon.ico` (16, 32, 48 px), `favicon-16x16.png` and `favicon-32x32.png`, `apple-touch-icon.png` (180 px, square corners since iOS rounds them) and `icon-192.png` / `icon-512.png` (for `site.webmanifest`) are rendered from it.
