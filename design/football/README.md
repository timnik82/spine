# Football mode: drawing sources

Everything the app ships is already in `src/assets/football/` and
`public/worlds/`. This folder keeps what those files were made from, so that new
poses and scenes do not start from zero. Nothing here is part of the build.

| Path | What it is |
| --- | --- |
| `comic-src/`, `comic/` | The player: Python that draws him, and three finished poses |
| `anim/rig.py` | Cuts the super-homem pose into jointed limbs and animates both sides |
| `export_player.py` | Namespaces that animation for the app |
| `anim/respiracao-profunda.py`, `anim/gato-assanhado.py`, `anim/ponte.py`, `anim/equilibrio-numa-perna.py`, `anim/marcha-no-lugar.py`, `anim/crescer-ate-ao-teto.py`, `anim/prancha-de-joelhos.py`, `anim/alongamento-lateral.py`, `anim/alongamento-musculos-coxa.py` | One exercise each; they write the app's SVG directly |
| `anim/sheet.cjs` | Contact sheet of any player at chosen seconds (needs Playwright) |
| `mock/` | The full-screen prototype: page, crowds, visiting animals, photo scenes |
| `bg/` | One file per prototype scene; `raman_3d.py` renders the laboratory in Blender |
| `music_loop.py` | Cuts a seamless loop out of a generated piece of music for a world |
| `snd/` | Animal sounds made with ElevenLabs, not used by the app yet |

Run the Python from this folder: `python3 comic-src/build.py`,
`python3 anim/rig.py`, `python3 export_player.py`.

## Adding a pose

1. Draw it in `comic-src/poses.py`, or animate it the way `anim/rig.py` does. The
   ink silhouettes of both limb segments go under both skin fills; that is what
   hides the seam at a bent joint.
2. Give every animation in the SVG the same loop length: the first one is the
   app's clock.
3. Add the exercise to `src/data/footballMovements.ts`. Its cue function has to
   match the keyframe percentages. A timed hold goes into `footballHolds` there;
   for the second side the app mirrors the picture, and whatever must stay
   readable carries the class `fb-unmirror`.

## Adding a world

The photographs were generated with Gamma at 16:9 and extended downwards by
`mock/photo.py`, because the mat needs ground to lie on. The untouched originals
are not in the repository. A good picture keeps its subject on the right, quiet
space on the left and at the top for the numbers, and ground along the bottom.

Save it at about 2048×1526 as WebP in `public/worlds/` and list it in
`src/data/worlds.ts`. Overlay layers must have the same proportions as the
picture, because both are cropped by the same `object-fit`.

The Raman laboratory was modelled from photographs of a real instrument. The
graphene bands (G 1583, 2D 2678 cm⁻¹) are typical monolayer values at 532 nm,
not a measurement.

## Music for a world

1. Generate a minute of instrumental music at a steady tempo
   (`docs/generation/README.md` says with what, and what to ask for).
2. With `ffmpeg` on the path and `numpy` installed,
   `python3 music_loop.py <track.mp3> ../../public/sounds/music/<world id>.mp3`
   cuts 20 bars at 100 bpm, blends the seam, evens the loudness and writes a
   mono MP3 of about 580 kB. Other tempos and lengths go after the file names.
3. Put the `loopSeconds` it prints into `src/data/worldMusic.ts`.

The generated tracks themselves are not in the repository.

## Movement in a world

- `src/components/worlds/<Name>Scene.tsx` holds what moves inside a picture. It
  is placed in per cent of the whole picture and animates only `transform` and
  `opacity`, because it runs on a 2016 iPad. Register it in `index.tsx` there.
  A scene with mist of its own does not need `fog` in `worlds.ts`.
- The layers were cut from the pictures with the scripts in `scenes/`. They are
  a record of how it was done: the paths inside point to a scratch folder.
  The dinosaurs' necks are cut into joints that the browser turns: use that,
  not a column of frames, for a slow bend, which needs too many frames.
- Animals that pass by are listed in `src/data/visitors.ts` and invited in
  `worlds.ts`. They were generated on a flat green or magenta ground and cut out
  with `cutout.py`; every one faces right. The shark and
  the fish are columns of frames made with `swim_frames.py`; the slow whale is
  cut into joints with `swim_joints.py`; birds were filmed from the same
  stills in Runway (Kling 3.0 Standard, 3 s) and cut with `flap_frames.py`. Sounds are in `public/sounds/worlds/`.

Which service to generate with, and what it costs:
[`docs/generation/`](../../docs/generation/README.md).
