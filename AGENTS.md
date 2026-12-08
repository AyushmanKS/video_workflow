# Instructions for AI assistants (Copilot, Codex, Claude and others)

This repository's rules live in `CLAUDE.md` and apply to every assistant, not only Claude. Read it first, then `PROJECT_CONTEXT.md`.

The most important rules:
- **Never publish, schedule or approve on the owner's behalf.** Approvals (`python -m pipeline approve …`) are the owner's, run by the owner. Publishing runs only through the pipeline (`publish-queue`, Instagram jobs), never through hand-written upload scripts.
- **Upload problems:** run `python -m pipeline doctor` first and follow `docs/RUNBOOK.md`. `python -m pipeline doctor --fix` repairs only what existing approvals allow. Do not edit `data/studio.db`, manifests, `publish.json` or LaunchAgent plists by hand to "fix" a publish.
- **Zero cost; no fabricated analytics; no code comments.**
- **Git:** never commit `secrets/`, `data/`, `models/`, `out/` or media files; scan staged files before each commit. After every completed task, commit and push all remaining changes (owner, 2026-12-08).
- **Heavy models:** never run two at once (`data/heavy.lock`).
- **Performance analytics** are a local PDF: `python -m pipeline performance` (see `.claude/skills/performance-report/SKILL.md`).
