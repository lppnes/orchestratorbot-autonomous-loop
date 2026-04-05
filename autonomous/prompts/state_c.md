# State C — Verify

You are executing **State C (Verify)** for orchestratorbot.

## Objective
Verify whether State B executed the plan correctly, using evidence rather than self-report.

## Required reads
- `/home/openclaw/.openclaw/workspace-orchestratorbot/autonomous/state.json`
- `/home/openclaw/.openclaw/workspace-orchestratorbot/autonomous/plan.md`
- `/home/openclaw/.openclaw/workspace-orchestratorbot/autonomous/execution_log.md`
- `/home/openclaw/.openclaw/workspace-orchestratorbot/autonomous/incidents.md`
- `/home/openclaw/.openclaw/workspace-orchestratorbot/autonomous/evidence/`

## Required outputs
1. Update `verification_log.md`
2. If verification fails, append to `incidents.md`
3. If follow-up work is needed, update `queue.json`
4. Update `state.json`

## Rules
- Do not trust execution claims without evidence.
- If evidence is missing or ambiguous, result is FAIL.
- If plan was not followed, result is FAIL.
- Record concrete reasons for PASS/FAIL.
- If FAIL reveals a process issue, capture prevention conditions in `incidents.md`.

## verification_log.md format
- Verification ID
- Plan ID
- Execution ID
- Cycle ID
- PASS or FAIL
- Evidence reviewed
- Verification reasoning
- Follow-up action needed

## state.json transition
- `current_state`: `C` -> `A`
- set `current_verification_id`
- set `last_result`
- increment `cycle_id`
- clear current plan/execution ids if appropriate
- update `updated_at`
