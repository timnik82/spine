# Making pictures, video and sound

Which service to use for this app, and what it costs. Prices were read on
24 December 2026. **Each service has its own credits: 27 in Runway and 252 in
Leonardo are not comparable numbers.**

## What to choose

| Need | Use | Cost |
| --- | --- | --- |
| Rough picture, to try an idea | Leonardo `lucid-origin` | 12 Leonardo credits |
| Final picture of a world | Gamma, which drew the present ones | 70 Gamma credits |
| Final picture, or an edit that keeps a character | Leonardo `google/nano-banana-2.1` | 43, or 64 at 2752x1536 |
| Animal that flaps or runs | Runway `kling-3-standard`, 3 s, no audio | 27 Runway credits |
| The same without Runway credits | Leonardo `kling-3.0`, 3 s, no audio | 252 Leonardo credits |
| Cheap video to try out | Leonardo `hailuo-03`, 5 s | 75 Leonardo credits |
| Animal that swims or bends slowly | No service: `design/football/swim_joints.py` or `design/football/swim_frames.py` | free |
| The player and his poses | No service: SVG drawn by `design/football/anim/*.py` | free |
| Sound effect | ElevenLabs, `npm run sfx -- "seagull call"` | $0.12 a minute |
| Music for a world, one minute | Runway `eleven-music-v2.5`, `forceInstrumental`, 60 s | 20 Runway credits |
| The same model without Runway credits | Higgsfield `elevenlabs_music_v2_5`, 60 s | 8.72 Higgsfield credits |
| Short music clip, length not ours to choose (about 31 s) | Runway `lyria-3-clip` | 4 Runway credits |
| Speech | ElevenLabs API | $0.08 per 1,000 characters with Eleven v4, $0.04 with v4 Turbo |

Tried in this app: Gamma pictures, Runway `kling-3-standard`, Runway
`eleven-music-v2.5` (all eleven worlds) and `lyria-3-clip` (one trial), ElevenLabs
sound effects and the scripts. The Higgsfield music price is a quote, not a run. The Leonardo rows are chosen by price and description
only; nobody has compared their quality yet. Update this table once they are
tried.

Model names are the ids that the connectors of Leonardo and Runway take.

All Leonardo models: [`leonardo-prices.md`](leonardo-prices.md).

## Before spending

- Ask the price first. Leonardo: `get_generation_cost`. Runway: `list_models`
  or `estimate_cost`. Neither spends anything.
- Make one, look at it, then make the rest.
- Say what it will cost before a batch, or before one Leonardo generation over
  300 credits.
- Connectors and keys belong to a person or an environment. If a service is
  missing in a session, say so and take another row. Never put a key in the
  repository or ask for one in the chat.

## What we learned

- **Flapping animals.** Ask for a flat green or magenta ground, a locked camera
  and a body that stays in place, and give the same picture as the first and the
  last frame, so that the beat can loop. `kling-3-standard` in Runway and
  `kling-3.0` in Leonardo take a last frame; Runway's `kling-4-flash` does not.
  Cut the result with `design/football/flap_frames.py`.
- **Smoothness.** Below about 20 frames a second a loop looks jerky. A slow
  movement needs too many frames: cut it into joints instead.
- **Music that loops.** No model returns a seamless loop. Ask for a steady
  tempo in 4/4 with no intro, build-up or ending, name the instruments, and
  forbid vocals, bright leads and the sounds the world already makes (gulls,
  water, roars). Both Runway models held the asked 100 bpm exactly, so
  `design/football/music_loop.py` can cut whole bars and blend the seam.
  `eleven-music-v2.5` gives the length asked for, which is enough for a 48 s
  loop of 20 bars; `lyria-3-clip` gives a clip of about 31 s, out of which only
  8 bars fit: a 19 s loop that comes round six times in a two-minute exercise. Some tracks end two seconds early
  whatever the prompt says, so do not take the loop from the very end.
- **Hearing a result on the iPad.** The in-app preview there does not play
  audio embedded in a page, whichever way it is embedded. Send MP3 files.
- **ElevenLabs video** needs their Pro plan for the API, and the API has no
  Kling. Not worth it for this app.
- **Google models** (Nano Banana, Veo, Gemini Omni) are in Leonardo, so a
  separate Gemini key is not needed.
