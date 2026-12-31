# 本地构建基线登记表

> 用于追踪 `Test-ModuleMigration.py` 与离线检查所用的可信构建基线。只记提交哈希、配置和相对/占位路径，不提交二进制产物，不写个人绝对路径。

| 编号 | 日期 | 提交哈希 | 范围（公开子集 / 完整主程序） | 说明 | 状态 |
| --- | --- | --- | --- | --- | --- |
| BLD-0001 | 2026-12-29 | `93b81c8` | 公开子集（`ReplayVideoWorker` + `tools/ProjectInventory`） | .NET 8 SDK `8.0.428`（Release），0 警告 0 错误；主程序缺少私有 `dependencies/` 与 `data/` | 已验证（公开子集） |
| BLD-0002 | 2026-12-30 | `93b81c8` | 完整主程序（`Mimi.sln` Release + Debug） | 本地归位私有依赖与内嵌资源（已 `.gitignore` 隔离），0 警告 0 错误，生成 `src/Mimi/bin/Release/net8.0-windows/奶龙微端78.91.exe` | 已验证（本地离线通过，待实机测试） |
| BLD-0003 | 2026-12-31 | `5ff3875`（合入 `custom`） | 完整主程序（`Mimi.sln` Release + Debug） | 合入上游 DeepSeek 选招、API Key 录入、自动匹配与论坛/新宠 Skill，保留 Codex 自动查找，0 警告 0 错误 | 已验证（本地离线通过，待实机测试） |
