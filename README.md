# Peekaboo Animals

A peekaboo game for toddlers, made for iPad. Something on screen shakes and knocks. One tap anywhere opens it, a friendly animal peeks out, pops out, makes its sound, and a voice says "This is a DOG!". After 10 animals the game says goodnight.

**Six levels**, each with its own 10 animals, sounds and music. The home screen shows all six as big pictures; tap one to play.

| Level | What shakes | Animals |
|---|---|---|
| 1 Little house | the door knocks | dog, cat, cow, duck, sheep, pig, horse, chicken, lion, elephant |
| 2 Garden | a bush rustles | dog, cat, bunny, bird, frog, squirrel, mouse, hedgehog, ladybug, duck |
| 3 Farm | the barn doors knock | cow, pig, horse, sheep, goat, donkey, rooster, turkey, goose, chick |
| 4 Under the sea | a treasure chest rattles | fish, octopus, crab, turtle, dolphin, whale, seal, starfish, seahorse, otter |
| 5 Snowy land | an igloo's ice door jingles | penguin, polar bear, walrus, fox, reindeer, puffin, moose, owl, bunny, dog |
| 6 Jungle | a leafy tree sways | monkey, parrot, toucan, giraffe, zebra, hippo, panda, koala, sloth, elephant |

**Back to the levels:** hold the round house button (top right) for 2 seconds. A quick tap does nothing, so a toddler won't leave by accident.

Play it in Safari: https://jefinson.github.io/peekaboo-animals/

Or install the real iPad app: see [Install the real iPad app](#install-the-real-ipad-app-free-from-windows).

## Put it on the iPad as a Home Screen web app

1. Open the link above in **Safari** on the iPad.
2. Tap the **Share** button, then **Add to Home Screen**, then **Add**.
3. Open it from the new Peekaboo icon. It runs full screen and works offline after the first open.

Turn the volume up and the silent switch off. The first tap turns the sound on (iPad rule).

**Grown-up corner:** hold the top-left corner for 3 seconds for sound, voice, music, animals per session, All levels and Start over.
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
- `assets/art/`: SVG art (house, door, 50 animals, `scene-*` hiding places and backgrounds). `assets/sounds/`: MP3 sounds.
- `src/make_art.py`, `src/make_scenes.py`: draw the Level 2-6 animals and scenes (`python3 src/make_art.py assets/art`).

Rebuild after changing the code, art or sounds:

```
python3 src/build.py assets/art assets/sounds assets/sounds .
```

Then make the icons from `icon.svg` (for example with `cairosvg`). `sw.js` gets a new cache name on every build, so installed copies update the next time they open online.

## Credits

See `CREDITS.md`.
