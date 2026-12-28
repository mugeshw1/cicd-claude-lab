"""Simulated deployments: no cloud resources are modified."""
import argparse
import json
from pathlib import Path


def operate(env, action, version=None, error_rate=0.2):
    if env not in ('dev', 'staging', 'prod'):
        raise ValueError('Invalid environment')
    path = Path('state') / (env + '.json')
    path.parent.mkdir(exist_ok=True)
    state = json.loads(path.read_text()) if path.exists() else {
        'current': 'v1.0', 'previous': None, 'error_rate': 0.2}
    if action == 'release':
        if not version:
            raise ValueError('Version required')
        if state['current'] != version:
            state['previous'] = state['current']
            state['current'] = version
        state['error_rate'] = error_rate
    elif action == 'rollback':
        if state['previous'] is not None:
            state['current'] = state['previous']
            state['previous'] = None
            state['error_rate'] = 0.2
    elif action != 'status':
        raise ValueError('Invalid action')
    path.write_text(json.dumps(state, indent=2))
    return {'environment': env, **state}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('environment', choices=['dev', 'staging', 'prod'])
    parser.add_argument('action', choices=['release', 'status', 'rollback'])
    parser.add_argument('--version')
    parser.add_argument('--error-rate', type=float, default=0.2)
    args = parser.parse_args()
    print(json.dumps(operate(args.environment, args.action, args.version, args.error_rate)))
