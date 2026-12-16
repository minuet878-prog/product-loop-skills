# 與奎爾的工坊整合

product-loop 是流程，[奎爾的工坊（quill-workshop）](https://github.com/minuet878-prog/quill-workshop)是畫面。這個 repo 只有文字指示，不含任何程式，也不需要知道主題是否存在；整合的程式全部在 quill-workshop 那邊。

```mermaid
flowchart LR
  subgraph shop["工坊的 session"]
    idea["idea-potion<br/>find-ideas"] --> shape["shape-idea"]
    review["review-outcome<br/>project-story"]
  end
  subgraph dev["新的 session"]
    build["開發"]
  end
  shape -->|"闔眼，交接點子摘要"| build
  build -->|"天亮，工坊醒來"| review
  review -->|"新的痛點"| idea
```

## 各個 skill 怎麼接上

| Skill | 主題做的事 |
| :-- | :-- |
| `idea-potion`、`find-ideas` | 打開工坊，換成對應的場景 |
| `shape-idea` | 同上，並在 skill 後面補一段說明：這裡只談「做什麼、為什麼」，實作細節和實驗留給新的 session；範圍定案、使用者也同意進入開發時，開始交接 |
| `review-outcome`、`project-story` | 開發結束、工坊醒來後，輸入框上方有按鈕可以直接開始 |

## 過場的細節

**怎麼進入開發**

- 在工坊裡輸入 `/grill-me`、`/grill-with-docs`、`/to-spec`、`/to-tickets`、`/wayfinder`、`/implement` 或 `/implement-spec`，會直接開始闔眼。不在工坊裡時，這些 skill 照常運作，沒有過場。
- 單獨使用 `grilling` 不會觸發過場。
- 不清楚要在哪個專案資料夾開發時，Claude 會先問你這一題，再開新的 session。

**交接了什麼**

新的 session 會收到：要解決誰的什麼問題、必做與不做的範圍、成功標準、已知的坑與應對、未查證的事，還有工坊裡記下的「留給夢境的問題」和要先做的實驗。有 `docs/shape-idea.md` 時，也會附上它的位置。

點子有畫面、又裝了 [ui-feel-skills](https://github.com/minuet878-prog/ui-feel-skills) 時，還會附上你的畫面喜好，並提醒新的 session 在適合的時候用 `ui-feel`、`ui-tryout`、`ui-trim`。

**畫面沒有自動切換時**

- 進入夢境：游標停在輸入框裡時，app 不允許自動切換。按輸入框上方的「進入夢境」，或從側邊欄點開新的 session。
- 回到工坊：按「天亮了」旁邊的「回工坊」，會直接切回去（macOS）。其他系統或打不開時，Claude 會貼出工坊的連結；也可以從側邊欄回去。

**不用過場也可以**

- 想中途離開，在工坊按「睜開眼睛」，或在開發的 session 按「醒來」。
- 沒有安裝開發用的 skill 時，新的 session 會直接一題一題把需求問清楚。沒有 `/retro` 可用，開發完按「醒來」即可。
- 過場動畫只在 Claude 桌面與手機 app 顯示，自動開新 session 只有桌面 app 可用。其他環境會留在原本的 session 繼續。

**手動控制**

| 指令 | 作用 |
| :-- | :-- |
| `/dream 預覽` | 播一輪動畫（約 28 秒），不開新的 session |
| `/dream 入睡` | 直接進入開發 |
| `/dream 醒來` | 結束夢境 |
| `/dream 關閉` | 回到一般畫面 |

## 修改 skill 時要注意

整合依賴下面三件事。改動時，請同步更新 quill-workshop：

- **五個 skill 的名稱**：主題靠名稱決定場景。
- **`shape-idea` 的步驟編號**：主題補的說明會指名步驟二到步驟七。
- **`docs/shape-idea.md`**：`shape-idea` 把最終摘要寫在這裡，交接時新的 session 會讀它。

完整流程、每段過場與狀態約定，見 quill-workshop 的 [product-loop-flow.md](https://github.com/minuet878-prog/quill-workshop/blob/main/docs/product-loop-flow.md)。
