---
id: WP-0002
title: 本地构建环境检查与离线验证基线
status: done
verification: verified_local
owner: agent:antigravity
depends_on: [WP-0001]
milestone: M1
updated: 2026-12-30
---

# WP-0002 本地构建环境检查与离线验证基线

## 目标

验证本机 .NET 8 SDK 与 Python 3 工具链，跑通公开源码可构建子集（`ReplayVideoWorker`、`ProjectInventory`），并明确是否补齐本地私有运行依赖与 `data/` 图鉴以运行完整离线检查。

## 验收标准

- [x] 本机 `dotnet build src/ReplayVideoWorker/ReplayVideoWorker.csproj -c Release` 通过
- [x] 本机 `dotnet run -c Release --project tools/ProjectInventory` 可正常运行并与 [docs/project-inventory.md](../../docs/project-inventory.md) 核对
- [x] 若具备本地私有依赖与 `data/`，跑通 `dotnet build src/Mimi/Mimi.csproj` 与 `CombatRecoveryChecks --advice`
- [x] 将验证结果登记至 [_memory/registry/builds.md](../registry/builds.md) 与 [_memory/registry/experiments.md](../registry/experiments.md)

## 相关

- [ADR-0002](../decisions/ADR-0002-upstream-sync-and-privacy-boundary.md)
- [docs/migration-architecture.md](../../docs/migration-architecture.md)
- [_memory/open-questions.md](../open-questions.md)

## 进展

- 2026-12-30：在 `.gitignore` 严格隔离私有路径后，从本机成品包归位 `dependencies/`、`content/` 及 10 份内嵌二进制/图标资源；`Mimi.sln`（Release）与 `Mimi.csproj`（Debug）均 0 警告 0 错误编通，`CombatRecoveryChecks --advice` 全量通过，见 [日志](../worklog/2026/2026-12-30-antigravity-first-release-build.md)。
- 2026-12-29：已通过 `winget` 在系统默认目录安装 .NET 8 SDK `8.0.428`，并验证 `ReplayVideoWorker`（0 警告 0 错误）与 `tools/ProjectInventory`（最新扫描为 76 个测试工程 / 16 个工具工程）运行通过，见 [日志](../worklog/2026/2026-12-29-antigravity-dotnet8-sdk-and-build-check.md)。

## 下一步

- 负责人实机启动 `src/Mimi/bin/Release/net8.0-windows/奶龙微端78.91.exe` 测试运行效果；随后按需认领 WP-0003 或 WP-0004。
