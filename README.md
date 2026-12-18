# Peekaboo Animals

A peekaboo game for toddlers, made for iPad. A little house with a shaking door waits on screen. One tap anywhere opens it, a friendly animal peeks out, pops out, makes its sound, and a voice says "This is a DOG!". After 10 animals the game says goodnight.

Play it: https://jefinson.github.io/peekaboo-animals/

## Put it on the iPad

1. Open the link above in **Safari** on the iPad.
2. Tap the **Share** button, then **Add to Home Screen**, then **Add**.
3. Open it from the new Peekaboo icon. It runs full screen and works offline after the first open.

Turn the volume up and the silent switch off. The first tap turns the sound on (iPad rule).

**Grown-up corner:** hold the top-left corner for 3 seconds for sound, voice, music, animals per session and Start over.
**Tip:** Settings > Accessibility > Guided Access keeps a toddler inside the game.

## What's in here

- `index.html`, `manifest.webmanifest`, `sw.js`, `icon-*.png`: the built app that GitHub Pages serves. All art and sounds are inside `index.html`.
- `src/template.html`: the game code. `src/build.py`: inlines the art and sounds.
- `assets/art/`: SVG art (house, door, 10 animals). `assets/sounds/`: MP3 sounds.

Rebuild after changing the code, art or sounds:

```
python3 src/build.py assets/art assets/sounds assets/sounds .
```

Then make the icons from `icon.svg` (for example with `cairosvg`). `sw.js` gets a new cache name on every build, so installed copies update the next time they open online.

## Credits

See `CREDITS.md`.
