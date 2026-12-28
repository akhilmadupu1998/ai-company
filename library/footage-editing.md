---
name: footage-editing
roles: video-producer
use-when: Editing recorded video: cuts, captions, sound, resizing
learned-from: affaan-m/ECC@2.2.3, heygen-com/hyperframes@83a24ae
updated: 2026-12-28
---

Set `U=~/ai-company/tools/use`. Always keep the original; write new files.
## Order
1. **Look:** length, size, sound. Note the best moments with times.
2. **Captions file:** `$U transcribe in.mp4 out.srt`. Fix names and numbers by hand. Reading it is also the fastest way to choose cuts.
3. **Remove silence:** `$U cut in.mp4 --margin 0.2s -o tight.mp4`
4. **Cut pieces:** `$U ffmpeg -ss 12 -to 20 -i in.mp4 -c:v libx264 -crf 18 -c:a aac a.mp4`. (`-c copy` is faster but only cuts at keyframes.)
5. **Join** files with matching settings: list `file 'a.mp4'` lines in `list.txt`, then `$U ffmpeg -f concat -safe 0 -i list.txt -c copy all.mp4`
6. **Vertical:** `$U ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" v.mp4`. Check nobody's face is cut off; shift the crop if so.
7. **Titles, captions, graphics:** a video editor, or a free HTML-to-video tool such as HyperFrames.
8. **Loudness:** `$U ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:v copy out.mp4`
## Captions
2 lines at most, 3-5 words each, large, outlined, clear of the app's buttons.
## Check
Watch frames at every cut. Find dead spots: silence over 2 s, nothing changing for 5 s, missing captions. Check picture and sound end together.
Keep originals, project and captions in one folder so it can be rebuilt.
## Also
- Lock the story and cut list from the transcript before any styling.
- Heavy footage: edit a small copy, then apply the cuts to the original.
- Listen to the exported file itself for gaps in the sound.
