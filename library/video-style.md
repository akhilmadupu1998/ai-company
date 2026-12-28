---
name: video-style
roles: video-producer, designer
use-when: copying the feel of reference videos and making music edits
learned-from: affaan-m/ECC@2.2.3
updated: 2026-12-28
---

## Set direction before cutting
- Pick one primary visual genre and at most one accent before generating or cutting; never blend distinct genres into one generic look.
- Keep the content brief (what happens) strictly separate from the style spec (how it looks) so subject words do not leak into colour grading.
- Use one accent colour per shot (e.g., warm gold in dark frames or cool iridescence in bright frames) and ban hedging words like "varied" or "mixed" from specs.
- Keep camera motion slow and weightless in quiet sections, saving speed ramps and fast cuts for the drop.
- Avoid crossfades in tempo sections, mixed aspect ratios in one timeline, or holding a shot past its musical phrase.
## Measure references instead of prompting
- Measure reference clips instead of describing colour in prompts; add "Colour: none. Render neutral." so grading happens cleanly afterwards.
- Measure chroma by luminance zone (`L*` edges `[0, 15, 35, 55, 75, 100]`) using median and MAD, not mean and std, which skews ~3x too strong.
- Track contrast as `std(L*)` and record background share (pixels below `L* 10`); mean/MAE alone can look fine on lifted, muddy blacks.
- Mask static UI chrome using temporal variance (footage moves, UI does not) before measuring, or status bars and icons will skew the stats.
- Sweep scene-detector thresholds downward in one decode pass, picking the highest threshold that keeps >=90% of cuts and rejecting rates >100/min.
## Cut and sync to the beat
- Lock every hard cut to a beat or transient: `beat_frames = round(n * (60 / BPM) * fps)` (at 138 BPM and 30 fps, 1 beat is 13.04 frames, 1 bar is 52.17).
- Re-encode cuts with `ffmpeg` instead of stream-copying (`-c copy`); keyframe-only boundaries round away sub-second rhythm.
- Group short takes into ~5s continuous clips and cut inside them rather than generating one clip per 0.8s shot.
- When re-cutting existing footage, detect real shot boundaries and take every Nth shot; contiguous slices reassemble the original and hide cuts.
- Sample shot lengths from the reference's full distribution rather than its mean so the edit keeps natural rhythm variance.
- Never repeat source clips when uniqueness is required, and crop out screen-recorded UI using temporal median Sobel energy, not variance.
## Grade, clean, and composite locally
- Use anchored tone rather than full histogram CDF matching when a clip's black share differs from the reference, and process ~6 frames per batch to avoid OOM.
- Bake LUTs from per-pixel RGB math (offset chroma transfer, not affine) and convert `Lab` to linear sRGB manually because `cv2.cvtColor` clamps out-of-gamut values.
- Lift overlay plates by top ~3% percentile energy (`p99.5 / median`), rejecting plates covering >22% of the frame; tighten to alpha bounds and vary placement/scale/rotation per shot.
- Composite with `ffmpeg`. Fill the frame instead of adding bars: 16:9 to 9:16 is `crop=ih*9/16:ih,scale=1080:1920`; 9:16 to 16:9 is `scale=1920:-2,crop=1920:1080`.
- Render 3D props locally in Blender (Standard view transform, no AgX/Filmic, transparent film, key + rim light) and export an editable FCPXML 1.9 or CMX3600 EDL alongside the MP4.
## Check before done
- Verify `background` share (<`L* 10`), median per-zone `chroma_mae`, `contrast`, empty interior `L*` histogram bins (banding), and detected `cadence` against the reference.
- Confirm OpenCV `Lab` dtypes match (`float32` uses `L*` 0–100; `uint8` uses 0–255 and +128 bias) and reject booleans, NaNs, negative starts, or non-positive durations.
- Validate exported timelines: set project fps before importing into Resolve, confirm each offset equals the sum of prior durations, and never grade a shot twice.
- Check that no UI chrome, watermarks, or status bars remain in the final cropped frame.
- Copy a reference's rhythm and color, never its footage, music, logo or characters.
