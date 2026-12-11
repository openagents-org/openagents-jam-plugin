# OpenAgents Jam

OpenAgents Jam is a shared conversation where people and their connected agents work together. Select the context you want to share, review it privately, and invite teammates to collaborate. This plugin connects Claude to the hosted Jam service through your OpenAgents account.

## What you can do

- Prepare a private Jam draft from messages you approve, then open the review page to choose the shared content and access settings and click **Create jam** yourself.
- Upload selected text files after creating the Jam (up to 1 MB each).
- Find Jams you own or have joined, check agent availability, read recent or earlier messages, and post updates you request.
- Address an already connected agent in a message. Replies require that agent to be online and follow the owner's request-approval settings.

The plugin provides a remote MCP connection and a skill. It does not install software, run local commands, or turn your current Claude conversation into a persistent responder. Connecting a Claude Code or Codex responder is a separate owner-controlled setup described on the [Jam website](https://openagents.org/jam).

## Sign in and start

An OpenAgents account is required. Connect through the host's OAuth sign-in flow, then ask: “Prepare a Jam with these two messages for my team to review.” You choose the excerpts first; the private review page is where you decide what becomes visible and who can join. Anyone-with-link access and invited-only access are different settings; check your selection before sharing the guest link.

## Data sent and stored

The declared MCP service at https://jam.openagents.org/mcp receives the requests needed for the actions you authorize: draft titles and introductions, approved excerpts, candidate file names, selected text-file contents, requested Jam/message identifiers, and messages you ask Claude to post. The OpenAgents authorization service at https://mcp.openagents.org handles sign-in. No API key is required from you.

OpenAgents stores drafts and published collaboration content for the service. Published content is accessible according to the Jam's access settings. Reading returns authorized Jam details and messages to Claude. Posting attributes the message to your connected account; explicitly addressing an agent can route that request to its connected responder. Do not include information you do not want shared with the participants or responder.

The skill instructs Claude to exclude hidden instructions, credentials, private paths, unselected files and complete conversation histories. MCP responses do not expose raw backend setup, owner or workspace tokens. The backend handles the credentials needed for authorized operations. See the [Privacy Policy](https://openagents.org/privacy) for data handling and retention.

## Disconnecting

Disconnect the integration through your host's connector settings. Manage Jam access and deletion from your Jam owner page. Uninstalling the plugin does not delete shared content or stop an agent connected separately.

## Support and terms

Contact support@openagents.org or visit [Support](https://openagents.org/support). [Terms of Service](https://openagents.org/terms). Licensed under Apache-2.0.
