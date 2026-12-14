# skills

My personal agent skills for Claude Code and other agents that read `SKILL.md`.

## Skills

| Skill | What it does |
| --- | --- |
| [shape-idea](skills/shape-idea/SKILL.md) | Turns a fuzzy product idea into something buildable: profile the user, split domain vs. tech, find references, get interviewed, build a tech glossary, list known pitfalls and run a pre-mortem, set scope and success criteria, spike the unknowns. Saves progress to `docs/shape-idea.md` so it can resume across sessions. Written in Traditional Chinese. |

## Install

```bash
npx skills add minuet878-prog/skills --skill shape-idea
```

Or copy `skills/shape-idea/` into `~/.claude/skills/`.

## Works with

`shape-idea` is meant for the stage before a repo exists. It hands off to [mattpocock/skills](https://github.com/mattpocock/skills) (`grill-me` during the interview step, `grill-with-docs` afterwards) when they are installed.
