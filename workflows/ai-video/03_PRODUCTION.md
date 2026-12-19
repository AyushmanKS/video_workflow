# Step 3: Production (after G1)

All heavy steps take `data/heavy.lock`, run as **one background command**, and report to Telegram. Never poll them from the chat.

## 1. Character sheets
For each character, generate one full-body front view and one 3/4 view with Z-Image Turbo. Use the same studio command and settings as the Ramayana images (`models/z-image-turbo-4bit`, 576×1024). Use the style's `look.prompt_suffix` and positive-only prompts. Save them to `content/<ID>/chars/`. Have the reviewer check the sheets against the storyboard's character lock.

## 2. Keyframes
- One keyframe per beat or shot. A tier-B keyframe is the clip's first frame. Save to `content/<ID>/keys/NN.png`.
- Every prompt gets the full character description (identical text every time), the style suffix and the framing.
- Use FLUX.2 klein edits (already cached, `mflux-community/flux2-klein-4b-mflux-q8`) to fix stray figures or faces, as on Ramayana.
- Review: `pipeline sheet content/<ID>/keys/*.png --out content/<ID>/keys_sheet.jpg`, then the reviewer reads it.

## 3. Motion clips (tier B, LTX-2.3)
The command for one clip is in [LTX_SETUP.md](LTX_SETUP.md):
- 576×1024, 97 frames at 24 fps (4 s);
- `--distilled --low-ram --no-audio`;
- `LTX2_SPLIT_TEXT_ENCODE=1`.

The motion prompt describes **only the motion** and the camera ("Arjuna draws the bow fully, string trembling, camera pushes in slowly, embers drift"). Keep the look in the keyframe.

Write all clips into `content/<ID>/clips/NN.mp4` in one queued background job. Do one smoke clip first. Each clip takes about 12–22 min; quit other apps.

QA each clip with `data/anim_lab/bin/tstats.py` (frame-difference spikes) and a 6-frame sheet. If a clip drifts, change the seed and re-run only that clip.

## 4. Edit (tool to build: `pipeline aivideo <ID>`)
- Input: `content/<ID>/edit.json`. It lists shots in order, each with a source (`clips/NN.mp4` plus in/out points, or `keys/NN.png` plus a camera move), a duration, a transition and effects.
- Cuts land on the score's beat grid, using the style's `rhythm`.
- Upscale 576×1024 to 1080×1920. Use Lanczos, or the Real-ESRGAN tool in `data/anim_lab/tools/esrgan` for hero shots.
- Effects: white ink impact frames (edge detect, inverted, 2–4 frames), fire-fill flashes, dust and cloth wipes, embers and sparks as particle layers, zoom punches.
- Language variants: the same edit, plus a 1.2 s title card per language. Use the Kohinoor or ITF Devanagari font for hi and Telugu Sangam MN for te.

## 5. Sound (synthesised in code; no downloaded music)
- **Score:** taiko and dhol patterns at the style's BPM, low brass stabs, a tanpura drone, and risers into impacts. Build it like `chalk.music()`, which synthesises its tanpura in numpy.
- **SFX:** whoosh, impact boom, fire roar, energy hum, debris, placed from `edit.json`.
- **Mix:** two-pass loudnorm to −14 LUFS (the `audio-mix` skill).

## 6. Render and QA
- Output `content/<ID>/<lang>/<ID>-<lang>.mp4`: 1080×1920, 24 fps, H.264 with VideoToolbox.
- Make a contact sheet (`pipeline contact`, or `pipeline sheet` on extracted frames), then a reviewer pass. Check duration, loudness and black frames.
- G2: the owner watches the mp4s in Finder and approves in chat, then records `gate:final` in their terminal.
