# Peekaboo Animals

A peekaboo game for toddlers, made for iPad. A little house with a shaking door waits on screen. One tap anywhere opens it, a friendly animal peeks out, pops out, makes its sound, and a voice says "This is a DOG!". After 10 animals the game says goodnight.

Play it in Safari: https://jefinson.github.io/peekaboo-animals/

Or install the real iPad app: see [Install the real iPad app](#install-the-real-ipad-app-free-from-windows).

## Put it on the iPad as a Home Screen web app

1. Open the link above in **Safari** on the iPad.
2. Tap the **Share** button, then **Add to Home Screen**, then **Add**.
3. Open it from the new Peekaboo icon. It runs full screen and works offline after the first open.

Turn the volume up and the silent switch off. The first tap turns the sound on (iPad rule).

**Grown-up corner:** hold the top-left corner for 3 seconds for sound, voice, music, animals per session and Start over.
**Tip:** Settings > Accessibility > Guided Access keeps a toddler inside the game.

## Install the real iPad app (free, from Windows)

The cloud build turns the game into a real iPad app file, `Peekaboo.ipa`, every time the game changes.
Download it from **[Releases](https://github.com/jefinson/peekaboo-animals/releases/latest)**.

A free Apple ID can install it with no fees. Apple makes free installs stop opening after 7 days, so you repeat step 4 once a week.

**One-time setup on the PC**

1. Install **iTunes** from apple.com (use the direct download for Windows, not the Microsoft Store version).
2. Install **Sideloadly** from https://sideloadly.io.

**Install**

3. Plug the iPad into the PC with a USB cable, unlock it and tap **Trust** if asked.
4. Open Sideloadly, drag `Peekaboo.ipa` into it, type your Apple ID and click **Start**. Sign in to your Apple ID when it asks.
5. On the iPad, open **Settings > General > VPN & Device Management**, tap your Apple ID and tap **Trust**.
6. If the app still won't open, turn on **Settings > Privacy & Security > Developer Mode** and let the iPad restart.

**Every week:** plug in and repeat step 4 (Sideloadly can also do it over Wi-Fi if left running).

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
