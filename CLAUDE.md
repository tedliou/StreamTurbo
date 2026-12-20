# CLAUDE.md

用 [whetstone](https://github.com/tedliou/whetstone) 開發：`/align` → `/specify` → `/implement` → `/deliver`。spec 是 draft PR，不開 issue；用語在 `GLOSSARY.md`，架構決策在 `docs/adr/`。

- 一份 spec 一條分支、一個 PR，目標是 `main`，squash merge，PR 標題用 Conventional Commits。`main` 只能經 PR 改動，必要檢查是 CI 的 `ci` job 與審核閘門 `gate / gate`（Whetstone 的 `docs/gate.md`）。閘門核准後由 auto-merge 合併，session 只把 PR 標成 ready，不自己合併。
- 檢查指令與發版流程在 `CONTRIBUTING.md`。合併就是發版：只有使用者要求發版時才改版號。
- 需要 GPU 或 TouchDesigner 的驗證（`pytest -m gpu`、重建 `touchdesigner/StreamTurbo.tox`、實機測試）在作者的 Windows 電腦上做。TouchDesigner 範例元件只對齊作者目前使用的版本，舊版不維護。

## Compact Instructions

When compacting, the summary must keep:

- The spec PR in progress, its branch, and which tickets are done, partly done or untouched.
- Uncommitted or unpushed work: what changed and whether it passes ruff, pyright and pytest.
- Measured results not yet written to the PR (bench numbers, power limit in force, observations).
- Open questions waiting on the user, and any decision the user gave that is not yet recorded in an ADR or the spec.
- The very next action.

The spec PR, `GLOSSARY.md` and ADRs are the source of truth. The summary points to them by PR number or file name and does not copy their contents.
