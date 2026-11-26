# Atlas — AI Employee Vault

> An Obsidian vault where an AI employee named **Atlas** picks up your files,
> plans the work, does it, and files everything away — with a human in control
> of every sensitive step.

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![Obsidian](https://img.shields.io/badge/obsidian-vault-7c3aed)
![License](https://img.shields.io/badge/license-MIT-green)

## What is this?

Atlas is a small, practical system for delegating repetitive office work to AI:

1. **You drop a file into `Inbox/`.**
2. A Python watcher moves it to `Needs_Action/` with a timestamp and a
   metadata note.
3. **Atlas reads the task, writes a plan in `Plans/`, and executes it** —
   using a matching skill from `Skills/` when one exists.
4. Finished work lands in `Done/`, the **Dashboard** is updated, and every
   action is written to a daily log in `Logs/`.
5. Anything sensitive — payments, deletes, sends — or anything Atlas is
   unsure about goes to `Pending_Approval/` and **Atlas stops and waits
   for you**. After your review it moves to `Approved/` or `Rejected/`.

No file is ever deleted. Every action is logged. Nothing sensitive happens
without human approval.

## How it works

```text
Inbox/  ──watcher──▶  Needs_Action/  ──plan──▶  Plans/
                                              │
                                              ▼
                                    Atlas executes (Skills/)
                                              │
                        ┌─────────────────────┴─────────────────────┐
                        ▼                                             ▼
                     Done/                                  Pending_Approval/
              (+ Dashboard + Log)                          (waits for a human)
                                                      Approved / Rejected
```

## Folder structure

| Folder | Purpose |
| ------ | ------- |
| `Inbox/` | Drop new files here |
| `Needs_Action/` | Tasks waiting to be done |
| `Plans/` | One plan per task, written before acting |
| `Done/` | Finished tasks and their plans |
| `Pending_Approval/` | Tasks waiting for human approval |
| `Approved/` | Tasks the human approved — Atlas proceeds |
| `Rejected/` | Tasks the human rejected — Atlas stops |
| `Logs/` | One log file per day |
| `Skills/` | Step-by-step instructions Atlas follows |

## Skills

| Skill | When Atlas uses it |
| ----- | ------------------ |
| `process-task` | Any new task file in `Needs_Action/` |
| `summarize-file` | A file that needs summarizing |
| `write-report` | A file that needs a written report |

Each skill lives in `Skills/<name>/SKILL.md`. Add your own by copying the
format — Atlas picks up any skill placed there.

## Quick start

**Requirements:** Python 3.9+ and [Obsidian](https://obsidian.md).

```bash
# 1. Clone and enter the vault
git clone https://github.com/Jamshed-A/AI-Employee-Vault.git
cd AI-Employee-Vault

# 2. Install the watcher dependency
pip install -r requirements.txt

# 3. Start the file watcher (keep it running)
python file_watcher.py
```

Then open this folder as a vault in Obsidian.

## Giving Atlas work

1. Drop a file into `Inbox/` — the watcher moves it to `Needs_Action/`
   automatically.
2. Run Atlas (Muse / Claude) with `CLAUDE.md` as its instructions and let
   it work through `Needs_Action/`.
3. Check `Dashboard.md` for status and `Done/` for results.

Try it: drop a text file in `Inbox/` saying
`Summarize this: Our company had a great Q1 with $10,000 revenue.`

## Rules Atlas follows

See [`Company_Handbook.md`](Company_Handbook.md). In short:

- Never delete files — only move them
- Always update `Dashboard.md` and log every action
- Never send a message, payment, or delete anything without human approval
- If unsure, move the task to `Pending_Approval/`

## Roadmap

- [ ] Email intake — tasks straight from an inbox
- [ ] More skills (spreadsheet summaries, meeting notes)
- [ ] Weekly digest report in `Logs/`

## Author

**Jamshaid Ali** — Branch Manager, Web Developer & AI Tools Specialist,
Karachi, Pakistan. GitHub: [@Jamshed-A](https://github.com/Jamshed-A)

## License

MIT — see [LICENSE](LICENSE).
