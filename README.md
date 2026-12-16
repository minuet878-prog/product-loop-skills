<div align="center">

# product-loop-skills

**從找點子、想清楚、上線回顧，到整理成作品集的 AI 產品開發迴圈**

由毒舌產品魔法師「奎爾」帶路 🧙

[![Claude 目錄](https://img.shields.io/badge/Claude%20%E7%9B%AE%E9%8C%84-Product%20Loop-7F77DD.svg)](https://claude.ai/customize/plugins/id/c04b1cac-74fe-44e4-a29e-0d1f7a85e33a%40anthropic-plugin-directory)
[![License: MIT](https://img.shields.io/badge/license-MIT-0F6E56.svg)](LICENSE)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-D97757.svg)](#怎麼用)
[![Skills](https://img.shields.io/badge/skills-5-1D9E75.svg)](#五個-skill)
[![Language](https://img.shields.io/badge/%E8%AA%9E%E8%A8%80-%E7%B9%81%E9%AB%94%E4%B8%AD%E6%96%87-BA7517.svg)](#)

**繁體中文** · [English](README.en.md)

</div>

<br>

<p align="center">
  <img src="https://raw.githubusercontent.com/minuet878-prog/product-loop-skills/assets/loop.png" alt="find-ideas、shape-idea、開發、review-outcome 組成的迴圈；project-story 從旁整理作品集，ui-feel-skills 在有畫面時支援想清楚和開發兩段" width="900">
</p>

## 怎麼用

這個 plugin 包含五個 skill，已上架 [Claude 的 plugin 目錄](https://claude.ai/customize/plugins/id/c04b1cac-74fe-44e4-a29e-0d1f7a85e33a%40anthropic-plugin-directory)。直接說「幫我想新功能」「這個點子我講不清楚」「這個功能上線一個月了，成效如何」，對應的 skill 就會啟動。

### 整個迴圈怎麼走

| | 階段 | 用什麼 | 做到哪裡算完成 |
| :-- | :-- | :-- | :-- |
| 1 | **存靈感** | `idea-potion` | 零碎的想法放進材料櫃，隨時可以做 |
| 2 | **找點子** | `find-ideas` | 選出一個點子，知道最危險的假設是什麼 |
| 3 | **想清楚** | `shape-idea` | 範圍和成功標準定案。有畫面時，可以用 `ui-feel` 選出喜歡的樣子 |
| 4 | **開發** | 你慣用的開發流程 | 先驗證沒把握的部分，再問實作細節、寫規格、動手做。有畫面時，可以搭配三個 UI skill |
| 5 | **回顧** | `review-outcome` | 對照成功標準，決定下一步；新的痛點帶回第 2 步 |
| 6 | **整理成果** | `project-story` | 隨時可以做，把過程整理成作品集和面試素材 |

不用每次從頭走，從你現在的位置開始就好。

### 有畫面的產品：搭配 UI skills

[ui-feel-skills](https://github.com/minuet878-prog/ui-feel-skills) 是另外三個選用的 skill，給說不出設計名詞的人：

| Skill | 在迴圈的哪裡 | 做什麼 |
| :-- | :-- | :-- |
| `ui-feel` | 想清楚、開發 | 從真實 App 挑喜歡的地方；把「更高級」「怪怪的」變成可以選的改法 |
| `ui-tryout` | 開發 | 先做一頁，走過一遍再推到其他頁 |
| `ui-trim` | 開發 | 增刪畫面文字前，先列給你批准 |

要另外安裝。沒裝或點子沒有畫面時，迴圈照常運作。

## 認識奎爾

奎爾是一位機智、有點毒舌的產品魔法師，負責帶你走完每個 skill。他只在每一步的開場和收尾吐槽幾句，問題、推薦答案和產出的文件都用正常、清楚的說法。

- 他只吐槽點子和計畫，不吐槽你。
- 風險和誠實的評估永遠比笑點重要。
- 你看起來很趕或很挫折時，他會自己收斂。
- 不想要角色，說「不要角色」或「正常說話」就好；想找他回來，說「叫奎爾回來」。

> 「又來一個想做產品的人。先別急著許願，告訴我什麼事讓你煩到想砸鍵盤。」 ——奎爾

### 奎爾的工坊

想要更有魔法感，可以搭配 [奎爾的工坊（quill-workshop）](https://github.com/minuet878-prog/quill-workshop)：一套 8-bit 像素風的 Claude 介面主題，場景會跟著正在施展的咒語切換。

兩個一起使用時，整個迴圈會演成一場夢，不需要設定。

#### 過場流程

<p align="center">
  <img src="https://raw.githubusercontent.com/minuet878-prog/quill-workshop/main/assets/dream.png" alt="過場的四個畫面：眼皮在工坊裡闔上、黑白的位元世界、睜開眼睛、天亮" width="720">
  <br>
  <sub>左上：在工坊裡闔眼 · 右上：位元世界 · 左下：睜開眼睛 · 右下：天亮了</sub>
</p>

| | 階段 | 什麼時候發生 | 你會看到 |
| :-- | :-- | :-- | :-- |
| 1 | **工坊開門** | 使用五個 skill 的任何一個 | 一般畫面變成奎爾的工坊，場景換成那個 skill 的咒語 |
| 2 | **闔眼** | `shape-idea` 收尾後你同意進入開發，或在工坊裡輸入 `/grill-with-docs`、`/to-spec`、`/implement` 等開發用的 skill | 眼皮越來越重，約 4 秒後闔上，工坊熄燈 |
| 3 | **交接** | 闔眼的同時 | Claude 把範圍、成功標準、已知的坑、還沒問的實作問題和畫面喜好寫成簡報，開一個新的 session，畫面自動切過去 |
| 4 | **位元世界** | 新 session 開始 | 黑白的電腦世界開機，實作細節在這裡才問，也在這裡開發 |
| 5 | **天亮** | `/retro` 做完，或按「醒來」 | 睜開眼睛，天亮了；原本的工坊也在幾秒內醒來 |
| 6 | **回到工坊** | 回到原本的 session | 輸入框上方出現「回溯鏡：看成果」和「吟遊詩：寫故事」，按下就開始 `review-outcome` 或 `project-story` |

`review-outcome` 找到的新痛點，可以再帶回 `find-ideas`，開始下一輪。

裝了工坊後，`shape-idea` 只談「做什麼、為什麼」，技術詞彙和實驗移到新的 session。沒有主題時沒有地方可以交接，`shape-idea` 會照原本的步驟全部做完，其他四個 skill 完全一樣。兩者怎麼接在一起，見 [整合說明](docs/workshop-integration.md)。

<p align="center"><img src="https://raw.githubusercontent.com/minuet878-prog/quill-workshop/main/assets/spells.png" alt="五個咒語對應的像素風場景" width="720"></p>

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

- **一次一題，選擇題作答**：每題都有選項，第一個是推薦答案，最後一個留給你自己打。
- **名詞先解釋**：技術或方法論名詞第一次出現時，先用一句白話說明。
- **查證，不編造**：提到真實產品、數字或評論時先搜尋；查不到就標「未查證」。
- **你的專業為準**：你熟悉的領域，以你的判斷為準，AI 不替你推薦。
- **誠實**：作品集素材每一句都要有出處，不把 AI 做的事寫成你做的。
- **不綁資料夾**：換電腦也能用，詳見下方。
- **角色可以關**：奎爾只是包裝，隨時可以請他退場。

## 不需要固定資料夾

- **使用者輪廓**：先用 AI 已經知道的資訊（聊天記憶、專案說明），再讀 `~/product-loop/user-profile.md`，都沒有才問你兩個問題。
- **點子清單**：第一次使用時由你選擇放在哪裡，可以是本機、雲端同步資料夾、透過連接器存到 Google Docs 或 Notion，或只在對話中貼上。

## 授權

[MIT](LICENSE)
