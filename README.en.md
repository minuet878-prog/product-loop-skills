<div align="center">

# product-loop-skills

**An AI product loop: find ideas, shape them, review outcomes after launch, and turn projects into portfolio stories**

Guided by Quill, a sharp-tongued product wizard 🧙

[![Claude directory](https://img.shields.io/badge/Claude%20directory-Product%20Loop-7F77DD.svg)](https://claude.ai/customize/plugins/id/c04b1cac-74fe-44e4-a29e-0d1f7a85e33a%40anthropic-plugin-directory)
[![License: MIT](https://img.shields.io/badge/license-MIT-0F6E56.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-D97757.svg)](#how-to-use)
[![Skills](https://img.shields.io/badge/skills-5-1D9E75.svg)](#the-five-skills)
[![Language](https://img.shields.io/badge/skills%20written%20in-Traditional%20Chinese-BA7517.svg)](#)

[繁體中文](README.md) · **English**

</div>

<br>

<p align="center">
  <img src="https://raw.githubusercontent.com/minuet878-prog/product-loop-skills/assets/loop.png" alt="A loop of find-ideas, shape-idea, build, and review-outcome; project-story turns the records into a portfolio, and ui-feel-skills supports shaping and building when there is a UI" width="900">
</p>

> The skills themselves are written in Traditional Chinese. Claude follows them in whatever language you chat in.

## How to use

This plugin bundles five skills and is listed in [Claude's plugin directory](https://claude.ai/customize/plugins/id/c04b1cac-74fe-44e4-a29e-0d1f7a85e33a%40anthropic-plugin-directory). Just say things like "help me come up with a new feature", "I can't describe this idea clearly", or "this feature has been live for a month, how is it doing?" and the matching skill starts.

### How the loop runs

| | Stage | With | Done when |
| :-- | :-- | :-- | :-- |
| 1 | **Collect sparks** | `idea-potion` | Scattered thoughts are on the ingredient shelf; do this any time |
| 2 | **Find an idea** | `find-ideas` | One idea is chosen and you know its riskiest assumption |
| 3 | **Shape it** | `shape-idea` | Scope and success criteria are settled. If there is a UI, `ui-feel` can help you pick a look you like |
| 4 | **Build** | Your usual build workflow | Uncertain parts are tested first, then come the implementation questions, the spec and the build. If there is a UI, the three UI skills can join in |
| 5 | **Review** | `review-outcome` | Results are checked against the success criteria and the next step is decided; new pain points go back to step 2 |
| 6 | **Tell the story** | `project-story` | The work becomes portfolio and interview material; do this any time |

You don't have to start from the top. Begin wherever you are.

### Products with a UI: add the UI skills

[ui-feel-skills](https://github.com/minuet878-prog/ui-feel-skills) is a separate, optional set of three skills for people who can't name what's wrong with a design:

| Skill | Where in the loop | What it does |
| :-- | :-- | :-- |
| `ui-feel` | Shape, build | Lets you pick what you like from real apps, and turns "classier" or "it feels off" into options |
| `ui-tryout` | Build | Builds one page, and rolls out after you have walked it |
| `ui-trim` | Build | Gets your approval before on-screen text changes |

Install it separately. Without it, or when an idea has no screens, the loop runs as usual.

## Meet Quill

Quill (奎爾) is a witty, slightly sharp-tongued product wizard who walks you through every skill. He only quips at the start and end of each step; questions, recommended answers and deliverables stay plain and clear.

- He roasts ideas and plans, never you.
- Risks and honest assessments always beat a punchline.
- He tones it down when you seem rushed or frustrated.
- Don't want the character? Say "no character" or "talk normally". Want him back? Say "bring Quill back".

### Quill's workshop

For more magic, pair it with [Quill's workshop (quill-workshop)](https://github.com/minuet878-prog/quill-workshop): an 8-bit pixel-art theme for Claude whose scene changes with the spell being cast.

Used together, the whole loop plays out as a dream, with nothing to set up.

#### The passages

<p align="center">
  <img src="https://raw.githubusercontent.com/minuet878-prog/quill-workshop/main/assets/dream.png" alt="Four moments of the passages: eyelids closing over the workshop, the black-and-white bit world, eyes opening, and daybreak" width="720">
  <br>
  <sub>Top left: eyes closing in the workshop · Top right: the bit world · Bottom left: eyes opening · Bottom right: daybreak</sub>
</p>

| | Stage | When it happens | What you see |
| :-- | :-- | :-- | :-- |
| 1 | **The workshop opens** | You use any of the five skills | The app's own look gives way to Quill's workshop, with the scene of that skill's spell |
| 2 | **Eyes close** | You agree to start building at the end of `shape-idea`, or type a development skill such as `/grill-with-docs`, `/to-spec` or `/implement` in the workshop | Heavy eyelids close over about 4 seconds, and the workshop goes dark |
| 3 | **Hand-over** | While the eyes close | Claude writes a brief with the scope, success criteria, known pitfalls, open implementation questions and your taste in UI, opens a new session, and the screen follows it there |
| 4 | **The bit world** | The new session starts | A black-and-white computer world boots up; implementation details are asked here, and the building happens here |
| 5 | **Daybreak** | `/retro` finishes, or you press 醒來 (wake) | The eyes open to daylight, and the workshop wakes within a few seconds |
| 6 | **Back in the workshop** | You return to the first session | Two buttons above the prompt start `review-outcome` or `project-story` |

New pain points from `review-outcome` can go back into `find-ideas` for the next round.

With the workshop installed, `shape-idea` covers only what to build and why; technical terms and experiments move to the new session. Without the theme there is nowhere to hand over to, so `shape-idea` runs all of its own steps, and the other four skills work exactly the same. See [how the two fit together](docs/workshop-integration.md) (Traditional Chinese).

<p align="center"><img src="https://raw.githubusercontent.com/minuet878-prog/quill-workshop/main/assets/spells.png" alt="Pixel-art scenes for the five spells" width="720"></p>

## The five skills

| Skill | Spell | Use it when | You get |
| :-- | :-- | :-- | :-- |
| 🧪 **[idea-potion](skills/idea-potion/SKILL.md)** | Potion Workshop | You have scattered sparks of inspiration and want to keep them and mix them later | An ingredient shelf, freshly mixed ideas (including one deliberately weird potion), a reusable recipe book |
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

- **One multiple-choice question at a time**: the first option is the recommended answer and the last one lets you type your own.
- **Explain terms first**: every technical or methodology term gets a plain-language sentence the first time it appears.
- **Verify, don't invent**: real products, numbers and reviews are searched first; anything unfound is marked "unverified".
- **Your expertise wins**: in your own domain, your judgment decides, not the AI's.
- **Honesty**: every portfolio claim needs a source, and AI work is never presented as yours.
- **No fixed folder**: works on any machine; see below.
- **The character is optional**: Quill is just packaging; dismiss him any time.

## No fixed folder

- **User profile**: the skills first use what Claude already knows (chat memory, project notes), then `~/product-loop/user-profile.md`, and only then ask you two questions.
- **Idea list**: on first use you choose where it lives: local, a cloud-synced folder, a Google Doc or Notion page via connector, or pasted in chat.

## License

[MIT](LICENSE)
