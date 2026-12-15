# 發佈新版 / Releasing

1. 修改 skill。/ Change the skills.
2. 把 `.claude-plugin/plugin.json` 的 `version` 加一（例如 1.0.0 → 1.0.1；新增 skill 用 1.1.0）。沒改版號，已安裝的人不會收到更新。/ Bump `version` in `.claude-plugin/plugin.json`; installed users don't get changes without it.
3. 驗證 / Validate: `claude plugin validate --strict .`
4. commit、push，再打 tag / Commit, push, then tag: `claude plugin tag --push`
5. 在 GitHub 的 Releases 用這個 tag 建立 Release，寫幾行這版改了什麼。/ Create a GitHub Release from the tag with a short changelog.
