---
updated: 2026-12-29
---

# 项目总纲（稳定层）

> 本文件变化很少。修改目标、范围或关键约束之前，需要先有对应的 ADR。

## 1. 名称与来源

- **项目名称**：**Mimi · 奶龙微端 78.91**（本地开发仓库名 `rockfight`）。
- **仓库关系**：`origin` 为个人 Fork 仓库 `Whyregister/Mimi`，`upstream` 为上游仓库 `StarComeCanGrip/Mimi`，初始基线提交为 `93b81c8`。
- **性质与许可**：基于乘物游心「天机微端」恢复与改造的 Windows 桌面微端，用于学习 Windows 桌面开发、对战数据分析与 AI 终端接入，非游戏官方产品。修改后的代码须开源（详见 [README.md](../README.md) 与 [许可与来源说明](../docs/许可与来源说明.md)）。

## 2. 技术栈与工程拓扑

- **运行时与语言**：.NET 8 SDK（[global.json](../global.json) 指定 `8.0.100`）、C# 12、Windows Forms、目标平台 Windows x64。
- **代码规模**：`src/` 下共 3 个生产项目，合计约 1,026 个 `.cs` 文件 / 39 万行（详见 [project-inventory.md](../docs/project-inventory.md)）：
  - [src/Mimi/Mimi.csproj](../src/Mimi/Mimi.csproj)：WinForms 主程序，入口 `MxClient.Startup.ApplicationStartup`。
  - [src/Mimi.Security/Mimi.Security.csproj](../src/Mimi.Security/Mimi.Security.csproj)：原工程引用的安全组件（保持隔离）。
  - [src/ReplayVideoWorker/ReplayVideoWorker.csproj](../src/ReplayVideoWorker/ReplayVideoWorker.csproj)：独立无声视频封装进程（不作为类库引用）。
- **配套资产**：
  - [.agents/skills/mimi-battle-turn/](../.agents/skills/mimi-battle-turn/)：内嵌于主程序的实时选招与全局规划 Skill。
  - [tests/](../tests/)（42+ 离线检查项目）、[tools/](../tools/)（15 个源码恢复与盘点工具 + `memory.py`）、[scripts/](../scripts/)（构建、打包、对局模拟与 AI 适配器）。

```mermaid
flowchart TB
    Live["实时抓包/桥接 Core/Net · Core/Sniff"] --> Round["回合调度与去重 CombatRound"]
    Replay["离线回放 Core/Replay"] --> Round
    Data["7表图鉴与缓存 Core/Data · Core/Resources"] --> State["战斗状态与规则 BattleState · SpiritState · Rules/"]
    Round --> Session["CombatSession · CombatModel"] --> State
    State -->|"只读快照"| UI["WinForms 界面与卡片 UI/GameForm.* · UI/BattleAssistant"]
    State -->|"只读投影"| AI["本地预测与双路 AI BattleAdvisor · AdviceSession"]
    State -->|"仅实时正常结算"| Exp["本地经验库 BattleExperienceStore"]
```

## 3. 核心业务域（详表见 [business-requirements.md](../docs/business-requirements.md)）

| 域 | 编号 | 关键模块 |
| --- | --- | --- |
| 启动与桌面宿主 | H01–H08 | `ApplicationStartup`、`UI/GameForm.*`、`ClientSurfaceForm`、`UI/Theme`、`UI/Wallpaper` |
| 资料表与图片缓存 | D01–D02 | `Core/Data`（`DataStore`、`GameData`）、`Core/Data/Update`、`Core/Resources` |
| 队伍、装备与例程 | P01–P05 | `Core/Pet`（`TeamPlanStore`、`EquipRunner`）、`Core/Behavior`（`HealPolicy`、`RoutineGuard`） |
| 战斗领域与结算 | B01–B15 | `Core/Combat`（`CombatRound`、`CombatSession`、`CombatModel`、`State/`、`Settlement/`、`Rules/`、`Recovered/`） |
| 战斗显示与播报 | V01–V03 | `UI/BattleAssistant`、`UI/Rendering`、`Core/Combat/BattleAssistant`、`BattleBroadcast` |
| 双路 AI 与经验库 | A01–A04 | `BattleAdvisor`、`BattleForecast`、`BattleAccuracy`、`AdviceSession`、`CodexBattleAdvisor`、`AdviceActionGate` |
| 回放与视频录制 | R01–R04 | `Core/Replay`、`Core/Media`、`ReplayVideoWorker`、`content/replay-video` |
| 隔离与隐私边界 | X01–X04 | `LocalTestPrivacy`、`Core/Server`、`Core/Chat`、`Core/Update`、`Core/Motorcade` |

## 4. 关键约束与架构不变量

1. **构建边界**：公开源码不含 `dependencies/` 外部 DLL、品牌图标、加密运行时资源、游戏数据库（`content/data`、`content/protocol/combat/data`）与 SWF。可独立构建 `ReplayVideoWorker` 与独立工具，完整构建主程序需本机补齐依赖与资料（不入 Git）。
2. **隐私与合规边界（[ADR-0002](decisions/ADR-0002-upstream-sync-and-privacy-boundary.md)）**：旧运营方联网服务维持关闭；绝不提交本机账号、证书、日志、抓包、对局回放或私有资源。
3. **渐进迁移铁律（详见 [migration-architecture.md](../docs/migration-architecture.md)）**：
   - 一次只切换一个状态的写入方；不同时运行两套实战结算，修改结算前须核对 `CombatRound` 与 `CombatSession` 两条入口。
   - **未知不等于零**：PP、速度、防控余回合、血脉状态必须区分「未知 / 估算 / 确知」。
   - **绘制只读**：`UI/BattleAssistant` 与 `UI/Rendering` 只消费快照，严禁在重绘/布局阶段推进状态。
   - **锁外通知**：快照、图鉴重载、图片回调在锁外派发。
4. **双路 AI 与 Skill 约束（详见 [AI终端接入.md](../docs/AI终端接入.md)）**：
   - 实时端（`turn`）与全局端（`strategy`）通过 `%LOCALAPPDATA%\Mimi\advice.json` 独立接入或回退内置 Codex CLI。
   - Skill 规则编译期嵌入 `Mimi.csproj`；修改后需重编主程序，新增资料须同步注册 `EmbeddedResource`。
   - 联动操作受 `AdviceActionGate` 门控：每回合最多 1 次常规点选、补位按阵亡槽位去重、回放/失焦/估算 PP 禁止执行。

## 5. 协作方式

- 多 Agent / 多机器通过 Git 仓库共享 `_memory/` 记忆，按工作包（WP）认领推进，规则见 [AGENTS.md](../AGENTS.md)。
