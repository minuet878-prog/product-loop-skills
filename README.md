# skills

My personal agent skills for Claude Code and other agents that read `SKILL.md`.

## Skills

They form one loop: **find-ideas → shape-idea → (build, e.g. with [mattpocock/skills](https://github.com/mattpocock/skills)) → review-outcome → back to find-ideas**, with **project-story** turning any project into portfolio material.

| Skill | What it does |
| --- | --- |
| [find-ideas](skills/find-ideas/SKILL.md) | Structured ideation for a new product or feature: pain points (JTBD), diverge, score, verify against existing products, riskiest assumption, then hand off to `shape-idea`. Has a WIP limit gate so new ideas don't pile onto unfinished work. Keeps every idea in one list stored where the user chooses (local, cloud-synced folder, Google Doc/Notion via connector, or pasted in chat). |
| [shape-idea](skills/shape-idea/SKILL.md) | Turns a fuzzy idea into something buildable: profile the user, split domain vs. tech, references, interview, tech glossary, known pitfalls and pre-mortem, scope and success criteria (plus first users and revenue model for real products), spike the unknowns. Saves progress to `docs/shape-idea.md`. |
| [review-outcome](skills/review-outcome/SKILL.md) | Post-launch review: compare results with the original success criteria, usability checks that need no real testers (automated accessibility scan, heuristic evaluation, cognitive walkthrough), root causes, decide next step, check the user still understands AI-written features, check project docs for contradictions, and feed new pain points back to the idea list. |
| [project-story](skills/project-story/SKILL.md) | Turns a project into an honest case study, resume bullets and STAR interview stories, clarifying who did what (human vs. AI), then runs a mock technical interview. |

All skills are written in Traditional Chinese.

## Install

```bash
npx skills add minuet878-prog/skills --skill find-ideas
npx skills add minuet878-prog/skills --skill shape-idea
npx skills add minuet878-prog/skills --skill review-outcome
npx skills add minuet878-prog/skills --skill project-story
```

Or copy the skill folders under `skills/` into `~/.claude/skills/`.

No fixed folder is required. Both skills look for what the agent already knows about the user (chat memory, `CLAUDE.md`) and fall back to `~/.claude/user-profile.md`, which exists on any machine with Claude Code. To sync it across machines, keep `~/.claude/` in a dotfiles repo.

## Works with

`shape-idea` is meant for the stage before a repo exists. It hands off to [mattpocock/skills](https://github.com/mattpocock/skills) (`grill-me` during the interview step, `grill-with-docs` afterwards) when they are installed.
