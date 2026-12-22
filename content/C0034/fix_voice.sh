cd /Users/ayushman/Desktop/work/shorts-studio
for l in hi te; do
  .venv/bin/python -m pipeline produce C0034 --lang $l --steps voice || exit 1
  .venv/bin/python -m pipeline produce C0034 --lang $l --steps render || exit 1
  .venv/bin/python -m pipeline qa C0034 --lang $l
done
echo FIX_DONE
