# Tinsel, the gift-return elf

A returns-desk agent for the made-up shop Tinsel & Twig Toys, built with
`managed-deepagents` (LangSmith Managed Agents). It looks up orders, applies
the return policy, issues refunds, checks stock and lists open requests.
It runs with no Slack. Chat with it in the terminal or in LangSmith Studio.

## Run it (step by step)

You do not need Claude Code or any AI coding tool. You need a terminal, two
accounts and two API keys.

### 1. Prerequisites

- **Git**, to clone the project.
- **uv** (Python package manager). It installs the right Python for you.
  - Windows (PowerShell): `powershell -c "irm https://astral.sh/uv/install.ps1 | iex"`
  - macOS / Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
  - Then open a new terminal and check with `uv --version`.
- **A LangSmith API key**: sign up at https://smith.langchain.com, then
  Settings, then API Keys, then create a key.
- **An Anthropic API key**: https://console.anthropic.com, then API Keys.
  The agent uses a Claude model, and this is a paid API.

### 2. Get the code and install

```bash
git clone https://github.com/alumnx-ai-labs/tinsel-langsmith-agent.git tinsel
cd tinsel
uv sync
```

### 3. Add your keys

`.env` is not in the repo on purpose (it holds secrets), so create it from the
template:

```bash
# macOS / Linux / Git Bash
cp .env.example .env
# Windows PowerShell
copy .env.example .env
```

Open `.env` and fill in:

```
LANGSMITH_API_KEY=your-langsmith-key
ANTHROPIC_API_KEY=your-anthropic-key
```

### 4. Talk to the agent

Pick one. Run these from the project folder.

```bash
uv run mda dev     # opens LangSmith Studio in your browser (chat + see every tool call)
uv run mda chat    # or chat right in the terminal
```

- With `mda dev`, keep the terminal open while you use Studio. The local server
  runs at http://localhost:2024. If the browser does not open, use the Studio
  link printed in the terminal. Saving `.env` reloads the keys.
- Try the prompts in "Try these" below.
- Stop with `Ctrl+C`.

### 5. Check the setup without keys (optional)

```bash
uv run mda build
```

This compiles the agent into `.mda/build` and needs no keys. It only proves the
code is fine, not that the agent can reply.

### 6. Hosting it on LangSmith (optional, later)

```bash
uv run mda deploy
```

This creates a hosted deployment, gives it a URL and keeps it running with your
machine off. The first deployment is free; more are billed on the LangSmith Plus
plan. Only run it when you mean to.

### Troubleshooting

- `uv: command not found`: reinstall uv and open a new terminal.
- Studio opens but replies fail: `ANTHROPIC_API_KEY` is empty or wrong in `.env`.
- `mda dev` or `mda deploy` complains about LangSmith: check `LANGSMITH_API_KEY`.
- `OPENAI_API_KEY` may appear in an older `.env`. This agent does not use it.

## Try these

- Hi! I opened the wooden train set from order TT-1004 but my nephew already has one. Can I return it?
- Yes, refund it.
- The monster truck from TT-1003 won't turn on. My kid is heartbroken.
- I need to return the dollhouse from TT-1002. It's still sealed. I know it's been over 30 days...
- Can TT-1009 come in blue?
- What is waiting on the returns desk?

Demo orders: TT-1001, TT-1002, TT-1003, TT-1004, TT-1009. "Today" is fixed at
2024-12-09 in `constants.py`, as in the course demo.

## Files

| File | What it does |
|---|---|
| `agent.py` | The agent: name, model, tools, middleware |
| `instructions.md` | Tinsel's personality and rules (system prompt) |
| `skills/return-policy/SKILL.md` | Return window, fees, exchanges. Loaded when a question matches |
| `tools/store.py` | `lookup_order`, `check_inventory`, `issue_refund`, `list_return_requests` |
| `middleware/audit.py` | Prints a line each time a tool is called |
| `constants.py` | Fixed "today" date, return window and restocking fee |
| `schedules/nightly_backlog_sweep.py` | Runs the backlog sweep every night at 10pm Pacific |
| `identity.py` | Who is calling (LangSmith API key) |
| `.env.example` | Template for `.env`. Copy it and add your keys |
| `.env` | Your API keys. Never commit this (not in the repo) |

## Things to know

- The orders, stock and open requests are made-up data inside `tools/store.py`.
  Replace them with real API or database calls to go live.
- The return policy (30-day window, 15% restocking fee on opened items, free for
  faulty items, free colour swaps if in stock) is an example. Edit
  `skills/return-policy/SKILL.md` to change it.
- Refunds are only recorded in memory while the server runs. They reset on restart.
- The model is set in `agent.py`. Change the string to use another provider and
  add that provider's key to `.env`.
- The schedule has no `deliver_to`, because that posts to Slack. Add one when you add a
  Slack channel (`channels/slack.py`, shown in the course deck).
