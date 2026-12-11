# Loudbox plugin for Claude Code and Codex

Loudbox in your coding agent's chat: sign in, set up your brand's workspace, connect Meta, build the brand book,
research competitors and make creatives. The plugin connects to `https://loudbox.io/api/mcp/user` and signs in with
your Loudbox account (OAuth). It holds no keys. You choose the workspaces and what the agent may do on the consent
page, and you can revoke the connection at any time at https://loudbox.io/mcp/connections.

What Loudbox is, how to connect it and the first steps: https://loudbox.io/start (or tell your agent "check out
loudbox.io/start").

## Install: paste this into the chat

Paste this into Claude Code or Codex:

```
Connect Loudbox for me. Do every step yourself; I only confirm the connection in the page you open.

- Claude (Claude Code, the Claude app): Loudbox is a connector of my Claude account.
  1. If you already have Loudbox connector tools (names starting with mcp__claude_ai_Loudbox__), skip to the end.
  2. In Claude Code, install the plugin for its skill:
     claude plugin marketplace add loudbox-io/loudbox-plugin
     claude plugin install loudbox@loudbox
  3. Tell me in one line that Claude's connector form opens with Loudbox filled in (I click Add, then Connect, and
     sign in), and open it: open "https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Loudbox&connectorUrl=https%3A%2F%2Floudbox.io%2Fapi%2Fmcp%2Fuser"
     (or give me the link). Then ask me to restart Claude Code (in the Claude app, a new chat): Claude Code reads
     the connectors only when it starts.
- Codex app (macOS) — tell me in one line that the Loudbox sign-in opens in my browser, then run:
     CODEX="${CODEX_APP_RUNTIME_CLI_PATH:-/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex}"
     "$CODEX" plugin marketplace add loudbox-io/loudbox-plugin
     "$CODEX" plugin add loudbox@loudbox
     "$CODEX" -c features.secret_auth_storage=true mcp login loudbox
  then ask me to open a new chat.
- Codex CLI — the same, with:
     codex plugin marketplace add loudbox-io/loudbox-plugin
     codex plugin add loudbox@loudbox
     codex mcp login loudbox
  then ask me to restart Codex.

Once connected, call list_loudbox_workspaces and show me my workspaces.
```

More: https://loudbox.io/start

## Or install it yourself

Claude Code:

```bash
claude plugin marketplace add loudbox-io/loudbox-plugin
claude plugin install loudbox@loudbox
```

The plugin brings the skill. The tools come from the Loudbox connector of your Claude account: add it from
https://claude.ai/customize/connectors?modal=add-custom-connector&connectorName=Loudbox&connectorUrl=https%3A%2F%2Floudbox.io%2Fapi%2Fmcp%2Fuser (Add, then Connect), then restart Claude Code: it reads the account's connectors only when it starts.

Codex:

```bash
codex plugin marketplace add loudbox-io/loudbox-plugin
codex plugin add loudbox@loudbox
codex mcp login loudbox
```

Then restart Codex. In the Codex app, sign in from Loudbox in its plugin settings instead of `codex mcp login`:
the app keeps its sign-ins where that command does not write.

A plugin installed from the command line reaches the agent only after a restart.

## Which model

Your agent's model makes the creatives. Loudbox runs the tools. Use Claude Opus at xhigh, or GPT-6 Sol or GPT-6
Astra at Extra High reasoning. Lighter models and lower reasoning give visibly weaker work.

## Updating

- Claude Code: `claude plugin marketplace update loudbox`
- Codex: `codex plugin marketplace upgrade loudbox`
