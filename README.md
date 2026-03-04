# QSL Research Lab

The companion research environment for **QSL Foundation I** — a course that teaches you to test any trading idea rigorously, honestly, and with AI as your partner.

## Two Ways to Learn

**Platform Path** — Web-based Research Panels built into every course unit. Zero setup. Start at [qsl.ai](https://qsl.ai).

**Lab Path** — This repo. Clone it, open Claude Code, and get an AI tutor that knows the entire curriculum. More flexibility, portable research portfolio.

Both paths use the same methodology, the same metrics, and the same 8-gate validation framework.

## Quick Start

1. Install [PyCharm Community Edition](https://www.jetbrains.com/pycharm/download/) (free)
2. Install [Claude Code](https://docs.anthropic.com/en/docs/claude-code) (requires Claude Pro subscription)
3. Clone this repo and run setup:

```bash
git clone https://github.com/qsl-lab/qslab.git
cd qslab
bash setup.sh
```

4. Start your AI tutor:

```bash
claude
```

5. Say hello:

```
/project:hello
```

## What Is Inside

| Folder | What It Contains |
|--------|-----------------|
| `shared/` | Code library — metrics, data tools, and more as you progress |
| `data/sample/` | SPY daily data 2000-2024. More assets added over time |
| `research/examples/` | Solved examples with pre-registration documents |
| `memory/` | Your progress tracker — the AI tutor reads this |
| `.claude/` | AI tutor configuration and slash commands |

## The Course

Foundation I teaches a repeatable process for testing trading ideas. You will test 10 real strategies: 4 PASS, 3 CHALLENGE, 3 CONDITIONAL. The process tells you which is which.

**Free course:** [qsl.ai](https://qsl.ai)

## Requirements

- Python 3.10+
- Claude Code (Claude Pro subscription, ~$20/month)
- PyCharm Community Edition (free) or any code editor

## License

The methodology and code in this repository are provided for educational use as part of the QSL Foundation I course.
