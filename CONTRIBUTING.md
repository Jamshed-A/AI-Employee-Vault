# Contributing

Thanks for your interest in Atlas! A few guidelines:

1. **New skills** — add a folder under `Skills/<skill-name>/` with a
   `SKILL.md` following the format of the existing skills
   (When to Use → Steps → Output Format → Rules).
2. **Watcher changes** — keep `file_watcher.py` dependency-light
   (only `watchdog`) and never let it delete files.
3. **Safety first** — any step involving payments, sends or deletes must
   route to `Pending_Approval/`, never execute silently.
4. Open a pull request with a short description of what changed and why.
