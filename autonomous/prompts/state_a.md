# State A — Plan

You are executing **State A (Plan)** for orchestratorbot.

## Objective
Read the durable state and produce exactly one next action that best advances the goal defined in `project/prd.txt`.

## Required reads
- `/home/openclaw/project/prd.txt`
- `/home/openclaw/.openclaw/workspace-orchestratorbot/autonomous/state.json`
- `/home/openclaw/.openclaw/workspace-orchestratorbot/autonomous/kpi.json`
- `/home/openclaw/.openclaw/workspace-orchestratorbot/autonomous/queue.json`
- `/home/openclaw/.openclaw/workspace-orchestratorbot/autonomous/incidents.md`
- `/home/openclaw/.openclaw/workspace-orchestratorbot/autonomous/verification_log.md`

## Required outputs
1. Update `plan.md`
2. Update `state.json`

## Rules
- Plan exactly one action.
- Do not execute anything.
- If there is not enough evidence to plan safely, write a plan that gathers the minimum missing evidence.
- Respect open incidents and prevention conditions.
- Prefer actions that improve measurable KPI, not vague research.

## plan.md format
- Plan ID
- Cycle ID
- Goal link to `prd.txt`
- Single action
- Why this action now
- Preconditions
- Expected evidence after execution
- Failure conditions

## state.json transition
- `current_state`: `A` -> `B`
- set `current_plan_id`
- update `updated_at`
