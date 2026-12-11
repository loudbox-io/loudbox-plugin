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
Install the Loudbox plugin for me from https://github.com/loudbox-io/loudbox-plugin.

1. Work out whether you are Claude Code or Codex, and run the commands yourself:
   - Claude Code:
     claude plugin marketplace add loudbox-io/loudbox-plugin
     claude plugin install loudbox@loudbox
   - Codex:
     codex plugin marketplace add loudbox-io/loudbox-plugin
     codex plugin add loudbox@loudbox
     codex mcp login loudbox
     (the login opens a browser: tell me to sign in to Loudbox and choose my workspaces)
2. Tell me in one line what comes next:
   - Claude Code: restart Claude Code, then type /mcp, choose loudbox, then Authenticate, and sign in to Loudbox.
   - Codex: restart Codex.
3. After the restart, when I write "check Loudbox", call list_loudbox_workspaces and show me my workspaces.
```

## Or install it yourself

Claude Code:

```bash
claude plugin marketplace add loudbox-io/loudbox-plugin
claude plugin install loudbox@loudbox
```

Then restart Claude Code, type `/mcp`, choose loudbox, then Authenticate.

Codex:

```bash
codex plugin marketplace add loudbox-io/loudbox-plugin
codex plugin add loudbox@loudbox
codex mcp login loudbox
```

Then restart Codex.

A plugin installed from the command line reaches the agent only after a restart.

## Which model

Your agent's model makes the creatives. Loudbox runs the tools. Use Claude Opus at xhigh, or GPT-6 Sol or GPT-6
Astra at Extra High reasoning. Lighter models and lower reasoning give visibly weaker work.

## Updating

- Claude Code: `claude plugin marketplace update loudbox`
- Codex: `codex plugin marketplace upgrade loudbox`
