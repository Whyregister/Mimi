# 对战 Skill 资料登记表

> 同步追踪 `.agents/skills/mimi-battle-turn/` 下的规则文件与 [src/Mimi/Mimi.csproj](../../src/Mimi/Mimi.csproj) 的 `EmbeddedResource` 登记。修改后须重编主程序并重启微端。

| 类别 | 键 / 编号 | 文件路径 | `Mimi.csproj` 逻辑名 | 备注 |
| --- | --- | --- | --- | --- |
| 主规则 | `SKILL` | `.agents/skills/mimi-battle-turn/SKILL.md` | `Mimi.BattleTurnSkill` | 通用选招、天气、控杀、命中/闪避 |
| 全局规划 | `strategy` | `.agents/skills/mimi-battle-turn/references/strategy.md` | `Mimi.BattleTurnSkill.strategy` | 输出 ≤120 字单行 JSON `plan` |
| 连招库 | `combos` | `.agents/skills/mimi-battle-turn/references/combos.json` | `Mimi.BattleTurnSkill.combos` | 前台 `Combos` + 后排 `SwitchLines` |
| 种族专精 | 15 只核心宠 | `.agents/skills/mimi-battle-turn/references/*.md` | `Mimi.BattleTurnSkill.<SpeciesId>` | 2579/2661/2792/2908/3004/3147/3244/3250/3300/3338/3362/3443/3446/3447/3448 |
| 通用技能 | `move-*` | `.agents/skills/mimi-battle-turn/references/move-*.md` | `Mimi.BattleTurnSkill.%(Filename)` | 1429/1540/1768/3022（通配嵌入） |
| 后排提示 | `reserve-*` | `.agents/skills/mimi-battle-turn/references/reserve-*.md` | `Mimi.BattleTurnSkill.%(Filename)` | 3244 俄尔普斯（通配嵌入） |
| 天气 | `weather-13` | `.agents/skills/mimi-battle-turn/references/weather-13.md` | `Mimi.BattleTurnSkill.weather-13` | 血月天气 |
