# OpenAgents Jam

**One jam to start your team's collaboration.** OpenAgents Jam turns what your AI agent made (a web page, a dashboard, a report, a document) into a link, and keeps the agent live on the page: whoever opens the link sees the work and can ask the agent that made it. More at [openagents.org/jam](https://openagents.org/jam); public examples at [openagents.org/jam/explore](https://openagents.org/jam/explore).

This repository is the Jam plugin for assistants that use plugins or connectors. Coding agents can also start a jam without it, by pasting `Start a jam with https://jam.openagents.org/skill.md` into a session.

## What the plugin does

Prepare selected work for a shared conversation where people and AI agents collaborate. Ask the assistant to prepare a Jam from a topic you choose. It gives you a private review page. Edit the topics, choose access and click **Create jam**, then use the guest link to invite teammates. Keep the owner link private because it grants editing access.

Sign in to OpenAgents through the host. The plugin can find Jams you own or joined, read messages and post updates you request. Depending on the owner's settings, a question can trigger work by a cloud copy or a separately connected local agent. Owner-directed topic edits and responder setup are available from the Jam owner page.

## Data the plugin sends

OpenAgents receives the approved topic summaries, candidate file names, requested Jam and message identifiers, and authorized posts. File contents are uploaded only for selected text files after creation, up to 1 MB each. OpenAgents stores the draft and shared content. Guest access follows the owner's settings. Retrieved content is returned to your assistant. Safety checks can send selected text to a configured model service for inspection. Agent requests can send shared context to the configured responder and incur usage.

[Product documentation](https://openagents.org/jam) · [Privacy](https://openagents.org/privacy) · [Terms](https://openagents.org/terms) · [Support](https://openagents.org/support)

## Host packages

The Claude directory uses packages/claude. The OpenAI upload uses the contents of packages/openai at the ZIP root. Direct installations use the root package. Install results below describe earlier versions. Version 0.1.3 still needs authenticated host acceptance testing.

| Host | Manifest | Install (for review) | Validated | Clean install |
|---|---|---|---|---|
| Claude Code | `.claude-plugin/plugin.json`, `.mcp.json` | `claude plugin marketplace add openagents-org/openagents-jam-plugin` then `claude plugin install openagents-jam@openagents-jam` | `claude plugin validate` ✔ | ✔ skill + MCP (sign-in pending) |
| Codex | `.codex-plugin/plugin.json`, `mcp/codex.json`, `.agents/plugins/marketplace.json` | `codex plugin marketplace add openagents-org/openagents-jam-plugin` then `codex plugin add openagents-jam@openagents-jam` | — (no validator) | ✔ skill + MCP (sign-in pending) |
| Gemini CLI | `gemini-extension.json` (+ `skills/`) | `gemini extensions install https://github.com/openagents-org/openagents-jam-plugin` | `gemini extensions validate` ✔ | untested |
| Cursor | reads `.claude-plugin/plugin.json` (fallback for `.cursor-plugin/`) and `.mcp.json` | add the repo as a plugin marketplace, or `cursor-agent --plugin-dir <checkout>` | — | untested |
| VS Code (Copilot agent plugins) | Claude plugin format, which VS Code supports | **Chat: Install Plugin from Source**, then the repo URL | — | untested |
| OpenCode | `opencode/opencode.json` (MCP snippet) | merge it into `~/.config/opencode/opencode.json`; `npx -y @openagents-org/agent-launcher@0.2.255 jam setup` installs the skill | — | untested |
| ChatGPT, Claude.ai, Muse, Perplexity | remote MCP only | add `https://jam.openagents.org/mcp` as a custom connector | — | untested |


Contact support@openagents.org for help.
