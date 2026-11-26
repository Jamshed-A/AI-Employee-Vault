# Skill: Write Report

## When to Use
When a file in /Needs_Action asks for a report, or when Atlas needs to
turn completed work into a written report for the owner.

## Steps
1. Read the task file and any source files it refers to
2. Read the Company_Handbook.md for rules
3. Gather the facts: what was done, when, and what the result was
4. Write the report with:
   - **Title:** what the report is about
   - **Summary:** 2-3 sentences, the main outcome
   - **Details:** the key facts, in short bullets
   - **Next Steps:** anything still open, or "None"
5. Save the report as /Done/REPORT_[taskname]_[YYYYMMDD].md
   (never overwrite the original task file)
6. Move the original task file to /Done
7. Move the plan file to /Done
8. Update Dashboard.md
9. Log the action in /Logs/[today].md

## Output Format
```markdown
# Report: [Task Name]
Date: [YYYY-MM-DD]

## Summary
[2-3 sentences]

## Details
- [fact 1]
- [fact 2]

## Next Steps
- [ ] [open item, or "None"]
```

## Rules
- Only use facts from the task and source files — never invent numbers
- If a fact is missing, write "Not provided" instead of guessing
- If the report involves payments, sends or deletes,
  move the task to /Pending_Approval and STOP
