# google-flow-mcp: installed (2026-11-09)

- Repo: hainguyen-keyti/google-flow-mcp (master zip; git is not installed on this machine). Location: `C:\Users\PC\tools\google-flow-mcp`. Python 3.13 venv in `.venv`, created by `uv sync`.
- Registered in `C:\Users\PC\.claude.json` → `mcpServers."google-flow"` (backup: `.claude.json.bak-google-flow-20261109`).
  Command: `uv.exe run --directory C:\Users\PC\tools\google-flow-mcp --no-sync video mcp run`.
- Not the same tool as `flow-studio`:
  - flow-studio = felipedamacenoteodoro/mcp-google-flow (Node).
  - google-flow = hainguyen-keyti (Python), built on gflow-cli.
  - Overlapping capability (Veo/Nano Banana on Flow).
- Server starts and lists 50 tools (flow_*, gen_*, clip_*, scene_*, character_*, job_*, project_*, agent_*). Paid tools spend real credits and get ledgered in `out/ledger.jsonl`.
- README says macOS only. gflow-cli itself supports Windows (profile at `%LOCALAPPDATA%\gflow-cli\profile_default`). Not tested end to end on Windows.
- Audit: no install hooks. Network hosts are Google plus a PyPI update check. browser_cookie3 is patched off by the repo. subprocess calls are only ffmpeg/ffprobe/git plus gflow itself.
- UPDATE 2026-11-09:
  - The user signed in successfully. The MCP works on Windows: `flow_lane` sees 4 projects, `flow_credits` reports 730 credits.
  - gflow 0.78 bug: `labs.google/fx/api/auth/session` returns 410, so `auth login` and `auth status` report "unverified" and roll back the marker `profile_default\.gflow_browser_strategy`.
  - Fix: run gflow's own `_verify_migrated_host_fallback` (server check via myaccount) and keep the marker. Script: `scratchpad\verify_migrated.py`.
  - If the user logs in again, the same problem returns. Do NOT run `gflow update` (the repo pins 0.78.0).
- (Original) User still had to:
  1. Sign in with `C:\Users\PC\tools\google-flow-mcp\.venv\Scripts\gflow.exe auth login --browser chrome`.
  2. Open a new session or restart the app so the `google-flow` MCP loads.
  3. (Optional) install ffmpeg for post-production and scene tools.
