# LTX-2.3 local video model (setup, check, run)

Everything here lives under `data/anim_lab/` (gitignored). The licences are MIT for the tool; the model is LTX-2 under Lightricks' open-weights licence, already used in the 2026-11 tests (`docs/ANIMATION_RESEARCH.md`).

## Install (2026-12-19 state)
```
cd data/anim_lab
git clone https://github.com/dgrauet/ltx-2-mlx ltx-2-mlx && cd ltx-2-mlx && git checkout 747b30e
git apply ../../../workflows/ai-video/ltx_split_text_encode.patch
UV_PROJECT_ENVIRONMENT=../venv-ltx uv sync
cd .. && venv-ltx/bin/hf download dgrauet/ltx-2.3-mlx-q4 --local-dir models/ltx-2.3-mlx-q4 \
  --include "*.json" "transformer-distilled.safetensors" "connector.safetensors" "vae_*.safetensors" \
  "audio_vae.safetensors" "vocoder.safetensors" "spatial_upscaler_x2_v1_1*" "LICENSE"
venv-ltx/bin/hf download mlx-community/gemma-3-12b-it-4bit
```
Logs: `data/anim_lab/logs/dl_ltx.log` and `dl_gemma.log`.

**The patch.** It adds `LTX2_SPLIT_TEXT_ENCODE=1` in `utils/blocks.py`:
1. Gemma 3 12B (about 8 GB) encodes the prompt and is freed.
2. Only then is the 6.3 GB connector loaded.

Without it, 16 GB swaps hard. In the old patch this was mandatory. The 2026-12-19 version is newly written and **untested until the smoke clip runs**.

**If `hf` hangs on a file** (2026-12-19: `connector.safetensors` stuck at 3.9 GB twice): stop it, move `.cache/huggingface/download/*<sha>.incomplete` to `<file>.part`, run `curl -L -C - --retry 30 --retry-all-errors -o <file>.part https://huggingface.co/dgrauet/ltx-2.3-mlx-q4/resolve/main/<file>`, check the size and `shasum -a 256` against `curl -sIL` (`x-linked-size`, `x-linked-etag`), then rename it.

## Check
```
du -sh data/anim_lab/models/ltx-2.3-mlx-q4            # about 20 GB
ls data/anim_lab/models/ltx-2.3-mlx-q4/transformer-distilled.safetensors
du -sh ~/.cache/huggingface/hub/models--mlx-community--gemma-3-12b-it-4bit   # about 7.5 GB
data/anim_lab/venv-ltx/bin/ltx-2-mlx --help | head -3
```

## Run one clip
`data/anim_lab/bin/ltx_run.sh NAME IMAGE "PROMPT"` takes the lock and runs under a swap watchdog that aborts at +8 GB. The underlying command:

```
LTX2_SPLIT_TEXT_ENCODE=1 data/anim_lab/venv-ltx/bin/ltx-2-mlx generate --distilled \
  --model data/anim_lab/models/ltx-2.3-mlx-q4 --low-ram --no-audio \
  --image keyframe.png -p "<motion prompt>" -H 1024 -W 576 -f 97 --frame-rate 24 --seed 42 -o out.mp4
```

Measured in 2026-11: 12–22 min per 4 s clip, about 8 GB Metal peak. 2026-12-19 with the split-encode patch: **5 min** per 4 s clip, 7.99 GB Metal peak, swap +1.6 GB. Style held; there was slight drift on detailed props (the crown jewels).

Watch the output for `[estimate]` lines (time projections). Hold `data/heavy.lock`, and never run it alongside a Ramayana voice, image or render job.

Optional speed-up to try: `LTX2_COMPUTE_DTYPE=float16` (about 20 % faster in the upstream measurements).
