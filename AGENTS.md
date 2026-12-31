# Spine

Spine is a single-page, frontend-only React app (Vite + TypeScript + Tailwind v4, shadcn-ui components) that guides children through a therapeutic spine exercise programme. UI text is in Portuguese. There is no backend, database, or auth.

## Cursor Cloud specific instructions

- This is a frontend-only Vite app. There is no lint script. The quality gates are `npm run typecheck` (tsc `-b --noEmit`), `npm run build` (`tsc -b && vite build`) and `npm run test` (Vitest + Testing Library, jsdom; specs live next to the code as `*.test.tsx`).
- Dev server: `npm run dev` (Vite, serves at `http://localhost:5173/`). It binds to localhost only — it is not exposed on the network unless started with `--host`.
- The app is a client-side state machine (see `src/App.tsx`): `intro → prepare → active → rest → … → final`. Timed exercises take the `prepare` countdown before every leg; repetition exercises go straight to `active`. Finishing an exercise opens the next one's intro, and finishing the last one closes the session on `final`. There is no per-exercise completion screen. State resets on page reload, so reloading the page always returns to the intro screen.
- The bar at the top that jumps between exercises (`src/components/ExerciseNav.tsx`) is a debugging aid. It is off by default and appears only when Definições → Para testar → Navegação rápida is on (`src/hooks/useQuickNav.ts`). The Para testar section is for the adult: it shows only after the Definições heading has been tapped twice in quick succession (`src/hooks/useMultiTap.ts`), or while the bar is already on; the same two taps hide it again. A hold was tried first and lost to text selection on iPadOS. In tests, set `QUICK_NAV_STORAGE_KEY` to `on` rather than going through the taps. The section also prints the viewport numbers (`src/components/ViewportReadout.tsx`), for checking on the device whether the page reaches the edges of the screen.
- On the active exercise screen the `Instruções` and `Seguinte` buttons sit next to each other; when testing via GUI automation, click carefully to avoid advancing the set when you meant to open the instructions overlay.

## Target platform

The app ships to **mobile Safari on iOS**. That is the reference browser — not Chrome, not desktop.

Two devices matter, and they answer different questions:

- **A 9.7-inch iPad (768x1024 points) is the delivery target.** Judge layout, spacing, and anything viewport-shaped against it. A phone-sized screen is the wrong reference for how the app will actually be used, and no simulator ships that exact size any more — the closest checks are an iPad simulator for real WebKit plus a 768x1024 browser viewport for the geometry.
- **An iPhone is the device on hand for verification.** It settles input, audio, and WebKit behaviour; it says nothing about whether the iPad layout holds.

The dev preview runs on Chromium, so "it works in the preview" is not evidence for input, audio, or viewport behaviour. When a change touches any of those, state plainly which device it was verified on, or that it was only checked locally. An unverified fix is fine; an unverified fix reported as done is not.

## Football mode

Definições → Aspeto switches between `futebol` (default) and `classico`. The child sees `futebol` as **Aventura**, because the worlds are about more than football; the code, the stored value and the file names keep `futebol`. Football mode replaces an exercise's screens when the player has been drawn for it in `src/data/footballMovements.ts`: repetitions use `src/screens/FootballScreen.tsx`, timed holds use `src/screens/FootballHoldScreen.tsx`, and both share `src/components/FootballLayout.tsx`. All ten exercises have one now; one without an entry would keep its classic look. A hold keeps one mounted screen through intro, prepare, active and rest, so the scenery never reloads; the exercise timer does the counting there and the player's movement is only decoration.

- The player's CSS animations are the clock. `useMovementLoop` reads `currentTime` from them, so repetitions and cues cannot drift from the picture. Re-injecting the SVG markup restarts that clock, which is why `Player` is memoised. jsdom has no `getAnimations()`, so tests exercise the fallback clock, not this path.
- The cue percentages in `footballMovements.ts` mirror the keyframes in the SVG. Change both together.
- Worlds are dealt once per session and an exercise sees all of them before any repeats (`src/data/worlds.ts`). Seen worlds are stored when shown, not when dealt.
- The player ignores `prefers-reduced-motion` on purpose: he is the instruction. Everything decorative respects it.
- `?mundo=naufragio,piratas` in the address puts those worlds behind the football exercises, in programme order, for checking them on a device.
- Each world has its own music (`src/data/worldMusic.ts`, files in `public/sounds/music/`), played by `src/lib/music.ts` through the audio context of `src/lib/sounds.ts`. It is wanted from the introduction on, so loading begins before *Começar*; it is heard from *Começar* on, or as soon as the loop has arrived, and it pauses with the exercise. Definições → Som → Música turns it off; the speaker button on the screen pauses animals and music together.
- Music is decoration, like the animals: it starts once the audio context runs and is simply absent until then. It sits at `MUSIC_VOLUME` and is pulled down while a countdown beep or an animal plays (`duckMusic`); the beeps are the instruction and must stay on top.
- Animals (`src/components/WorldVisitors.tsx`) are decoration: their sounds are skipped when the audio context is not running, and football repetition screens hold the keep-alive so that iOS leaves it running between them.
- Drawing sources and how to add a pose or a world: `design/football/README.md`.

## The installed app starts one status bar short

Opened from the home screen with `viewport-fit=cover` and a `black-translucent` status bar, iOS gives the page a viewport shorter than the screen by the height of the status bar, and shows the `html` background in the strip left at the bottom. `100vh` is the whole screen there, so `src/index.css` makes `html` and `body` that tall in standalone mode, which makes iOS grow the viewport. It is a workaround taken from published reports, confirmed on an 11-inch iPad Pro in the installed app; Definições → Para testar prints the numbers that settle it on another device. Do not stretch the screen roots instead: WebKit stops drawing at the short edge. Chromium cannot reproduce any of this; only the device can confirm it.

## Touch input is best-effort

`pointerdown` says a gesture started. Nothing guarantees anything will finish it. iOS Safari drops `pointerup` when the finger drifts off, when the gesture becomes a scroll, and when the system takes over (Control Centre, notification shade, an incoming call).

- Never make correctness depend on the closing event reaching the element that started the gesture. Listen for release on `window`, unconditionally.
- Do not build on pointer capture. `hasPointerCapture()` returns `true` the instant `setPointerCapture()` is called — the spec sets a *pending* override — so any fallback gated on it is dead code that reads as correct.
- Prefer state that heals itself over state that enumerates failure cases. A lost signal should cost one interaction; it must never leave a control stuck or unresponsive until reload.
- WebKit does not reliably honour `touch-action` on SVG children. Put it on an HTML ancestor if it has to hold.

## Verify semantics, don't infer them

Most of the cost of the stuck-crown bug (PR #8, four failed rounds) was one guard everybody assumed could be false. Before relying on what a DOM API returns, check the spec or MDN — especially for anything whose return value gates a fallback path. If a branch can never be taken, the safety net it guards does not exist.

## Pointer tests in jsdom prove less than they look

Synthetic `PointerEvent`s carry pointer ids the browser never issued, so `setPointerCapture()` throws and capture-dependent code takes a different branch than it does on a device. A green pointer-lifecycle suite does not mean the gesture survives iOS.

Test the failure modes directly: release arriving on `window` instead of the element, release never arriving at all, and a fresh press after a lost one.

## Audio

iOS blocks audio until a user gesture and adds audible latency to `HTMLAudioElement`. Decode short interface sounds into Web Audio buffers ahead of the interaction and play them as one-shot sources. Expect the first sound of a session to be the weakest — that one cannot be fixed, only moved earlier.

**Unlock from a tap, not from a mount effect.** `new AudioContext()` outside a gesture leaves the context `suspended`. `resume()` without starting a node in the same turn is often ignored on WebKit. Call `unlockStopwatchSounds()` from *Começar*, *Iniciar*, overlay close, skip-rest, and the crown: it resumes and starts a 1-sample buffer. Timed screens call `holdStopwatchKeepAlive()` so a silent looping source keeps iOS from re-suspending during prepare/the hold; idle screens call `releaseStopwatchKeepAlive()`. Unlock itself does not set `keepAliveWanted`. Re-resume on `visibilitychange` / `focus` / `pageshow`, but restart the silent loop only when `keepAliveWanted` is true. A mount-time call prepares crown-click and beep buffers but cannot unlock audio.

Shipped crown clicks live in `public/sounds/` (`stopwatch-press.mp3`, `stopwatch-release.mp3`) and are decoded by `src/lib/sounds.ts`. Countdown beeps are synthesized in `src/lib/countdownBeep.ts` (no sample files): four beeps at 4, 3, 2, 1 remaining — 660 Hz / 120 ms for the first three, 1320 Hz / 350 ms for the last — sine + 0.15 second harmonic, 5 ms attack / 30 ms release, peak gain 0.6. `useCountdownCue` fires them off the displayed remaining second. Prepare is only 3 seconds and stays silent so the child always hears exactly four beeps, never three.

Music loops are MP3, and an MP3 decoder may add silence at either end. So `design/football/music_loop.py` writes each file with a little of the loop repeated before and after it, and the app plays a window of exactly `loopSeconds` from inside the file (`loopStart` / `loopEnd` on a looping buffer source). Do not loop a music file whole, and do not play one with `<audio loop>`: iOS leaves a gap at the seam. One decoded loop is cached at a time; while a world changes, the loop fading out and the one arriving overlap for a moment.

To generate a new short SFX (local or Cloud Agent), run `npm run sfx -- "soft wooden click"` or `node scripts/generate-sfx.mjs "…" --out public/sounds/name.mp3 --duration 1.2`. Duration defaults to 2 seconds; if the user or the task names a length, pass `--duration` (0.5–30). `npm run sfx` loads `.env` then `.env.local` if they exist; an already-set `ELEVENLABS_API_KEY` wins. It calls ElevenLabs `POST /v1/sound-generation` and needs that key in the environment (Cloud Agent secret / local `.env`), never in the repo and never as a `VITE_` variable.

To listen to sounds from inside an agent session, build a self-contained player page instead of sending files one by one: `npm run sfx:player -- public/sounds --title "Stopwatch sounds"` (accepts files or directories, `--out` defaults to `dist-sound-player/index.html`). It embeds each file as a base64 data URI, so the page needs no server and no network — open it locally, or publish it as an Artifact and play the whole batch in the chat with per-track play buttons, real waveforms and click-to-seek. The 16 MB Artifact limit caps a page at roughly 11 minutes of 128 kbps MP3; the script refuses to build past that rather than failing on publish.

## Generating pictures, video and sound

Before generating anything with Leonardo, Gamma, Runway or ElevenLabs, read `docs/generation/README.md`: which service and model to choose for what, and what each costs. Ask for the price before spending credits, and update the table there when a model has been tried or a price has changed.

## Learned User Preferences

- Small ignore-only housekeeping can go straight on `main` when asked; dependency and security lockfile updates go on a branch with a PR.

## Learned Workspace Facts

- Git `origin` is `timnik82/spine`, a public fork of `labramik/spine`. There is no local `upstream` remote.
- Vercel project `spine` is linked to `timnik82/spine` and must build with Vite (`npm install`, `npm run build`, `dist`), not a custom `build.mjs`.
- `.zcode/` and `.cursor/hooks/` are gitignored local agent/hook state; keep `.cursor/environment.json` tracked as Cloud Agent config.
