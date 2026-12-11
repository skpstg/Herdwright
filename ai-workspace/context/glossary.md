# Glossary

| Term | Meaning | Code names | Where |
|---|---|---|---|
| hat | the role a worker session wears: plan, build, review, qa, analyst | `hat`, `HW_HAT` | `templates/hats/`, `bin/lib/hwemployee.py: hat_names` |
| brief | what a worker is told about its task, with its Plan section | `brief`, `brief_plan_file` | `templates/brief.md`, `bin/lib/hwlib.py` |
| plan file | the checklist a build follows and ticks | `sessions.plan`, `session_plan` | `bin/lib/hwlib.py` |
| AI-DLC repository | one where all five lifecycle skills are installed; its hats follow them | `aidlc_skills`, `AIDLC_HAT_SKILLS` | `bin/lib/hwlib.py`, `bin/lib/hwemployee.py` |
| change folder plan | an AI-DLC change's plan, `ai-workspace/changes/<change>/plan.md` in the worktree | `CHANGE_FOLDER_PLAN`, `HW_PLAN` | `bin/lib/hwlib.py`, `bin/lib/hwdeny.py: own_plan` |
| finish | the end of a hat session: checks the plan, records a verdict | `finish` | `bin/lib/hwemployee.py` |
| verdict | a review's or QA's result: `clean` or `blockers` | `VERDICTS` | `bin/lib/hwemployee.py` |
| core / profile | shared code on `main` / one user's data, never on `main` | `PROFILE_ENTRY`, `core_tree` | `bin/lib/hwlib.py` |
| left out (core sync) | paths the core sync never carries to `main` but that do not stop it: change folders; a commit is picked without them | `LEFT_OUT`, `is_left_out`, `strip_left_out` | `bin/hw-core-sync` |
