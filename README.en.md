<div align="center">

# product-loop-skills

**An AI product loop: find ideas, shape them, review outcomes after launch, and turn projects into portfolio stories**

Guided by Quill, a sharp-tongued product wizard 🧙

[![License: MIT](https://img.shields.io/badge/license-MIT-0F6E56.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-D97757.svg)](#quick-install)
[![Skills](https://img.shields.io/badge/skills-5-1D9E75.svg)](#the-five-skills)
[![Language](https://img.shields.io/badge/skills%20written%20in-Traditional%20Chinese-BA7517.svg)](#)

[繁體中文](README.md) · **English**

</div>

<br>

<p align="center">
  <img src="https://raw.githubusercontent.com/minuet878-prog/product-loop-skills/assets/loop.png" alt="A loop of find-ideas, shape-idea, build, and review-outcome, with project-story turning the records into a portfolio" width="900">
</p>

> The skills themselves are written in Traditional Chinese. They work with any agent that reads `SKILL.md`, and the agent will follow them in whatever language you chat in.

## Quick install

One line in Claude Code installs all five skills:

```
/plugin install product-loop --marketplace minuet878-prog/product-loop-skills
```

Then just say things like "help me come up with a new feature", "I can't describe this idea clearly", or "this feature has been live for a month, how is it doing?" and the matching skill starts. You can also call one directly, e.g. `/product-loop:find-ideas`.

See [other install options](#other-install-options) below.

## Meet Quill

Quill (奎爾) is a witty, slightly sharp-tongued product wizard who walks you through every skill. He only quips at the start and end of each step; questions, recommended answers and deliverables stay plain and clear.

- He roasts ideas and plans, never you.
- Risks and honest assessments always beat a punchline.
- He tones it down when you seem rushed or frustrated.
- Don't want the character? Say "no character" or "talk normally". Want him back? Say "bring Quill back".

## The five skills

| Skill | Spell | Use it when | You get |
| :-- | :-- | :-- | :-- |
| 🧪 **[idea-potion](skills/idea-potion/SKILL.md)** | Potion Workshop | You have scattered sparks of inspiration and want to keep them and mix them later | An ingredient shelf, freshly brewed ideas (including one deliberately weird potion), a reusable recipe book |
| 💡 **[find-ideas](skills/find-ideas/SKILL.md)** | Pain-Seeking | You want to build something new but don't know what | An idea list grounded in pain points, scores, verification against existing products, the riskiest assumption |
| 🧭 **[shape-idea](skills/shape-idea/SKILL.md)** | Shaping | You have an idea but can't describe it or foresee the pitfalls | A tech glossary, known pitfalls, scope and success criteria, ready for your build workflow |
| 🔍 **[review-outcome](skills/review-outcome/SKILL.md)** | Mirror of Hindsight | A product or feature has been live for a while | Results vs. original goals, usability checks without testers, a next-step decision, new pain points |
| 📁 **[project-story](skills/project-story/SKILL.md)** | Bard's Tale | You're writing a portfolio or resume, or preparing for interviews | A case study, resume bullets, STAR stories, a mock technical interview |

The build stage is not part of these skills; use any workflow. I use [Matt Pocock's skills](https://github.com/mattpocock/skills).

## Why

I build my own products with Matt Pocock's skills (grill-with-docs → to-spec → to-tickets → implement → code-review → pr → retro). That flow handles "from plan to merged code" very well, but outside its scope I kept hitting these pain points:

| Pain point | Handled by |
| :-- | :-- |
| Asking AI for "good ideas" with no structure | `find-ideas` |
| Scattered sparks of inspiration with nowhere to keep them | `idea-potion` |
| Too many things in progress, nothing gets finished | `find-ideas` WIP limit gate |
| A fuzzy idea, no technical vocabulary, can't answer the grilling questions | `shape-idea` |
| Not knowing the pitfalls others already hit | `shape-idea` |
| Shipped but no users; never planned reach or revenue | `shape-idea`, `review-outcome` |
| The flow ends at merge; nobody checks whether the product worked | `review-outcome` |
| No real people for usability testing | `review-outcome` |
| Can't explain how AI-written features work | `review-outcome`, `project-story` |
| Docs written for the AI grow and contradict each other | `review-outcome` |
| Many projects, but nothing ready for interviews | `project-story` |

## Design principles

- **One question at a time, with a recommended answer**: you only judge whether it's right; you don't have to come up with the terms.
- **Explain terms first**: every technical or methodology term gets a plain-language sentence the first time it appears.
- **Verify, don't invent**: real products, numbers and reviews are searched first; anything unfound is marked "unverified".
- **Your expertise wins**: in your own domain, your judgment decides, not the AI's.
- **Honesty**: every portfolio claim needs a source, and AI work is never presented as yours.
- **No fixed folder**: works on any machine; see below.
- **The character is optional**: Quill is just packaging; dismiss him any time.

## No fixed folder

- **User profile**: the skills first use what the agent already knows (chat memory, `CLAUDE.md`), then `~/.claude/user-profile.md`, and only then ask you two questions.
- **Idea list**: on first use you choose where it lives: local, a cloud-synced folder, a Google Doc or Notion page via connector, or pasted in chat.

## Other install options

<details>
<summary>Older Claude Code (before 2.1.275)</summary>

```
/plugin marketplace add minuet878-prog/product-loop-skills
/plugin install product-loop@product-loop-skills
```

Update later with `/plugin marketplace update product-loop-skills`.

</details>

<details>
<summary>skills CLI (works with other agents too)</summary>

```bash
npx skills add minuet878-prog/product-loop-skills --skill '*' -g -a claude-code -y
```

For other agents, change or drop `-a claude-code`; to install one skill, replace `'*'` with its name.

</details>

<details>
<summary>Copy manually</summary>

Copy the folders under `skills/` into `~/.claude/skills/`.

</details>

## License

[MIT](LICENSE)
