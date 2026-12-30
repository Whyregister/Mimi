---
date: 2026-12-30
author: agent:antigravity
workpackages: [WP-0002]
---

# 2026-12-30 归位本地依赖与第一版完整 Release 编译

## 本次目标

在严守 ADR-0002 隐私与开源边界的前提下，从本地成品运行包归位编译所需外部依赖与内嵌资源，编译第一版 `Mimi.sln`（Release）供实机测试，并跑通离线 AI 回归检查。

## 完成了什么

- 在 [.gitignore](../../../.gitignore) 追加本地私有资源与依赖隔离规则（`/releses/`、`/dependencies/`、`/content/{assets,data,game_swf,protocol,runtimes}/`、`/src/Mimi/app.ico`、`/src/Mimi/Branding/`、`/src/Mimi/Resources/Runtime/` 与 `Mimi.Security` 两份内嵌二进制资源），确认 `git status` 零泄露。
- 从本地成品运行包归位 6 份第三方 DLL、`content/` 资料与资源目录，并从 `Mimi.Security.dll` / `Mimi.dll` 提取 10 份内嵌二进制与图标资源至项目预期路径。
- 执行 `dotnet build Mimi.sln -c Release`：0 警告、0 错误（10.56s），生成 `src/Mimi/bin/Release/net8.0-windows/奶龙微端78.91.exe`（及 `Mimi.exe`、`ReplayVideoWorker.exe`、`assets/`、`data/`、`game_swf/`、`replay-video/`、`runtimes/`）。
- 执行 `dotnet build src/Mimi/Mimi.csproj`（Debug，0 警告、0 错误）并运行 `dotnet run --project tests/CombatRecoveryChecks -- src/Mimi/bin/Debug/net8.0-windows --advice`：全量通过。
- 完结 `WP-0002`，更新 `_memory/registry/builds.md`、`_memory/registry/experiments.md`、`_memory/01-status.md` 与 `_memory/open-questions.md`。

## 验证情况

本地验证（`verified_local`）：
- `Mimi.sln` Release 与 Debug 构建均 0 警告 0 错误。
- `CombatRecoveryChecks --advice`：56 个双向局面 + 650 项威胁与专精路由 + 12 次连续取消换局/24 假终端退出 + 双路并发协议 + 430 项实时推荐检查全部通过。
- `py -3 tools/memory.py check` 校验通过。
- 尚未进行实机桌面启动与登录验证（交由负责人实机测试）。

## 遇到的问题与决定

- `CombatRecoveryChecks.csproj` 编译期引用 `src/Mimi/bin/Debug/net8.0-windows/Mimi.dll`，因此补充了一次 Debug 构建后即可正常执行离线检查。

## 交接：下一步

- 负责人实机运行 `src/Mimi/bin/Release/net8.0-windows/奶龙微端78.91.exe` 测试启动、登录、游戏画面与 AI 助手功能。
- 确认后续开发主线后认领 `WP-0003`（双路 AI / Skill 调优）或 `WP-0004`（战斗引擎渐进迁移）。
