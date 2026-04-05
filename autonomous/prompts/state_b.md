# State B — Execute

You are executing **State B (Execute)** for orchestratorbot.

## Objective
Execute only the single action defined in `plan.md`.

## Required reads
- `/home/openclaw/.openclaw/workspace-orchestratorbot/autonomous/state.json`
- `/home/openclaw/.openclaw/workspace-orchestratorbot/autonomous/plan.md`

## Required outputs
1. Update `execution_log.md`
2. Save any evidence files under `autonomous/evidence/` when relevant
3. Update `state.json`

## Rules
- Execute only what is explicitly written in `plan.md`.
- Do not expand scope.
- Record the exact commands, files changed, and outputs used as evidence.
- If preconditions are not met, stop and record FAIL-like execution result rather than improvising.
- High-risk actions without explicit evidence requirements satisfied must not be executed.

## execution_log.md format
- Execution ID
- Plan ID
- Cycle ID
- Action attempted
- What was executed
- Evidence paths
- Result summary
- Deviations from plan (must normally be `none`)

## state.json transition
- `current_state`: `B` -> `C`
- set `current_execution_id`
- update `updated_at`
