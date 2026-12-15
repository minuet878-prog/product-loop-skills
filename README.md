# product-loop-skills

給 Claude Code 等 AI agent 用的產品開發 skills：從找點子、把點子想清楚，到上線後回顧，最後整理成作品集。Skill 內文為繁體中文。

Agent skills for Claude Code and other agents that read `SKILL.md`: find ideas, shape them into something buildable, review outcomes after launch, and turn projects into portfolio material. The skills are written in Traditional Chinese.

## 緣起 / Why

我用 [Matt Pocock 的 skills](https://github.com/mattpocock/skills)（grill-with-docs → to-spec → to-tickets → implement → code-review → pr → retro）做自己的產品。這套流程把「從想清楚到合併程式碼」這段處理得很好，但在它的範圍之外，我一直遇到下面這些痛點。這個 repo 補的就是這些缺口。

I build my own products with [Matt Pocock's skills](https://github.com/mattpocock/skills). That flow covers "from a clear plan to merged code" very well, but outside its scope I kept hitting the pain points below. This repo fills those gaps.

| 痛點 / Pain point | 由誰處理 / Handled by |
| --- | --- |
| 想做新東西，卻只能憑感覺丟點子給 AI，沒有結構 / Asking AI for "good ideas" with no structure | `find-ideas` |
| 同時開太多條線，每條都做不完 / Too many things in progress, nothing gets finished | `find-ideas`（WIP 上限關卡 / WIP limit gate） |
| 只有模糊的想法，講不出技術名詞，grill 的問題答不出來 / A fuzzy idea, no technical vocabulary, can't answer the grilling questions | `shape-idea` |
| 不知道這類產品前人踩過什麼坑 / Not knowing the pitfalls others already hit | `shape-idea`（已知的坑 / known pitfalls） |
| 做完上線卻沒有人用，也沒想過使用者從哪來、怎麼賺錢 / Shipped but no users; never planned reach or revenue | `shape-idea`、`review-outcome` |
| 流程停在合併程式碼，沒人回頭看產品到底有沒有成功 / The flow ends at merge; nobody checks whether the product worked | `review-outcome` |
| 找不到真人做可用性測試 / No real people for usability testing | `review-outcome`（不需真人的檢查 / checks without testers） |
| AI 寫的功能，自己說不清楚怎麼運作 / Can't explain how AI-written features work | `review-outcome`、`project-story` |
| 給 AI 讀的文件越寫越多，彼此矛盾 / Docs for the AI grow and contradict each other | `review-outcome`（文件一致性檢查 / doc consistency check） |
| 做了很多專案，面試卻講不出來 / Many projects, but nothing ready for interviews | `project-story` |

## 迴圈 / The loop

![product loop diagram](docs/loop.png)

<details>
<summary>Mermaid 原始碼 / Mermaid source</summary>

```mermaid
flowchart LR
    FI["find-ideas<br/>找點子 / ideate"] --> SI["shape-idea<br/>想清楚 / shape"]
    SI --> GW

    subgraph MP["mattpocock/skills：開發 / build"]
        direction LR
        GW["grill-with-docs"] --> TS["to-spec"] --> TT["to-tickets"] --> IM["implement"] --> CR["code-review"] --> PR["pr"] --> RE["retro"]
    end

    RE --> RO["review-outcome<br/>上線後回顧 / review"]
    RO -- "新痛點 / new pain points" --> FI
    RO -. "素材 / material" .-> PS["project-story<br/>作品集 / portfolio"]
    SI -. "素材 / material" .-> PS
```

</details>

- **實線**是主要流程：一個點子從發想、規劃、開發到上線回顧，回顧發現的新痛點再回到發想，形成一個圈。
- **虛線**是素材來源：`project-story` 讀前面各步驟留下的紀錄，隨時都能整理成作品集。
- 開發階段不一定要用 Matt Pocock 的 skills，換成任何流程都可以。

- **Solid arrows** are the main flow: an idea goes from ideation and shaping through building to a post-launch review, whose new pain points feed the next round.
- **Dotted arrows** are inputs: `project-story` reads the records the other steps leave behind.
- The build stage works with any workflow, not only Matt Pocock's skills.

## Skills

| Skill | 用途 | What it does |
| --- | --- | --- |
| [find-ideas](skills/find-ideas/SKILL.md) | 從痛點出發發想新產品或新功能：JTBD、發散、評分、查證、找出最危險的假設。有 WIP 上限關卡，避免新點子疊在沒做完的工作上。所有點子存在一份清單，位置由使用者選。 | Structured ideation from pain points (JTBD), diverge, score, verify against existing products, find the riskiest assumption. A WIP limit gate keeps new ideas from piling onto unfinished work. Every idea goes into one list stored where the user chooses. |
| [shape-idea](skills/shape-idea/SKILL.md) | 把模糊的點子變成可以動手做的範圍：分清楚領域與技術、找參照物、反向訪談、技術詞彙表、已知的坑與事前驗屍、範圍與成功標準（真的要上線時加上第一批使用者與收入模式）、spike。進度存在 `docs/shape-idea.md`，可以中斷後接續。 | Turns a fuzzy idea into buildable scope: domain vs. tech, references, interview, tech glossary, known pitfalls and pre-mortem, scope and success criteria (plus first users and revenue for real products), spikes. Saves progress to `docs/shape-idea.md` so it can resume. |
| [review-outcome](skills/review-outcome/SKILL.md) | 上線後回顧：對照當初的成功標準、不需要真人的可用性檢查（自動化無障礙檢查、啟發式評估、認知走查）、找根本原因、決定下一步、檢查自己是否理解 AI 寫的功能、檢查文件是否互相矛盾，並把新痛點送回點子清單。 | Post-launch review: compare with the original success criteria, usability checks that need no testers (automated accessibility scan, heuristic evaluation, cognitive walkthrough), root causes, next step, check the user understands AI-written features, check docs for contradictions, feed new pain points back. |
| [project-story](skills/project-story/SKILL.md) | 把專案誠實地整理成案例說明、履歷條列和 STAR 面試故事，釐清人與 AI 的分工，最後模擬技術面試追問。 | Turns a project into an honest case study, resume bullets and STAR stories, clarifies the human vs. AI division of work, then runs a mock technical interview. |

## 安裝 / Install

**一次裝好四個（Claude Code plugin，推薦）/ All four at once as a Claude Code plugin (recommended)**

在 Claude Code 裡輸入 / In Claude Code, run:

```
/plugin install product-loop --marketplace minuet878-prog/product-loop-skills
```

需要 Claude Code 2.1.275 以上。舊版本改用兩行 / Needs Claude Code 2.1.275 or later. On older versions:

```
/plugin marketplace add minuet878-prog/product-loop-skills
/plugin install product-loop@product-loop-skills
```

裝成 plugin 後，skill 名稱會加上前綴，例如 `/product-loop:find-ideas`。之後用 `/plugin marketplace update product-loop-skills` 更新。
As a plugin, skills get a prefix, e.g. `/product-loop:find-ideas`. Update with `/plugin marketplace update product-loop-skills`.

**用 skills CLI 一次裝好（也支援 Claude Code 以外的 agent）/ With the skills CLI (works with other agents too)**

```bash
npx skills add minuet878-prog/product-loop-skills --skill '*' -g -a claude-code -y
```

想裝到其他 agent，把 `-a claude-code` 換掉或拿掉；只想裝其中一個，把 `'*'` 換成 skill 名稱。
For other agents, change or drop `-a claude-code`; to install one skill, replace `'*'` with its name.

**手動 / Manually**

把 `skills/` 底下的資料夾複製到 `~/.claude/skills/`。
Copy the folders under `skills/` into `~/.claude/skills/`.

## 不需要固定資料夾 / No fixed folder

所有 skill 都會先用 AI 已經知道的資訊（聊天記憶、`CLAUDE.md`）來認識使用者，找不到才讀 `~/.claude/user-profile.md`，再找不到才問兩個問題。點子清單的位置在第一次使用時由使用者選擇：本機、雲端同步資料夾、透過連接器存到 Google Docs 或 Notion，或只在對話中貼上。

Every skill first uses what the agent already knows about the user (chat memory, `CLAUDE.md`), then `~/.claude/user-profile.md`, and only then asks two questions. The idea list's location is chosen on first use: local, a cloud-synced folder, a Google Doc or Notion page via connector, or pasted in chat.

## 授權 / License

[MIT](LICENSE)
