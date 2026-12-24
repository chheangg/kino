# Drawn figures from 3D (Japanese animation style)

Contents: The way in, What makes it read as drawn, Light, Lines, The place, Check every shot, What failed, Sources.

Read this when someone wants a character, scene or fight in the style of Japanese animation. The character is a 3D figure (a VRM
file) drawn so that it reads as 2D. Movement, hands, shots and sound: [drawn-figures-motion](drawn-figures-motion.md).
A script layer does the drawing ([script-3d](script-3d.md)). A complete 22 s example with all its code
is in `docs/drawn-battle/` of kino's repository. Characters and stories are original: study other
people's work for its principles, never copy a figure or a scene.

## The way in

1. Get a VRM whose license allows the use. Read it inside the file (`meta`) and keep it with the project.
2. Prepare it once, outside the draw (`prepare.py`): split triangles until the body is round, smooth the
   directions its surface catches light from, one flat color per garment. A script layer has 5 s for setup.
3. Get ONE still of the face right before anything moves. Then a still of the body, then of each shot.
4. Poses are degrees per VRM bone name, so they work on another VRM figure with the same bones.
5. Plan the shots, then the key poses, then the moves, then the cloth, then the light, then the sound.

## What makes it read as drawn

In order of effect:

1. One flat color per piece of clothing, and one flat shadow tone. Never the soft painted texture.
2. Shadows are large, simple shapes with sharp ends. On skin only the drawn ones: hair on the face, chin
   on the neck. No light falling softly over a cheek or a hand.
3. Close shots. Waist up or nearer, three-quarter view, cropped by the frame. A whole body seen from the
   side looks like a game.
4. Hardly any perspective: move the camera far away and narrow its view (the sample's `flat`). Keep strong
   perspective for a fist or blade that comes at the viewer.
5. The face is drawn flat: eyes, lashes, brows and mouth are plain shapes. The mouth is one dark shape
   without teeth. In a side view, turn the mouth and near eye a little toward the camera.
6. Small figures need help: larger head and eyes, fewer lines, painted folds and shadow shapes. A flat
   fill with an outline still looks like a 3D body from far away.
7. Everything follows the same rule. One prop with a soft shadow gives the whole picture away.

Leave out reflections, ambient occlusion, bloom on skin, rough surfaces and rim light on every edge:
they are rules for realism.

## Light

- Multiply the character by the color of the place. If they look pasted in, they are too bright.
- Warm only the edge that faces the moon, lamp or fire.
- Give the face its own light so that it stays readable; studios do this too [1].
- A black and white picture at the hit: one or two drawings, once. More than 3 big flashes a second is a
  danger to viewers, and kino refuses the final render.

## Lines

- A line is the edge between two shapes, found in a picture that gives each piece its own number. Shells
  pushed out from the model flicker and poke through hair.
- Color: a darker tone of the paint beside it. Weight: even, the outline of the face heaviest, about 0.25%
  of the picture's height.
- Give every finger its own number, or the hand is a mitten.
- Draw at double size and average down, for smooth edges.
- Lines belong to what moves. The painted place has none.

## The place

- Build it in simple 3D (terrace, hall, roofs, trees, sky) so that the camera can move, then run a paint
  filter over the place only: each pixel takes the calmest of the patches around it (Kuwahara) [2].
- Small patches. Large ones look blurry, and noisy color steps look like dashes. Less texture far away.
- Muted colors, a bright shape (moon, window) behind the head, a slightly tilted horizon.
- The fastest shots drop the place for brush strokes or speed lines in four flat colors.
- Things in it answer the action: lanterns swing, dust lifts, petals fall.

## Check every shot

Look at each shot at full size, not at a small preview:

- light: does the figure have the color of the place?
- 2D: does any surface, hand or prop look round and shaded?
- background: clear, no dashes, no blur, no post or branch over the face?
- body: every arm whole, no cloth through a sleeve, no gap at the neck, blade not doubled?
- the first picture after every cut: cloth that uses the old camera turns edge-on.
- holds: compare two frames of a hold; no pixel may change.

## What failed

- People drawn from vector shapes or painted by code.
- A paint filter alone on a shaded 3D figure.
- A flat outlined town: a cartoon. A sharp 3D town: a game.
- Rounding the model while drawing: over the setup limit.
- Idle breathing and drifting on a held pose: it reads as a game character waiting.
- `cast` as a name in GLSL: a reserved word, nothing is drawn and no error says why.

## Sources

1. A studio's talk on its 3D fighting game that looks drawn: shadow edges set by hand, no normal maps, a
   light per character, key poses without in-betweens:
   https://game.watch.impress.co.jp/docs/news/20150307_691725.html and 400 to 600 bones a figure for
   stretch and squash: https://www.famitsu.com/news/201503/08073525.html
2. How the paint filter works and what it costs: https://blog.maximeheckel.com/posts/on-crafting-painterly-shaders
