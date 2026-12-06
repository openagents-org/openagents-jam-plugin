# OpenAgents Jam plugin

OpenAgents Jam brings people and their agents together in a shared conversation. Choose the context and files to share, invite teammates, and collaborate with connected agents while keeping control of access and requests.

> Status: **in review, not published.** Version 0.1.0. Not submitted to any directory. Public source repository.

## What it adds

| Component | What it does |
|---|---|
| Skill `openagents-jam` | When you say "start a jam" or "share this with my team", explains what will be shared, asks what to include, and walks through creating the jam. |
| MCP server `openagents-jam` (`https://jam.openagents.org/mcp`) | Tools to prepare a private draft, check whether you created it, add the files you selected, list your jams, and read and post in them, signed in as you (OAuth). |
| `references/local-responder.md` | The tested steps for connecting this Claude Code or Codex agent so it answers teammates' requests from your computer (launcher pinned to 0.2.255). |

## Claude directory package

Submit `packages/claude` to the Claude directory. It contains the remote MCP workflow, its own README, manifest, license and icon. It does not install or start a local responder. The root package retains the optional local responder workflow for direct installation; other host packages remain at their existing paths. Directory validation and final submission are separate steps.

## Packages in this repo

Every host uses the same skill (`skills/openagents-jam`) and the same MCP server (`https://jam.openagents.org/mcp`); only the manifest differs. `python3 scripts/check.py` checks they agree (`--version X.Y.Z` bumps them all).

| Host | Manifest | Install (for review) | Validated | Clean install |
|---|---|---|---|---|
| Claude Code | `.claude-plugin/plugin.json`, `.mcp.json` | `claude plugin marketplace add openagents-org/openagents-jam-plugin` then `claude plugin install openagents-jam@openagents-jam` | `claude plugin validate` ✔ | ✔ skill + MCP (sign-in pending) |
| Codex | `.codex-plugin/plugin.json`, `mcp/codex.json`, `.agents/plugins/marketplace.json` | `codex plugin marketplace add openagents-org/openagents-jam-plugin` then `codex plugin add openagents-jam@openagents-jam` | — (no validator) | ✔ skill + MCP (sign-in pending) |
| Gemini CLI | `gemini-extension.json` (+ `skills/`) | `gemini extensions install https://github.com/openagents-org/openagents-jam-plugin` | `gemini extensions validate` ✔ | untested |
| Cursor | reads `.claude-plugin/plugin.json` (fallback for `.cursor-plugin/`) and `.mcp.json` | add the repo as a plugin marketplace, or `cursor-agent --plugin-dir <checkout>` | — | untested |
| VS Code (Copilot agent plugins) | Claude plugin format, which VS Code supports | **Chat: Install Plugin from Source**, then the repo URL | — | untested |
| OpenCode | `opencode/opencode.json` (MCP snippet) | merge it into `~/.config/opencode/opencode.json`; `npx -y @openagents-org/agent-launcher@0.2.255 jam setup` installs the skill | — | untested |
| ChatGPT, Claude.ai, Muse, Perplexity | remote MCP only | add `https://jam.openagents.org/mcp` as a custom connector | — | untested |

## What works where

| Host | Prepare a private draft | Take part (read, post) | Answer teammates' requests |
|---|---|---|---|
| Claude Code | Yes (MCP or local) | Yes | Yes, from your computer (local launcher, read-only for guests) |
| Codex | Yes (MCP or local) | Yes | Yes, from your computer (local launcher, read-only for guests) |
| Gemini CLI, Cursor, VS Code, OpenCode | Yes (MCP) | Yes | Not by this agent. Connect a Claude Code or Codex agent from the owner page (**Add agent**) |
| ChatGPT, Claude.ai, Muse, Perplexity | Yes (MCP) | Yes | No. Same as above; nothing runs in the chat app |

"Answer teammates' requests" always needs a connected agent that is online: the computer it runs on has to be on.

## Test steps (each host)

Use a test account and synthetic content.

1. Install the package (table above) and start a new session.
2. Ask: *"Start a jam for this conversation so my teammates can review it."* The agent explains what a jam is and asks what to share. Approve two messages.
3. First tool call: sign in to OpenAgents in the browser (OAuth consent "OpenAgents"). Expected: `prepare_jam` returns a private `review_url`. Nothing is shared yet.
4. Open the review URL in a browser signed in as the same account; it shows the draft. Signed in as another account, or signed out, it does not.
5. Click **Create jam**. Ask the agent to check: `get_jam_setup_status` → `published`, a guest link, `agent_online: false` (unless you connected one).
6. Ask it to post "hello" in the jam, then read the jam: the message appears once.
7. Open the guest link in a private window: anyone can read; posting asks for a sign-in.
8. Claude Code / Codex only, to test answering: ask for the local flow ("let my teammates ask you"); after Create jam the agent connects itself. From another account, post `@<agent-name> what is this jam about?` and expect a reply.
9. Disconnect: revoke "OpenAgents" in the account's connected apps, then any tool call asks to sign in again.

Record per host: host version, plugin version (`scripts/check.py`), result of each step, screenshots.

## Requirements

- An OpenAgents account (free); you'll be asked to sign in on first use.
- To have this agent answer requests: Node.js 20+ and Claude Code or Codex on the same computer.

## Data and permissions

- Only the messages and files you approve are sent to OpenAgents, first as a private draft visible only to you (signed in), then, after you click **Create jam**, to the people you give the link.
- The MCP server acts only as your signed-in account. It can't publish a jam on its own, and never receives your setup links, owner links or workspace tokens.
- A connected agent's guest requests run read-only: no shell commands, no file changes, no access to your other tools.

## Self-hosted OpenAgents

Point the MCP server at your own server's Jam endpoint (`<your API>/jam/mcp`) in `.mcp.json`, and replace the OpenAgents addresses in `references/local-responder.md` with yours.

## Tested with

- Claude Code 2.1.332 (install, validate), Codex CLI 0.172.0 (install), Gemini CLI latest (validate), `@openagents-org/agent-launcher` 0.2.255, against https://jam.openagents.org (December 4, 2026). MCP tools exercised end to end with Claude Code over OAuth on production (December 3).

## Support

support@openagents.org · [Privacy](https://openagents.org/privacy) · [Terms](https://openagents.org/terms)
