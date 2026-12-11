# Change maps

## AI-DLC repository
Rule: where all five lifecycle skills are installed, plan, build, review and qa follow them, the plan is the change
folder plan in the worktree, and the worker's rules carry the layer.
Lives in: `bin/lib/hwlib.py: AIDLC_SKILLS, USER_SKILLS, aidlc_skills` — detection; `bin/lib/hwemployee.py:
AIDLC_HAT_SKILLS, hat_skills, skill_path, skill_names` — skills per hat; `bin/hw: plan_place_problem,
session_plan_path, hat_kit` — plan place, `HW_PLAN`, the layer; `bin/hw: cmd_brief` and `templates/brief.md` —
the plan file and plan shape a new brief names; `bin/lib/hwdeny.py: own_plan` — the plan session's
writes; `bin/lib/hwlib.py: plan_session_writes` and `bin/lib/hwemployee.py: worktree_unchanged` — its finish;
`templates/aidlc-layer.md` — the overrides; `tests/_load.py` — tests see no installed skills.
Find all: `grep -rln "aidlc\|AIDLC\|HW_PLAN\|plan_session_writes\|USER_SKILLS" bin tests/_load.py; ls templates/aidlc-layer.md`
Checked by: `tests/test_hw_aidlc.py`

## Plan shape
Rule: a plan a build can follow; a Herdwright plan and an AI-DLC plan each have their own checks.
Lives in: `bin/lib/hwlib.py: plan_check_problems, aidlc_plan_problems, plan_lint` — the checks; `bin/hw-plan:
cmd_tick, main` — lint after a tick; `bin/hw: plan_shown` — what `bin/hw plan check` prints.
Find all: `grep -rn "plan_lint\|plan_check_problems\|is_aidlc_plan" bin`
Checked by: `tests/test_hw_plan.py`, `tests/test_hw_aidlc.py: PlanShapeTests`
