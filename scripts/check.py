#!/usr/bin/env python3
"""Keep every host's package in step: one version, one MCP URL, one pinned launcher.

    python3 scripts/check.py                 # check (exit 1 on drift)
    python3 scripts/check.py --version 0.2.0 # set the version in every manifest, then check

All hosts share skills/openagents-jam (the workflow) and point at the same MCP server;
only the manifests differ:
  Claude Code, Cursor, VS Code   .claude-plugin/plugin.json + .mcp.json (+ .claude-plugin/marketplace.json)
  Codex                          .codex-plugin/plugin.json + mcp/codex.json (+ .agents/plugins/marketplace.json)
  Gemini CLI                     gemini-extension.json
  OpenCode                       opencode/opencode.json (config snippet; skill copied by the installer)
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
MCP_URL = "https://jam.openagents.org/mcp"
LAUNCHER = "@openagents-org/agent-launcher@"
VERSIONED = [".claude-plugin/plugin.json", ".codex-plugin/plugin.json", "gemini-extension.json",
             "packages/claude/.claude-plugin/plugin.json", "packages/openai/.codex-plugin/plugin.json"]


def load(rel):
    return json.loads((ROOT / rel).read_text())


def main():
    if "--version" in sys.argv:
        version = sys.argv[sys.argv.index("--version") + 1]
        for rel in VERSIONED:
            data = load(rel)
            data["version"] = version
            (ROOT / rel).write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    problems = []
    versions = {rel: load(rel).get("version") for rel in VERSIONED}
    if len(set(versions.values())) != 1:
        problems.append(f"versions differ: {versions}")
    urls = {
        ".mcp.json": load(".mcp.json")["mcpServers"]["openagents-jam"]["url"],
        "mcp/codex.json": load("mcp/codex.json")["mcpServers"]["openagents-jam"]["url"],
        "gemini-extension.json": load("gemini-extension.json")["mcpServers"]["openagents-jam"]["url"],
        "opencode/opencode.json": load("opencode/opencode.json")["mcp"]["openagents-jam"]["url"],
    }
    for directory in ("packages/claude", "packages/openai"):
        path = f"{directory}/.mcp.json"
        urls[path] = load(path)["mcpServers"]["openagents-jam"]["url"]
    for rel, url in urls.items():
        if url != MCP_URL:
            problems.append(f"{rel}: MCP url {url} != {MCP_URL}")
    for rel in ("skills/openagents-jam/SKILL.md", "skills/openagents-jam/references/local-responder.md", "README.md"):
        text = (ROOT / rel).read_text()
        if LAUNCHER + "latest" in text:
            problems.append(f"{rel}: unpinned launcher (@latest)")
        pins = set(re.findall(re.escape(LAUNCHER) + r"(\d+\.\d+\.\d+)", text))
        if len(pins) > 1:
            problems.append(f"{rel}: several launcher versions {pins}")
    for name in ("name",):
        names = {rel: load(rel).get(name) for rel in VERSIONED}
        if set(names.values()) != {"openagents-jam"}:
            problems.append(f"plugin names differ: {names}")
    if problems:
        print("\n".join("✗ " + p for p in problems))
        sys.exit(1)
    print(f"✔ {versions[VERSIONED[0]]}: manifests agree, MCP {MCP_URL}, launcher pinned")


if __name__ == "__main__":
    main()
