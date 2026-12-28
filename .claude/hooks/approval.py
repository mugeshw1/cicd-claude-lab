import json
import os
import sys

try:
    data = json.load(sys.stdin)
    approved = (data['tool_input'].get('ticket') == 'LAB-105'
                and os.environ.get('LAB_APPROVED') == 'yes')
except Exception:
    approved = False
print(json.dumps({'hookSpecificOutput': {
    'hookEventName': 'PreToolUse',
    'permissionDecision': 'allow' if approved else 'deny',
    'permissionDecisionReason': 'Lab approval verified' if approved else 'Lab approval missing'
}}))
