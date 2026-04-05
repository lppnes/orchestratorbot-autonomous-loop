#!/usr/bin/env python3
import json
import subprocess
import sys
import time
from pathlib import Path

BASE = Path('/home/openclaw/.openclaw/workspace-orchestratorbot/autonomous')
STATE_PATH = BASE / 'state.json'
CRON_JOBS_PATH = BASE / 'cron_jobs.json'
RUN_CYCLE_PATH = BASE / 'run_cycle.py'
STATE_TO_KEY = {'A': 'state_a', 'B': 'state_b', 'C': 'state_c'}
TERMINAL_ACTIONS = {'finished'}
TERMINAL_STATUS = {'ok', 'error', 'failed', 'timeout', 'cancelled'}


def load_json(path: Path) -> dict:
    with path.open() as f:
        return json.load(f)


def run_cmd(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True)


def parse_json_output(text: str) -> dict:
    start = text.find('{')
    if start == -1:
        raise ValueError(f'No JSON object found in output: {text[:500]}')
    return json.loads(text[start:])


def current_job_for_state(state_value: str, jobs: dict) -> dict:
    return jobs[STATE_TO_KEY[state_value]]


def wait_for_specific_cron_run(job_id: str, run_id: str, timeout_seconds: int = 1800, poll_seconds: int = 5) -> dict:
    deadline = time.time() + timeout_seconds
    while time.time() < deadline:
        proc = run_cmd(['openclaw', 'cron', 'runs', '--id', job_id, '--limit', '50'])
        if proc.returncode != 0:
            raise RuntimeError(proc.stderr or proc.stdout)
        payload = parse_json_output(proc.stdout)
        for entry in payload.get('entries', []):
            session_key = entry.get('sessionKey', '')
            if run_id in session_key or run_id == entry.get('runId'):
                action = entry.get('action')
                status = entry.get('status')
                if action in TERMINAL_ACTIONS or status in TERMINAL_STATUS:
                    return entry
        time.sleep(poll_seconds)
    raise TimeoutError(f'cron run did not complete in time for job {job_id}, run {run_id}')


def main() -> int:
    jobs = load_json(CRON_JOBS_PATH)
    iteration = 0

    while True:
        state_before = load_json(STATE_PATH)
        current_state = state_before.get('current_state', 'A')
        job = current_job_for_state(current_state, jobs)
        job_id = job['job_id']

        run_proc = run_cmd(['python3', str(RUN_CYCLE_PATH)])
        if run_proc.returncode != 0:
            print(json.dumps({
                'ok': False,
                'stage': 'run_cycle',
                'state': current_state,
                'stdout': run_proc.stdout[-4000:],
                'stderr': run_proc.stderr[-4000:],
            }, ensure_ascii=False, indent=2))
            return run_proc.returncode

        run_payload = parse_json_output(run_proc.stdout)
        run_id = run_payload.get('stdout', '')
        enqueued = parse_json_output(run_id) if run_id.strip().startswith('{') else None
        if not enqueued or 'runId' not in enqueued:
            raise RuntimeError(f'Could not extract runId from run_cycle output: {run_payload}')
        latest = wait_for_specific_cron_run(job_id, enqueued['runId'])
        state_after = load_json(STATE_PATH)

        print(json.dumps({
            'ok': True,
            'iteration': iteration,
            'executed_state': current_state,
            'cron_run_id': enqueued['runId'],
            'latest_cron_run': latest,
            'state_after': {
                'cycle_id': state_after.get('cycle_id'),
                'current_state': state_after.get('current_state'),
                'last_result': state_after.get('last_result'),
                'updated_at': state_after.get('updated_at'),
            }
        }, ensure_ascii=False, indent=2))
        sys.stdout.flush()
        iteration += 1


if __name__ == '__main__':
    raise SystemExit(main())
