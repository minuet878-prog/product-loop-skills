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
| `shape-idea` | 同上，並在 skill 後面補一段說明：收尾完成、使用者也同意進入開發時，開始交接 |
| `review-outcome`、`project-story` | 開發結束、工坊醒來後，輸入框上方有按鈕可以直接開始 |

## 修改 skill 時要注意

整合依賴下面兩件事。改動時，請同步更新 quill-workshop：

- **五個 skill 的名稱**：主題靠名稱決定場景。
- **`docs/shape-idea.md`**：`shape-idea` 把最終摘要寫在這裡，交接時新的 session 會讀它。

完整流程、每段過場與狀態約定，見 quill-workshop 的 [product-loop-flow.md](https://github.com/minuet878-prog/quill-workshop/blob/main/docs/product-loop-flow.md)。
