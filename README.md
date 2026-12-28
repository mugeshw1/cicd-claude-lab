# CI/CD and Claude Code practice lab

Disposable Python repository. No AWS account, paid hosting or real deployment is required. Deployments are simulated in JSON files; GitHub-hosted jobs start fresh each time. The MCP exercise uses local stdio, not remote HTTP bearer authentication. Dummy tokens demonstrate the same environment scoping idea, not real secret security.

## 1. Traditional CI
Install Git and Python 3.12. Create an empty GitHub repository (no README). From this extracted directory in PowerShell:

```powershell
git init -b main
git add .
git commit -m "Initial lab"
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
git push -u origin main
```
Open Actions > CI validation. All checks should pass. Create a feature branch with `git switch -c fix-demo`, change `return price * quantity` to `return price + quantity` in app.py, commit and push with `git push -u origin fix-demo`. Open a PR targeting main. Observe failing tests. Fix the line, commit and push again; observe passing checks on the same PR.

In Settings > Branches or Rulesets, require a PR and the validate status check. Require one reviewer if a second account/collaborator is available; GitHub does not let authors approve their own PR. Disable bypass for the bot. Protect workflow/hook changes with review as well. Availability depends on repository visibility and plan; public disposable repositories have more free protection features. Never publish real company code or secrets. Merge the repaired PR.

## 2. Traditional CD
Settings > Environments: create development, staging, production. Restrict production to main; add required reviewers if available. For solo practice allow self-review of environment deployments (this is distinct from PR approval). Actions > Traditional CD lab > Run workflow, main, error_rate 0.2. Watch validate > dev > staging > prod. Approve production if configured. Repeat with error_rate 3: staging rolls back to v1.0 and production is skipped. Download staging-state artifact to see the JSON. Each run is independent; it starts at v1.0, not the last run's version. To automate on main after trying manually, add `push: {branches: [main]}` under `on` and change ERROR_RATE expression to `${{ inputs.error_rate || '0.2' }}`.

## 3. Claude non-interactive triage
Create an Anthropic Console API key with API credits and add repository Actions secret ANTHROPIC_API_KEY. Copy extras/claude-triage.yml into .github/workflows, commit via a PR and merge. Actions > Claude failure triage > Run workflow. The deliberate failing step makes the overall run red even if Claude successfully writes triage.md. Inspect logs/artifact. No write access to the repository is granted by this workflow. Model calls cost money.

## 4. Claude PR assistant
Install the official Claude GitHub App and configure repository access per https://github.com/anthropics/claude-code-action (or run /install-github-app in Claude Code). Copy extras/claude-mention.yml into .github/workflows and merge. Open a PR adding a comment to app.py. Post `@claude Add a test for zero quantity. Do not merge or modify workflow files.` Observe Actions and new commits or a proposed branch/PR, depending on action mode. Verify tests; human merges. App/token settings can affect follow-up workflow triggering; manually rerun or push a human commit if necessary. Do not grant bypass privileges. This workflow has repository write permissions: keep it in a disposable repo, limit collaborators, and review changes.

## 5. Local Claude MCP and hooks (PowerShell)
Install Claude Code: https://code.claude.com/docs/en/setup. Authenticate separately. In repo root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:DEPLOY_STAGING_TOKEN = 'lab-staging'
$env:LAB_ERROR_RATE = '3'
claude -p 'Use staging MCP release for v2.1, call status, roll back if error_rate exceeds 1, verify status' --mcp-config .mcp.json --strict-mcp-config --allowedTools 'mcp__deploy-staging__release,mcp__deploy-staging__status,mcp__deploy-staging__rollback' --permission-mode dontAsk --max-turns 10
Get-Content state/staging.json
```
Only staging should connect; dev and prod lack tokens. Approve trusted project MCP config if prompted during initial interactive setup. For production hook practice:

```powershell
$env:DEPLOY_PROD_TOKEN = 'lab-prod'
$env:LAB_APPROVED = 'no'
claude -p 'Attempt production release v2.1 with ticket LAB-105 using its MCP tool' --mcp-config .mcp.json --strict-mcp-config --allowedTools 'mcp__deploy-prod__status,mcp__deploy-prod__rollback' --permission-mode dontAsk --max-turns 5
$env:LAB_APPROVED = 'yes'
claude -p 'Release production v2.1 with ticket LAB-105 using its MCP tool' --mcp-config .mcp.json --strict-mcp-config --allowedTools 'mcp__deploy-prod__status,mcp__deploy-prod__rollback' --permission-mode dontAsk --max-turns 5
```
First should deny; second should permit if the project hook is active and no stronger rule blocks it. The server also checks the simulated approval. LAB_APPROVED is a teaching switch, not real human authorization. Run from project root. Inspect .claude/settings.json and .claude/hooks/approval.py. No production systems are involved.

## 6. Claude-driven CD on GitHub
In Settings > Environments > staging, add secret DEPLOY_STAGING_TOKEN = lab-staging (dummy). Copy extras/claude-staging.yml into .github/workflows and merge. Run Claude staging lab with 0.2 and 3. Review release notes, staging-state and independent verification step. No production deployment follows this workflow. Model execution is not deterministic; independent validation catches missed rollback. This job is manually triggered; to use main push add a push trigger and default ERROR_RATE and LAB_ERROR_RATE expressions to `${{ inputs.error_rate || '0.2' }}`.

## Limits
Local stdio MCP demonstrates discovery, tool identities, hooks and token scoping; it is not an HTTP bearer-token server. No real sandbox/network restriction, persistent infrastructure, immutable artifact promotion or external change-ticket system is configured. For real use, implement these independently. Do not treat the dummy token or LAB_APPROVED switch as actual security. The CI/CD YAML requires GitHub Actions access and Claude phases require API billing; live workflow execution is not verified here.
