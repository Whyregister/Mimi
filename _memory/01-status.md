---
updated: 2026-12-31
updated_by: agent:antigravity
---

# 当前状态快照

> 这里只记录**现在**的状态，控制在一屏左右，内容直接覆写；历史状态从 Git 和 `worklog/` 查。

## 阶段

**阶段 1 完成：完整主程序第一版已编译通过并通过离线 AI 校验**。`Mimi.sln`（Release/Debug）均 0 警告 0 错误生成，`CombatRecoveryChecks --advice` 全量通过（WP-0002 完成），待负责人实机测试。

## 最近进展

- 2026-12-31：同步上游 `5ff3875`（DeepSeek API 选招与 Key 录入弹窗、自动匹配、大量论坛与新宠 Skill 资料及回归测试）至 `rockfight-upstream/main` 并零冲突合入 `custom`；Release/Debug 0 警告 0 错误编通，`CombatRecoveryChecks --advice` 全量通过（675 项路由/威胁 + 544 项实时推荐），见 [日志](worklog/2026/2026-12-31-antigravity-merge-upstream-deepseek-automatch.md)。
- 2026-12-30：确立 `custom` 自制分支 + `../rockfight-upstream`（`main` 上游镜像）的 `git worktree` 双目录同步架构，完成首次提交并推送 `origin/custom`，见 [日志](worklog/2026/2026-12-30-antigravity-custom-branch-and-worktree.md)。
- 2026-12-30：改进 `CodexBattleAdvisor.Executable` 自动查找独立版与 PATH 中的 Codex CLI，重编 Release/Debug 并通过 `CombatRecoveryChecks --advice`（WP-0003 进行中），见 [日志](worklog/2026/2026-12-30-antigravity-codex-cli-autodetect.md)。
- 2026-12-30：完善 `.gitignore` 隔离私有资源路径，从本地成品运行包归位依赖与内嵌资源，完整编通 `Mimi.sln`（Release/Debug 均 0 警告 0 错误）并跑通 `CombatRecoveryChecks --advice`（WP-0002 完成），见 [日志](worklog/2026/2026-12-30-antigravity-first-release-build.md)。
- 2026-12-29：安装 .NET 8 SDK `8.0.428`，验证 `ReplayVideoWorker` Release 构建（0 警告 0 错误）与 `tools/ProjectInventory` 运行通过（WP-0002 进行中），见 [日志](worklog/2026/2026-12-29-antigravity-dotnet8-sdk-and-build-check.md)。
- 2026-12-29：Fork `StarComeCanGrip/Mimi`（基线 `93b81c8`）到 `Whyregister/Mimi` 并克隆至本地；通读文档与核心源码结构，建立 `AGENTS.md`、`_memory/` 与 `tools/memory.py`（WP-0001 完成），采纳 [ADR-0001](decisions/ADR-0001-memory-architecture.md) 与 [ADR-0002](decisions/ADR-0002-upstream-sync-and-privacy-boundary.md)，见 [日志](worklog/2026/2026-12-29-antigravity-fork-and-memory-bootstrap.md)。

## 当前优先事项

1. **WP-0002 本地构建与离线验证基线**：核对本机 .NET 8 / Python 3 环境，先跑通 `ReplayVideoWorker` 与 `ProjectInventory`，明确是否需要补齐主程序本地运行依赖与 `data/`。
2. **WP-0003 AI 终端接入与 `mimi-battle-turn` Skill 调优**：根据实际阵容与配招核对选招规则、连招表与双路 `advice.json` 配置。
3. **WP-0004 战斗引擎与模块渐进迁移**：若涉及源码改造，按 [migration-architecture.md](../docs/migration-architecture.md) 保持双版本对照基线。

## 阻塞与风险

- 实机运行依赖系统已安装的 WebView2 Runtime、Flash ActiveX x64 及兼容抓包驱动，待负责人实机启动 `奶龙微端78.91.exe` 确认。
- 后续具体开发方向（偏重 Skill/AI 调优、还是战斗引擎/UI 改造）待负责人确认（见 [open-questions.md](open-questions.md)）。

## 看板

完整看板见 [workpackages/INDEX.md](workpackages/INDEX.md)，由脚本生成。
