---
updated: 2026-12-29
---

# 术语表（稳定层）

| 术语 / 标识 | 含义 |
| --- | --- |
| **Mimi / 奶龙微端** | 本项目 Windows Forms 桌面微端，基于「天机微端」恢复与改造，本地仓库名 `rockfight`。 |
| **公开源码包边界** | 公开 Git 仓库仅含允许开源的源码、文档、测试、工具与 Skill，不含第三方 DLL、加密二进制资源、游戏数据库、SWF 与个人配置。 |
| **双路 AI（turn / strategy）** | 实时端（`turn`）负责单回合选招或换宠（输出 `slot` + `reason`），全局端（`strategy`）负责跨回合战术规划（输出 ≤120 字 `plan`），通过 `%LOCALAPPDATA%\Mimi\advice.json` 配置。 |
| **mimi-battle-turn** | 位于 `.agents/skills/mimi-battle-turn/` 的选招与规划 Skill，编译时作为 `EmbeddedResource` 嵌入 `Mimi.csproj`。 |
| **只读快照（BattleSnapshot）** | 战斗领域层向 UI 卡片、播报与 AI 建议输出的不可变投影；消费方严禁在绘制或投影时修改战斗状态。 |
| **两条结算入口** | `CombatRound` 主路径与 `CombatSession`（`DecodeFightResult → Model.ApplyRound → RoundSettled`）；修改结算必须双路径核对且不可叠加运行。 |
| **PP 预扣与对账** | 区分未知、确知、估算与选招后临时预扣（`SkillPpState` + `PpSettlementLedger`）；动作确认、整轮回报、缺报推算按优先级对账，未知不等于零。 |
| **控杀** | 一方前台带硬控或软控阵亡时，补位后紧接的一次对招强制后手（补位本身不消耗该限制），依据 `ControlledFaintRound` 判定。 |
| **续招（隐式 / 显式）** | 跨回合或多段持续生效的技能效果，分别由 `ImplicitContinuationCatalog` / `ImplicitContinuationTracker` 与 `ExplicitContinuationMechanics` 维护。 |
| **MirrorPairs** | 双方全队按非零 `Species` 配对的存活同种宠物原阵位表，用于内战消耗与互废评估。 |
| **Combos / SwitchLines** | `combos.json` 中按前台实际配招匹配的连招路线（`Combos`）与按存活敌宠匹配的后排接场短句（`SwitchLines`）。 |
| **100 号场地** | 特殊内部场地编号：内部评分模型可见其有效状态，但 UI 提示与 AI 局面投影按 B08 规则隐藏。 |
| **AdviceActionGate** | AI 自动联动执行门控：默认手动，联动仅限当前局前台确认，每回合最多 1 次常规点选，阵亡补位按槽位去重，回放/失焦/估算 PP 禁止执行。 |
