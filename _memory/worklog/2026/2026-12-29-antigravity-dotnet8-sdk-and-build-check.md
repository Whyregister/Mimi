---
date: 2026-12-29
author: agent:antigravity
workpackages: [WP-0002]
---

# 2026-12-29 安装 .NET 8 SDK 与公开子集构建验证

## 本次目标

核查本机编译环境，补装缺失的 .NET 8 SDK，并验证公开源码可构建子集（`ReplayVideoWorker` 与 `tools/ProjectInventory`）。

## 完成了什么

- 核查本机环境：已有 Python 3.12.10、Node.js、Codex CLI 与 `winget`，原仅有 .NET 6/7 Runtime、缺失 .NET 8 SDK。
- 按负责人选择（方案 B），通过 `winget install Microsoft.DotNet.SDK.8` 在系统默认目录安装 **.NET SDK 8.0.428 (x64)**。
- 执行 `dotnet build src/ReplayVideoWorker/ReplayVideoWorker.csproj -c Release`：构建通过（0 警告、0 错误）。
- 执行 `dotnet run -c Release --project tools/ProjectInventory`：运行通过，核对到最新 `tests` 工程数为 76、`tools` 工程数为 16（较旧版 `docs/project-inventory.md` 中的 42 / 15 有增长）。
- 更新 `WP-0002`、`_memory/registry/builds.md`、`_memory/registry/experiments.md` 与 `_memory/01-status.md`。

## 验证情况

本地验证（`verified_local`）：`dotnet --list-sdks` 确认 `8.0.428` 就绪，`ReplayVideoWorker` Release 构建与 `ProjectInventory` 实测通过；`py -3 tools/memory.py check` 校验通过。主程序 `Mimi.csproj` 因缺少公开包未包含的私有 `dependencies/` 与 `content/data`，尚未执行完整构建。

## 遇到的问题与决定

- 无阻塞；`C:\Program Files\dotnet\sdk\8.0.428` 安装后即被全局 `dotnet` 命令识别。

## 交接：下一步

- 与负责人确认是否在本机补齐私有运行依赖与 `data/` 图鉴以跑通 `Mimi.csproj` 与 `CombatRecoveryChecks --advice`。
- 若暂不需要完整构建，可将 `WP-0002` 收尾并转入 `WP-0003`（双路 AI 与对战 Skill 调优）。
