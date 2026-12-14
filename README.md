# skills

My personal agent skills for Claude Code and other agents that read `SKILL.md`.

## Skills

| Skill | What it does |
| --- | --- |
| [find-ideas](skills/find-ideas/SKILL.md) | Structured ideation for a new product or a new feature: find pain points (JTBD), diverge with several lenses, score, verify against existing products, find the riskiest assumption, then hand the chosen idea to `shape-idea`. Keeps every idea, including rejected ones, in one list stored where the user chooses: local, a cloud-synced folder, a Google Doc or Notion page via connector, or pasted in chat. Written in Traditional Chinese. |
| [shape-idea](skills/shape-idea/SKILL.md) | Turns a fuzzy product idea into something buildable: profile the user, split domain vs. tech, find references, get interviewed, build a tech glossary, list known pitfalls and run a pre-mortem, set scope and success criteria, spike the unknowns. Saves progress to `docs/shape-idea.md` so it can resume across sessions. Written in Traditional Chinese. |

## Install

```bash
npx skills add minuet878-prog/skills --skill find-ideas
npx skills add minuet878-prog/skills --skill shape-idea
```

Or copy the skill folders under `skills/` into `~/.claude/skills/`.

No fixed folder is required. Both skills look for what the agent already knows about the user (chat memory, `CLAUDE.md`) and fall back to `~/.claude/user-profile.md`, which exists on any machine with Claude Code. To sync it across machines, keep `~/.claude/` in a dotfiles repo.

## Works with

`shape-idea` is meant for the stage before a repo exists. It hands off to [mattpocock/skills](https://github.com/mattpocock/skills) (`grill-me` during the interview step, `grill-with-docs` afterwards) when they are installed.
