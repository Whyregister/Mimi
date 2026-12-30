---
updated: 2026-12-30
---

# 待决问题

> 问题解决后，写明结论和去处（ADR 或工作包），再移到“已解决”。

## 未解决

1. **近期改造的核心优先级是什么？**
   - 背景：当前有三条主线——(a) 调优 `mimi-battle-turn` Skill 与双路 AI 终端接入（WP-0003）；(b) 继续推进 `Core/Combat` 战斗引擎/预测迁移（WP-0004）；(c) 桌面 UI / 回放与录屏体验优化。
   - 影响：决定下一阶段首先认领哪个工作包。
2. **双路 AI 采用何种终端组合？**
   - 背景：可使用默认内置 Codex CLI，或通过 `%LOCALAPPDATA%\Mimi\advice.json` 接入其他 CLI / 本地模型 / 自定义适配器（`scripts/advice_adapter.py`）。
   - 影响：影响 WP-0003 的调试与回放验收方式。

## 已解决

- **与上游 `StarComeCanGrip/Mimi` 的同步策略**（2026-12-30 解决）：采用 `git worktree` 双目录双分支隔离——主工作区切至 `custom` 分支承接所有自制改动与项目记忆并推送至 `origin/custom`；同级目录 `../rockfight-upstream` 挂载 `main` 分支作为纯上游镜像，按需 `git fetch upstream` 对比，并用 `cherry-pick` 或 `merge` 吸收所需更新（见 [日志](worklog/2026/2026-12-30-antigravity-custom-branch-and-worktree.md)）。
- **本机是否具备完整运行依赖与 `data/` 图鉴？**（2026-12-30 解决）：已通过本地成品运行包归位第三方 DLL、`content/` 资料与内嵌二进制/图标资源，并在 `.gitignore` 中严格隔离不入 Git；`Mimi.sln`（Release/Debug）与 `CombatRecoveryChecks --advice` 均已跑通（见 [WP-0002](workpackages/WP-0002-local-build-and-verification-baseline.md) 与 [builds.md](registry/builds.md)）。
