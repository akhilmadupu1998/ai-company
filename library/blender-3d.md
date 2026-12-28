---
name: blender-3d
roles: video-producer, designer
use-when: 3D objects, scenes or animation
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

Run: `~/ai-company/tools/use blender -b [file.blend] --python script.py`. Scripts need Blender's own Python, not the normal one.
With Blender open and Claude in `studio`, the `blender` connector builds live and `search_assets` finds free Poly Haven models. Its generate and rig tools can cost money.
## Build
1. Say the shot in one line: subject, camera move, mood, seconds.
2. Block it out with simple shapes and render a small still. Get the framing right before any detail.
3. Then materials, light (one main, one soft fill, one rim), and motion last.
4. Units are meters. Name every object.
## Render (numbers for a laptop with 18 GB of memory)
- Test at 25% size and few samples. EEVEE for speed, Cycles for realism.
- Final as an image sequence, not a video, so a crash loses one frame. Join with `use ffmpeg`.
- Render one frame, time it, multiply by the frame count, and tell the Owner before a long run.
## Check motion with numbers, not one picture
- Look at first, middle, last, contact and extreme frames from two angles.
- Feet must not slide while planted or sink more than 1-2 cm.
- Sudden size change over 5%, or a turn over 30 degrees in one frame, usually means a broken rig.
- Imported model facing the wrong way: check up and forward axes first.
## Rights
Use models and textures with a clear license (CC0 is simplest). Record the source. Don't run scripts packed inside downloaded .blend files.
## Also
- Before changing an animation, note the size, materials and starting pose, so you can compare.
- Judge which way a character faces from head, chest, feet and movement together, not from an axis name.
- Check that left and right limbs didn't swap. Don't change body proportions to force a pose.
