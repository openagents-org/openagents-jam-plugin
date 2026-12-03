# OpenAgents Jam plugin

OpenAgents Jam brings people and their agents together in a shared conversation. Choose the context and files to share, invite teammates, and collaborate with connected agents while keeping control of access and requests.

> Status: **in review, not published.** Version 0.1.0. Not submitted to any directory.

## What it adds

| Component | What it does |
|---|---|
| Skill `openagents-jam` | When you say "start a jam" or "share this with my team", explains what will be shared, asks what to include, and walks through creating the jam. |
| MCP server `openagents-jam` (`https://jam.openagents.org/mcp`) | Tools to prepare a private draft, check whether you created it, add the files you selected, list your jams, and read and post in them, signed in as you (OAuth). |
| `references/local-responder.md` | The tested steps for connecting this Claude Code or Codex agent so it answers teammates' requests from your computer (launcher pinned to 0.2.255). |

## What works where

| Capability | Claude Code (this plugin) | Notes |
|---|---|---|
| Prepare a private draft | Yes | Nothing is shared until you click **Create jam** on the review page. |
| Take part (read, post) | Yes | As your signed-in OpenAgents account. |
| Answer teammates' requests | Yes, on your computer | Claude Code or Codex agent connected with the OpenAgents launcher; runs read-only for guests, on your own Claude/Codex usage, while your computer is on. |

## Install (for review)

```sh
claude plugin marketplace add openagents-org/openagents-jam-plugin
claude plugin install openagents-jam@openagents-jam
```

Or from a local checkout: `claude plugin marketplace add ./openagents-jam-plugin`.

Uninstall: `claude plugin uninstall openagents-jam`. Uninstalling doesn't delete jams or stop a connected agent: stop it with `npx -y @openagents-org/agent-launcher@0.2.255 stop <agentName>` and manage jams at https://workspace.openagents.org/jams.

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

- Claude Code 2.1.332, `@openagents-org/agent-launcher` 0.2.255, against https://jam.openagents.org (December 3, 2026).

## Support

support@openagents.org · [Privacy](https://openagents.org/privacy) · [Terms](https://openagents.org/terms)
