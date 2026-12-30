# AGENTS.md — Mimi（rockfight）项目 Agent 入口

> 适用于任何 AI Agent（Antigravity、Codex、Claude、Gemini、Copilot、Cursor 等）和新加入的成员。
> `CLAUDE.md`、`GEMINI.md` 等文件只负责指向本文件，**规则以本文件为准**。

## 项目一句话

**Mimi（奶龙微端 78.91 / 本地仓库 `rockfight`）** 是 Fork 自 `StarComeCanGrip/Mimi` 的洛克王国 Windows 桌面微端（.NET 8 / C# 12 / WinForms x64），聚焦于**对战状态建模、界面播报、双路 AI 实时选招与全局规划、离线回放与渐进架构迁移**。

## 接手流程（按顺序，不要跳步）

1. 读 [_memory/00-project-brief.md](_memory/00-project-brief.md)：项目总纲，讲目标、架构拓扑、模块边界与核心约束。
2. 读 [_memory/01-status.md](_memory/01-status.md)：当前状态快照，讲现在做到哪、有哪些阻塞。
3. 读 [_memory/workpackages/INDEX.md](_memory/workpackages/INDEX.md)：工作包看板，找到**指派给你的**工作包，或者状态为 `todo` 的工作包。
4. 读该工作包文件，以及它 `depends_on` 中列出的工作包和相关 ADR。
5. 读 [_memory/worklog/](_memory/worklog/) 中与该工作包有关的**最近 1～3 份**日志（文件名带日期，按日期从新到旧读）。
6. 遇到不认识的术语，查 [_memory/glossary.md](_memory/glossary.md)；涉及详细业务验收或迁移细节，查 [docs/business-requirements.md](docs/business-requirements.md) 与 [docs/migration-architecture.md](docs/migration-architecture.md)。

不需要读完全部历史。需要更多背景时，再按需查 `decisions/`、`registry/` 和更早的日志。

## 工作中必须遵守

- **先认领再开工**：在工作包文件中把 `owner` 改成你的标识（例如 `agent:antigravity`、`agent:codex@PC-A` 或 `human:张三`），把 `status` 改成 `in_progress`，更新 `updated`。如果别人已经认领，不要动这个工作包，先找负责人确认。
- **状态与验证分开写**：`status` 记录工作走到哪一步，`verification` 记录验证到什么程度。不要因为“代码写完了”就填 `verified_target`。
- **严守隐私与构建边界（ADR-0002）**：严禁把本机账号配置、证书、密钥、日志、抓包、对局回放、私有运行资源、第三方二进制 DLL 或游戏数据库提交到 Git；记忆文件中不出现个人绝对路径。
- **遵守战斗领域不变量**：
  - 渐进迁移一次只切换一个状态的写入方，不叠加运行 `CombatRound` 与 `CombatSession` 两套实战结算。
  - 未知不等于零（PP、速度、防控余回合、血脉状态区分未知/估算/确知）。
  - UI 布局和重绘（`UI/BattleAssistant`、`UI/Rendering`）只消费只读快照，**严禁在绘制时推进战斗状态**。
  - 修改 `.agents/skills/mimi-battle-turn/` 后需重编主程序生效；新增宠物/技能资料必须同步在 [src/Mimi/Mimi.csproj](src/Mimi/Mimi.csproj) 登记 `EmbeddedResource` 逻辑名。
- **决策写成 ADR**：影响多个工作包、改变架构边界或之后难以回退的选择，写进 `_memory/decisions/`；之后要修改时，写一份新的 ADR 取代旧的，旧的不删。

## 收尾时必须做（离开会话前）

1. 新建工作日志 `_memory/worklog/YYYY/YYYY-MM-DD-<作者>-<主题>.md`，模板见 [_memory/templates/worklog.md](_memory/templates/worklog.md)。日志只追加，已有日志不改。
2. 更新所负责工作包的 `status`、`verification`、`updated`，以及正文中的“进展”和“下一步”。
3. 如果项目整体状态有变化，更新 [_memory/01-status.md](_memory/01-status.md)。
4. 运行 `python tools/memory.py check`（Windows 上可用 `py -3 tools/memory.py check`），这个命令会同时重建索引；通过后再提交。

## 目录速览

```text
AGENTS.md            ← 你在这里（唯一的 Agent 规则入口）
README.md            ← 项目介绍与构建边界
_memory/              ← 项目共享记忆（说明见 _memory/README.md）
tools/memory.py      ← 记忆校验与索引生成（只用 Python 标准库）
docs/                ← 业务验收清单、迁移架构、AI 终端接入与许可说明
src/Mimi/            ← WinForms 主程序、战斗领域、对战助手与 AI 建议
src/Mimi.Security/   ← 原工程安全组件源码（保持隔离）
src/ReplayVideoWorker/ ← 独立视频封装进程
.agents/skills/mimi-battle-turn/ ← 内嵌实时选招与全局规划 Skill
tests/ · scripts/ · tools/ ← 离线检查套件、构建/模拟脚本与维护工具
```

远程仓库：`origin` → `https://github.com/Whyregister/Mimi.git`（个人 Fork），`upstream` → `https://github.com/StarComeCanGrip/Mimi.git`（上游仓库），默认分支 `main`。
