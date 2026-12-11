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
Install the Loudbox plugin for me from https://github.com/loudbox-io/loudbox-plugin and sign me in.
Do every step yourself; I only sign in to Loudbox in the browser.

1. Work out whether you are Claude Code, the Codex app or the Codex CLI. Tell me in one line that the Loudbox
   sign-in opens in my browser, then run the commands yourself; the sign-in waits until I finish:
   - Claude Code:
     claude plugin marketplace add loudbox-io/loudbox-plugin
     claude plugin install loudbox@loudbox
     then call the mcp__plugin_loudbox_loudbox__authenticate tool if you have it and give me its link;
     otherwise: script -q /dev/null claude mcp login plugin:loudbox:loudbox
   - Codex app (macOS):
     CODEX="${CODEX_APP_RUNTIME_CLI_PATH:-/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex}"
     "$CODEX" plugin marketplace add loudbox-io/loudbox-plugin
     "$CODEX" plugin add loudbox@loudbox
     "$CODEX" -c features.secret_auth_storage=true mcp login loudbox
   - Codex CLI:
     codex plugin marketplace add loudbox-io/loudbox-plugin
     codex plugin add loudbox@loudbox
     codex mcp login loudbox
2. Then call list_loudbox_workspaces and show me my workspaces. If the Loudbox tools are not there yet, ask me
   once to restart (Claude Code, Codex CLI) or open a new chat (Codex app).
```

More: https://loudbox.io/start

## Or install it yourself

Claude Code:

```bash
claude plugin marketplace add loudbox-io/loudbox-plugin
claude plugin install loudbox@loudbox
```

Then restart Claude Code, type `/mcp`, choose loudbox, then Authenticate (or run
`claude mcp login plugin:loudbox:loudbox` in a terminal).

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
