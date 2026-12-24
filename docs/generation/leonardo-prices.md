# Leonardo.Ai prices

Credits for one generation, read on **24 December 2026** from the Leonardo
connector (`get_generation_cost`), which prices a request without running it.
Leonardo changes prices and models: ask it again before a large batch.

These are Leonardo credits. They do not compare with those of Runway or Gamma.

To refresh the list, take the ids from `list_models` and price each one with the
same request as in its table. The server answers about 60 requests a minute.

## Images

One picture with the prompt "A seagull in flight" ("A seagull" for
`portrait-perfect`, `stock-photography`, `illustrative-albedo`, `concept-art`,
`lifelike-vision` and `graphic-design`), everything else left at the model's default. Larger sizes cost more.

| Model | Credits |
| --- | ---: |
| `flux-schnell` | 2 |
| `anime-xl` | 3 |
| `kino-xl` | 4 |
| `lightning-xl` | 4 |
| `illustrative-albedo` | 4 |
| `concept-art` | 4 |
| `lifelike-vision` | 4 |
| `graphic-design` | 4 |
| `flux-dev` | 8 |
| `lucid-realism` | 8 |
| `krea-2-turbo` | 8 |
| `phoenix-v0.9` | 10 |
| `phoenix-v1.0` | 10 |
| `lucid-origin` | 12 |
| `ideogram/p-image-ideogram` | 15 |
| `portrait-perfect` | 16 |
| `stock-photography` | 16 |
| `bfl/flux-3.1-image` | 19 |
| `auto-preset` | 20 |
| `bytedance/seedream-5.0-flash` | 20 |
| `canva/craft-1-fast` | 20 |
| `seedream-4.0` | 30 |
| `seedream-4.5` | 30 |
| `minimax/h3-image` | 30 |
| `krea/krea-3` | 33 |
| `ideogram-v3.0` | 35 |
| `nano-banana-2-lite` | 35 |
| `krea/krea-2` | 38 |
| `gemini-2.5-flash-image` | 40 |
| `recraft-v4` | 40 |
| `google/nano-banana-2.1` | 43 |
| `google/gemini-nano-banana-3` | 43 |
| `bytedance/seedream-5.5` | 45 |
| `recraft/recraft-4.1` | 45 |
| `flux-kontext-pro` | 50 |
| `microsoft/mai-image-2.7` | 61 |
| `flux-pro-2.0` | 62 |
| `bfl/flux-3-image` | 65 |
| `gpt-image-2` | 65 |
| `openai/gpt-image-2.5-flare` | 70 |
| `openai/gpt-image-2.5-sunburst` | 70 |
| `openai/gpt-image-2.6-flare` | 70 |
| `openai/gpt-image-2.6-sunburst` | 70 |
| `ideogram-v4.0` | 70 |
| `ideogram/ideogram-4.6` | 76 |
| `ideogram/ideogram-4.5` | 80 |
| `nano-banana-2` | 80 |
| `seedream-5.0-pro` | 90 |
| `flux-kontext-max` | 100 |
| `gemini-image-2` | 140 |
| `recraft-v4-pro` | 250 |

## Video

### 5 seconds, 1280x720, other settings at their defaults

Sound is on where that is the default, as for `kling-3.0`.

| Model | Credits |
| --- | ---: |
| `wan-2.6` | 175 |
| `wan-2.7` | 225 |
| `pixverse/pixverse-v7` | 450 |
| `alibaba/happy-wan` | 525 |
| `kling-3.0` | 630 |
| `alibaba/wan-3.0` | 630 |
| `google/gemini-omni-1.1-flash-preview` | 630 |
| `kling-3.0-turbo` | 650 |
| `happy-horse` | 700 |
| `happy-horse-1.1` | 750 |
| `seedance-2.0-mini` | 800 |
| `grok-imagine-1.5` | 825 |
| `bytedance/seedance-2.5-flash` | 975 |
| `kling-4.0` | 1000 |
| `bfl/flux-3-video` | 1075 |
| `seedance-2.0-fast` | 1209 |
| `bytedance/seedance-2.5` | 1460 |
| `seedance-2.0` | 1512 |
| `bytedance/seedance-2.6` | 1550 |

### Priced with other settings

The size is the model's default unless given, so these do not compare directly
with the table above.

| Model | Credits | Request |
| --- | ---: | --- |
| `hailuo-03` | 75 | 5 s |
| `hailuo-2_3-fast` | 80 | 6 s |
| `hailuo-2_3` | 98 | 6 s |
| `seedance-1.0-pro-fast` | 100 | 5 s |
| `kling-2.5-turbo-standard` | 210 | 5 s |
| `seedance-1.0-pro` | 260 | 5 s |
| `kling-2.5` | 350 | 5 s |
| `kling-video-o-1` | 505 | 5 s |
| `sand-ai/magi-2` | 525 | 5 s |
| `kling-2.6` | 700 | 5 s |
| `kling-video-o-3` | 1400 | 5 s |
| `veo-3.1-lite` | 200 | 4 s, 1280x720 |
| `veo-3.1-fast-generate-001` | 600 | 4 s, 1280x720 |
| `veo-3.1-generate-001` | 1600 | 4 s, 1280x720 |
| `motion_2.0-fast` | 70 | all defaults |
| `auto-preset-video` | 90 | all defaults |
| `motion_2.0` | 200 | all defaults |
| `ltxv-2.3-fast` | 240 | all defaults |
| `ltxv-2.3-pro` | 360 | all defaults |
| `leonardo/lucid-motion` | 630 | all defaults |
| `bfl/flux-3.1-video` | 1040 | all defaults |

## Sound

At the default length; speech is one short phrase.

| Model | Credits | Request |
| --- | ---: | --- |
| `sound-effects-v2` | 4 | "Seagull call" |
| `elevenlabs/sound-effects-v3` | 6 | "Seagull call" |
| `dialogue-v3` | 90 | "Muito bem!" |
| `elevenlabs/eleven-v4` | 105 | "Inspira... Mantém... Muito bem!" |
| `seed-audio-1.0` | 350 | "Muito bem!" |
| `bytedance/seed-audio-1.5` | 380 | "Muito bem!" |
| `elevenlabs/music-v2.5` | 190 | "Calm music" |
| `music-v1` | 700 | "Calm music" |

## 3D

From the prompt "A seagull", at the defaults.

| Model | Credits |
| --- | ---: |
| `tripo3d/tripo-h3.1` | 260 |
| `rodin-v2` | 400 |
| `tripo3d/tripo-h3.5` | 510 |
| `meshy/meshy-7` | 1515 |
| `meshy/meshy-7.1` | 1515 |

## Editing a picture

One 1024x1024 picture.

| Model | Credits | What it does |
| --- | ---: | --- |
| `meta/sam-3-image` | 7 | select an object |
| `fal/object-removal` | 31 | remove an object |
| `remove-bg` | 40 | remove the background |

## The same models with other settings

| Model | Credits | Request |
| --- | ---: | --- |
| `kling-3.0` | 252 | 3 s, 1280x720, no audio |
| `kling-3.0` | 420 | 5 s, 1280x720, no audio |
| `google/nano-banana-2.1` | 43 | 1376x768 |
| `google/nano-banana-2.1` | 64 | 2752x1536 |
| `lucid-origin` | 8 | 1376x768, FAST |

## Not priced

Their price depends on the file: `kling-3.0-motion-control`, `ltxv-2.3-reframe`, `bytedance/video-upscaler`, `topaz/video-interpolate`, `topaz/video-upscale-precision`, `sync/lipsync-2.0`, `sync/lipsync-2.0-pro`, `bria/video-eraser`, `bria/video-background-removal-3.0`, `fal/mmaudio-2`, `veed/dubbing`, `veed/subtitles`, `meta/sam-3.1-video`, `bytedance/omnihuman-2.0`, `aurora-upscaler-creative`, `aurora-upscaler-precise`, `topaz/restore`, `fal/lineart`, `fal/ddcolor`, `fal/depth-map`, `fal/ic-light-2`. The
Leonardo Agent has no fixed price.
