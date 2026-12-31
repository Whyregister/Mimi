# 实验与离线验证登记表

> 记录离线回归测试、对线模拟（`CombatRecoveryChecks`、`Simulate-Battle.ps1`）与双路 AI 回放验证结果。

| 编号 | 日期 | 关联工作包 | 命令 / 场景 | 基线提交 | 结果摘要 | 日志 |
| --- | --- | --- | --- | --- | --- | --- |
| EXP-0001 | 2026-12-29 | WP-0001 | `py -3 tools/memory.py check` | `93b81c8` | 通过（0 错误，0 提醒，4 工作包 / 2 ADR） | [日志](../worklog/2026/2026-12-29-antigravity-fork-and-memory-bootstrap.md) |
| EXP-0002 | 2026-12-29 | WP-0002 | `dotnet build ReplayVideoWorker -c Release` + `tools/ProjectInventory` | `93b81c8` | 通过（0 警告 0 错误；最新盘点 76 测试工程 / 16 工具工程） | [日志](../worklog/2026/2026-12-29-antigravity-dotnet8-sdk-and-build-check.md) |
| EXP-0003 | 2026-12-30 | WP-0002 | `dotnet build Mimi.sln -c Release` + `CombatRecoveryChecks --advice` | `93b81c8` | 全量通过（Release/Debug 均 0 警告 0 错误；56 双向局面 + 650 威胁/路由 + 430 实时推荐 + 双路并发取消通过） | [日志](../worklog/2026/2026-12-30-antigravity-first-release-build.md) |
| EXP-0004 | 2026-12-31 | WP-0003 | 合并上游 `5ff3875` 后重编 + `CombatRecoveryChecks --advice` | `5ff3875` | 全量通过（Release/Debug 0 警告 0 错误；56 双向局面 + 675 威胁/路由 + 544 实时推荐 + 双路并发取消通过） | [日志](../worklog/2026/2026-12-31-antigravity-merge-upstream-deepseek-automatch.md) |
