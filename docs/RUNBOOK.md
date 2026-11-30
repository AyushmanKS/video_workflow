# Runbook: keeping uploads running without Claude

Written 2026-11-30 after the Nov 28–30 outage, when Claude's usage limit was reached and uploads failed with no one to fix them. Everything below works from Terminal or from the Telegram bot, with no AI assistant.

## What runs by itself
- **Upload queue** (`com.shortsstudio.queue`, restarts every minute): uploads every G3-approved YouTube Short ahead of its approved time, retries network errors (checking YouTube first so nothing is uploaded twice), and every 10 minutes runs the **publishing doctor** with automatic fixes.
- **Publishing doctor** (`python -m pipeline doctor`): compares every approved post from the last 4 days and upcoming with what is actually live. With `--fix` it repairs only what your approvals already allow:
  - installs a missing Instagram job at the approved time;
  - posts an Instagram Reel whose job failed, up to 24 hours late (never twice: it waits 45 minutes and checks that no post is running);
  - re-queues a YouTube upload that died on a network error;
  - confirms a "possible duplicate" YouTube upload, records it and closes it;
  - removes leftover jobs for posts that are already live or in a dropped language.
  It never invents a time. Anything that needs a new time is listed under "Needs you" and sent to Telegram.
- **Telegram alerts**: whenever the doctor's findings change, you get the report in Telegram.

## When something looks wrong
1. On your phone, send **/doctor** to the Telegram bot. It shows every approved post: ✅ live, 🕒 scheduled or queued, ⏳ posting, ⚠️ needs attention.
2. Send **/fix** to apply the automatic fixes now (the queue also does this every 10 minutes).
3. If a line says **missed: needs a new time**, approve a new time in Terminal:
   ```
   STUDIO_OWNER_APPROVED=<ID> python -m pipeline approve <ID> publish --platform instagram --langs <lang> --at 2026-12-01T21:15:00+05:30 --yes --channel terminal
   python -m pipeline doctor --fix
   ```
   For YouTube use `--platform youtube`; the queue uploads it before that time.
4. Check again with **/doctor** or `python -m pipeline doctor`.

## Keep the Mac able to post
- Instagram Reels post from this Mac. Keep it on, plugged in and online from 20:00 to 21:30 IST (Reels slots), and for a while before each YouTube time so uploads can finish.
- If the Mac was asleep, the jobs run when it wakes, and the doctor posts any Reel that is still within 24 hours.

## Useful commands
| Need | Command |
|---|---|
| Health of every approved post | `python -m pipeline doctor` (`--fix` to repair, `--notify` to send to Telegram) |
| YouTube upload queue | `python -m pipeline publish-queue list` |
| Instagram jobs on this Mac | `python -m pipeline ig-jobs` |
| One episode's gates and stages | `python -m pipeline status <ID>` |
| Services running? | `python -m pipeline service status` |
| Restart the queue (only when it is not uploading) | `python -m pipeline service restart queue --restart` |
| Performance report (PDF) | `python -m pipeline performance` |

## Rules for any assistant (Copilot, Claude, others)
The rules in `CLAUDE.md` apply to every assistant. In particular: never publish, schedule or approve on the owner's behalf; use `pipeline doctor` instead of hand-written publish scripts; never edit `data/studio.db` or manifests by hand to "fix" a publish; never commit `secrets/`, `data/`, `models/`, `out/` or media.
