---
date: 2026-12-30
author: agent:antigravity
workpackages: [WP-0003]
---

# 2026-12-30 支持自动查找独立安装版与 PATH 中的 Codex CLI

## 本次目标

解决实机启用「实时选招推荐」时提示“未找到 npm 版 Windows x64 Codex CLI”的问题，使微端无需额外配置即可识别本机独立安装版 Codex CLI。

## 完成了什么

- 修改 [CodexBattleAdvisor.cs](../../../src/Mimi/MxClient/Core/Combat/CodexBattleAdvisor.cs)：将 `Executable` 改为 `ResolveExecutable()`，依次查找：
  1. 原 npm 全局包路径（`%APPDATA%\npm\node_modules\@openai\codex\node_modules\@openai\codex-win32-x64\vendor\x86_64-pc-windows-msvc\bin\codex.exe`）；
  2. 独立安装版路径（`%LOCALAPPDATA%\Programs\OpenAI\Codex\bin\codex.exe`）；
  3. 环境变量 `PATH` 中的 `codex.exe`；
  4. 均不存在时回退原 npm 路径，保持原有报错行为不变。
- 重新编译 `Mimi.sln`（Release）与 `Mimi.csproj`（Debug），均 0 警告 0 错误。
- 运行 `CombatRecoveryChecks --advice` 全量通过。

## 验证情况

本地验证（`verified_local`）：确认本机 `codex --version` 为 `codex-cli 0.172.0`，Release/Debug 编译通过且 `CombatRecoveryChecks --advice` 全部通过；待负责人实机重启微端测试「AI推荐」开关与实战响应。

## 遇到的问题与决定

- 无阻塞；未改动 `AdviceProviders.cs` 报错文案与外部终端协议，确保与上游兼容。

## 交接：下一步

- 负责人重新启动 `src/Mimi/bin/Release/net8.0-windows/奶龙微端78.91.exe`，实机验证启用「AI推荐」。
