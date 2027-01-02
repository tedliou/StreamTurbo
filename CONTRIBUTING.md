# 參與開發

## 開始之前

- 用語以 [GLOSSARY.md](GLOSSARY.md) 為準，架構決策記在 [docs/adr/](docs/adr/)。
- 錯誤回報與功能建議請開 Issue；維護者用 [whetstone](https://github.com/tedliou/whetstone) 開發，規格寫在 draft Pull Request 裡。
- 錯誤回報請用 Issue 範本，並附上 `streamturbo doctor` 的輸出。

## 開發環境與檢查

開發用的命令見 [README 的開發章節](README.md#開發)。提交前請確認這些都通過（CI 也會檢查）：

```bat
uv run ruff check
uv run ruff format --check
uv run pyright
uv run pytest -m "not gpu"
```

需要 GPU 與真實模型的測試標成 `gpu`，CI 不會執行，請在本機跑 `uv run pytest`。修改 Web Panel 後要重新建置並提交 `src\streamturbo\web_panel`。

## 分支與 Pull Request

- 一個變更一條分支、一個 Pull Request，目標是 `main`。
- `main` 受分支規則保護：只能經 Pull Request 合併，且 CI 的 `ci` 必須通過、分支必須是最新的。合併後的內容就是測過的內容，所以 `main` 上不再重測。合併方式是 squash，所以 Pull Request 標題用英文的 [Conventional Commits](https://www.conventionalcommits.org/)，例如 `feat: …`、`fix: …`、`docs: …`。

## 發布流程

合併就是發布。版本號依照 [Semantic Versioning](https://semver.org/lang/zh-TW/)，公開介面的定義見 [CHANGELOG.md](CHANGELOG.md) 開頭。`v*` tag 受規則保護，發布後無法刪除或移動，發錯版本只能再發下一版修正。

發布用的 Pull Request 一併更新：

- `pyproject.toml` 的 `version`，再執行 `uv lock` 更新 `uv.lock`
- `web/package.json` 的 `version`（`npm version X.Y.Z --no-git-tag-version`）
- `CHANGELOG.md`：把 `[Unreleased]` 的內容移到新版本，並更新底部的比較連結
- `README.md` 安裝與更新章節裡的 tag

合併後，`release` job 發現 `vX.Y.Z` 還沒有 tag，就在合併的 commit 上建立 tag，並以 CHANGELOG 的該版段落建立 GitHub Release。不改版號的合併不會發布。
