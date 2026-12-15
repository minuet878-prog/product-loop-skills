<div align="center">

# product-loop-skills

**從找點子、想清楚、上線回顧，到整理成作品集的 AI 產品開發迴圈**

由毒舌產品魔法師「奎爾」帶路 🧙

[![License: MIT](https://img.shields.io/badge/license-MIT-0F6E56.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-D97757.svg)](#快速安裝)
[![Skills](https://img.shields.io/badge/skills-5-1D9E75.svg)](#五個-skill)
[![Language](https://img.shields.io/badge/%E8%AA%9E%E8%A8%80-%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-BA7517.svg)](#)

**繁體中文** · [English](README.en.md)

</div>

<br>

<p align="center">
  <img src="https://raw.githubusercontent.com/minuet878-prog/product-loop-skills/assets/loop.png" alt="find-ideas、shape-idea、開發、review-outcome 組成的迴圈，project-story 從旁整理作品集" width="900">
</p>

## 快速安裝

在 Claude Code 裡輸入一行，五個 skill 一次裝好：

```
/plugin install product-loop --marketplace minuet878-prog/product-loop-skills
```

裝好之後直接說「幫我想新功能」「這個點子我講不清楚」「這個功能上線一個月了，成效如何」，對應的 skill 就會啟動；也可以用 `/product-loop:find-ideas` 這類指令直接叫出來。

其他安裝方式見[下方](#其他安裝方式)。

## 認識奎爾

奎爾是一位機智、有點毒舌的產品魔法師，負責帶你走完每個 skill。他只在每一步的開場和收尾吐槽幾句，問題、推薦答案和產出的文件都用正常、清楚的說法。

- 他只吐槽點子和計畫，不吐槽你。
- 風險和誠實的評估永遠比笑點重要。
- 你看起來很趕或很挫折時，他會自己收斂。
- 不想要角色，說「不要角色」或「正常說話」就好；想找他回來，說「叫奎爾回來」。

> 「又來一個想做產品的人。先別急著許願，告訴我什麼事讓你煩到想砸鍵盤。」 ——奎爾

## 五個 skill

| Skill | 咒語 | 什麼時候用 | 你會得到 |
| :-- | :-- | :-- | :-- |
| 🧪 **[idea-potion](skills/idea-potion/SKILL.md)** | 魔藥工坊 | 平常有零碎的靈感，想隨手存起來、之後混出點子 | 材料櫃、熬出的新點子（含一瓶怪藥）、可重複使用的配方書 |
| 💡 **[find-ideas](skills/find-ideas/SKILL.md)** | 探痛術 | 想做新產品或新功能，但不知道做什麼 | 從痛點出發的點子清單、評分、查證結果、最危險的假設 |
| 🧭 **[shape-idea](skills/shape-idea/SKILL.md)** | 顯形術 | 有點子，但講不清楚、不知道會踩什麼坑 | 技術詞彙表、已知的坑、範圍與成功標準，可以直接交給開發流程 |
| 🔍 **[review-outcome](skills/review-outcome/SKILL.md)** | 回溯鏡 | 產品或功能上線一段時間後 | 成果對照、不需真人的可用性檢查、下一步決策、新的痛點 |
| 📁 **[project-story](skills/project-story/SKILL.md)** | 吟遊詩 | 要寫作品集、履歷，或準備面試 | 案例說明、履歷條列、STAR 面試故事、模擬追問 |

開發階段不在這五個 skill 裡，可以搭配任何流程。我自己用的是 [Matt Pocock 的 skills](https://github.com/mattpocock/skills)。

## 為什麼做這個

我用 Matt Pocock 的 skills（grill-with-docs → to-spec → to-tickets → implement → code-review → pr → retro）開發自己的產品。這套流程把「從計畫到合併程式碼」處理得很好，但在它的範圍之外，我一直遇到下面這些痛點：

| 痛點 | 由誰處理 |
| :-- | :-- |
| 想做新東西，卻只能憑感覺請 AI 丟點子 | `find-ideas` |
| 平常的零碎靈感沒地方放，想點子時又想不起來 | `idea-potion` |
| 同時開太多條線，每條都做不完 | `find-ideas` 的 WIP 上限關卡 |
| 只有模糊的想法，講不出技術名詞，答不出 grill 的問題 | `shape-idea` |
| 不知道這類產品前人踩過什麼坑 | `shape-idea` |
| 上線了卻沒人用，也沒想過使用者從哪來、怎麼賺錢 | `shape-idea`、`review-outcome` |
| 流程停在合併程式碼，沒人回頭看產品有沒有成功 | `review-outcome` |
| 找不到真人做可用性測試 | `review-outcome` |
| AI 寫的功能，自己說不清楚怎麼運作 | `review-outcome`、`project-story` |
| 給 AI 讀的文件越寫越多，彼此矛盾 | `review-outcome` |
| 做了很多專案，面試卻講不出來 | `project-story` |

## 設計原則

- **一次一題，附推薦答案**：你只需要判斷對不對，不用自己想出名詞。
- **名詞先解釋**：技術或方法論名詞第一次出現時，先用一句白話說明。
- **查證，不編造**：提到真實產品、數字或評論時先搜尋；查不到就標「未查證」。
- **你的專業為準**：你熟悉的領域，以你的判斷為準，AI 不替你推薦。
- **誠實**：作品集素材每一句都要有出處，不把 AI 做的事寫成你做的。
- **不綁資料夾**：換電腦也能用，詳見下方。
- **角色可以關**：奎爾只是包裝，隨時可以請他退場。

## 不需要固定資料夾

- **使用者輪廓**：先用 AI 已經知道的資訊（聊天記憶、`CLAUDE.md`），再讀 `~/.claude/user-profile.md`，都沒有才問你兩個問題。
- **點子清單**：第一次使用時由你選擇放在哪裡，可以是本機、雲端同步資料夾、透過連接器存到 Google Docs 或 Notion，或只在對話中貼上。

## 其他安裝方式

<details>
<summary>舊版 Claude Code（2.1.275 以前）</summary>

```
/plugin marketplace add minuet878-prog/product-loop-skills
/plugin install product-loop@product-loop-skills
```

之後用 `/plugin marketplace update product-loop-skills` 更新。

</details>

<details>
<summary>skills CLI（也支援 Claude Code 以外的 agent）</summary>

```bash
npx skills add minuet878-prog/product-loop-skills --skill '*' -g -a claude-code -y
```

想裝到其他 agent，把 `-a claude-code` 換掉或拿掉；只想裝其中一個，把 `'*'` 換成 skill 名稱。

</details>

<details>
<summary>手動複製</summary>

把 `skills/` 底下的資料夾複製到 `~/.claude/skills/`。

</details>

<details>
<summary>迴圈圖的 Mermaid 原始碼</summary>

下面是同一張圖的 Mermaid 版本，方便修改。

```mermaid
flowchart LR
    FI["find-ideas<br/>找點子"] --> SI["shape-idea<br/>想清楚"]
    SI --> GW

    subgraph MP["mattpocock/skills：開發"]
        direction LR
        GW["grill-with-docs"] --> TS["to-spec"] --> TT["to-tickets"] --> IM["implement"] --> CR["code-review"] --> PR["pr"] --> RE["retro"]
    end

    RE --> RO["review-outcome<br/>上線後回顧"]
    RO -- "新痛點" --> FI
    RO -. "素材" .-> PS["project-story<br/>作品集"]
    SI -. "素材" .-> PS
    IP["idea-potion<br/>魔藥工坊"] -- "熬出點子" --> FI
```

</details>

## 授權

[MIT](LICENSE)
