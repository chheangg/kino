# Drawn battle: a worked example

A 22 s fight made with kino as it is: one script layer, two GPU programs, subtitles and sound. A boy
with a blade meets a giant umbrella ghost at a temple. It shows how a 3D character can read as 2D animation.
The lessons are in [drawn-figures](../../skills/kino/references/drawn-figures.md) and
[drawn-figures-motion](../../skills/kino/references/drawn-figures-motion.md): read them first.

![Nine pictures from the battle](frames.jpg)

This is an experiment, not a part of kino's engine. The code is dense and made for one scene. Learn the
method from it; do not build a product on it. Known weak points: the hands stay fists, the stance is
stiff, and the last three seconds are too still.

## Run it

Needs Python 3 with `numpy` and `Pillow`, `ffmpeg`, `esbuild` and kino. Copy this folder first: the
scripts write next to themselves.

1. Get the character: `sakurada_fumiriya.zip` from https://opengameart.org/content/vroid-studio-cc0-models
   (a VRoid Project sample; the license inside the file allows commercial use, changes and
   redistribution, without credit). It is not in the repository because of its size.
2. `python3 prepare.py "Sakurada Fumiriya.vrm" hero.glb` (about 10 s)
3. `python3 sounds.py && python3 score.py`
4. `KINO="kino --data-dir /an/empty/folder" python3 battle.py 4.7,13.3` makes the project and draws those
   two moments as `b.png`. `WIDTH=1920` draws them at full size, for judging.
5. `python3 render.py battle final battle.mp4` renders the film into `video/`.

## The files

| File | What it does |
|---|---|
| `prepare.py` | Makes a VRM ready: rounder body, calm surface directions, flat clothes, seam lines |
| `stage.js` | The drawing: poses, flat colors, drawn shadows, lines, paint filter, camera, clock |
| `kit.js` | The cape and the blade |
| `foe.js` | The umbrella ghost |
| `temple.js` | The 3D place, and what swings in it |
| `poses.py`, `stand.py`, `moves.py`, `fight.py`, `shot.py` | Poses as degrees per bone, hand shapes, helpers for moves |
| `battle.py` | The film: every shot, move, camera, light, hit, subtitle and sound |
| `roof.py` | Puts the parts into one script and sends it to kino through its tools |
| `mcp.py`, `render.py` | Talk to kino as an agent does; render |
| `sounds.py`, `score.py` | Effects and music made from tones and noise, no samples |
| `voice/` | Three Japanese lines; `sayja.cjs` makes them with Kokoro (Apache-2.0, voice `jm_kumo`) |

## Where to look in the code

- A move from pose to pose: `hit()` in `battle.py`.
- The mouth that follows the voice: `loud()` in `battle.py`.
- The slow moment before the drop: `later()` in `battle.py` moves everything after it by 2 s.
- The one list of hits that the place answers to: `HITS` in `battle.py`, read in `temple.js`.
- Lines between numbered pieces: `trace` in `stage.js`. The paint filter: `brush` in `stage.js`.

## Limits met

- Setup of a script layer may take 5 s; a busy computer misses it. Try again.
- The script is about 82,000 characters after `esbuild`. Shots and poses should become data.
- A final render outlives one wait: keep the connection open and wait on the job id.
