#!/usr/bin/env python3
import json
import subprocess
from pathlib import Path

BASE = Path('/home/openclaw/.openclaw/workspace-orchestratorbot/autonomous')
STATE_PATH = BASE / 'state.json'
CRON_JOBS_PATH = BASE / 'cron_jobs.json'
STATE_TO_KEY = {'A': 'state_a', 'B': 'state_b', 'C': 'state_c'}


def load_json(path: Path) -> dict:
    with path.open() as f:
        return json.load(f)


def main() -> int:
    state = load_json(STATE_PATH)
    jobs = load_json(CRON_JOBS_PATH)

    current = state.get('current_state', 'A')
    if current not in STATE_TO_KEY:
        raise SystemExit(f'Unknown current_state: {current}')

    job_key = STATE_TO_KEY[current]
    job = jobs[job_key]
    job_id = job['job_id']

    cmd = ['openclaw', 'cron', 'run', job_id, '--timeout', '7200000', '--expect-final']
    proc = subprocess.run(cmd, capture_output=True, text=True)

    print(json.dumps({
        'ok': proc.returncode == 0,
        'executed_state': current,
        'cron_job_id': job_id,
        'cron_job_name': job['name'],
        'returncode': proc.returncode,
        'stdout': proc.stdout[-4000:],
        'stderr': proc.stderr[-4000:],
    }, ensure_ascii=False, indent=2))
    return proc.returncode


if __name__ == '__main__':
    raise SystemExit(main())
