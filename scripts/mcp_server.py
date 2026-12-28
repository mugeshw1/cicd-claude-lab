"""Local stdio MCP lab. No network or real deployment."""
import os
import sys
from mcp.server.fastmcp import FastMCP
from deploy import operate

env = sys.argv[1]
# Dummy tokens only: demonstrate server-side scope validation.
expected = {'dev': 'lab-dev', 'staging': 'lab-staging', 'prod': 'lab-prod'}[env]
if os.environ.get('LAB_TOKEN') != expected:
    raise SystemExit('Missing or incorrect environment token')
server = FastMCP('deploy-' + env)


@server.tool()
def release(version: str, ticket: str = '') -> dict:
    """Release a simulated version; production requires an approved ticket."""
    if env == 'prod' and (ticket != 'LAB-105' or os.environ.get('LAB_APPROVED') != 'yes'):
        raise ValueError('Production approval missing')
    return operate(env, 'release', version, float(os.environ.get('LAB_ERROR_RATE', '0.2')))


@server.tool()
def status() -> dict:
    """Return simulated error rate and live version."""
    return operate(env, 'status')


@server.tool()
def rollback() -> dict:
    """Restore previous simulated version."""
    return operate(env, 'rollback')


server.run()
