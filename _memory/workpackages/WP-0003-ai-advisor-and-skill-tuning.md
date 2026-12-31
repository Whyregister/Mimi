---
id: WP-0003
title: 双路 AI 终端接入与对战 Skill 调优
status: in_progress
verification: verified_local
owner: agent:antigravity
depends_on: [WP-0001]
milestone: M2
updated: 2026-12-31
---

# WP-0003 双路 AI 终端接入与对战 Skill 调优

## 目标

完成双路 AI 终端（`turn` 实时选招 + `strategy` 全局规划）的接入配置与验证，并结合实战阵容调优 `.agents/skills/mimi-battle-turn/` 规则、种族专精与 `combos.json`。

## 验收标准

- [ ] 明确并验证双路终端方案（内置 Codex CLI 或 `%LOCALAPPDATA%\Mimi\advice.json` 外部适配器）
- [ ] 完成目标阵容对应专精与 `combos.json` 的核对或修订，新增资料同步登记至 [src/Mimi/Mimi.csproj](../../src/Mimi/Mimi.csproj) 与 [_memory/registry/skills.md](../registry/skills.md)
- [ ] 通过 `CombatRecoveryChecks --advice`、`--advice-replay` 或离线对线测试验证变更效果

## 相关

- [docs/AI终端接入.md](../../docs/AI终端接入.md)
- [.agents/skills/mimi-battle-turn/SKILL.md](../../.agents/skills/mimi-battle-turn/SKILL.md)
- [_memory/registry/skills.md](../registry/skills.md)

## 进展

- 2026-12-31：已零冲突合入上游 `5ff3875`（DeepSeek API 选招与 `DeepSeekKeyDialog` 界面录入、自动匹配 `GameForm.AutoMatch`、新增宠物/论坛 Skill 资料），重编 Release/Debug 并通过 `CombatRecoveryChecks --advice`（675 路由/威胁 + 544 实时推荐），见 [日志](../worklog/2026/2026-12-31-antigravity-merge-upstream-deepseek-automatch.md)。
- 2026-12-30：改进 `CodexBattleAdvisor.Executable` 自动查找逻辑（npm 路径 → `%LOCALAPPDATA%\Programs\OpenAI\Codex\bin\codex.exe` → `PATH`），支持本机独立安装版 `codex-cli 0.172.0` 零配置启用；重编 Release/Debug 并通过 `CombatRecoveryChecks --advice`，见 [日志](../worklog/2026/2026-12-30-antigravity-codex-cli-autodetect.md)。

## 下一步

1. 负责人实机重启 `奶龙微端78.91.exe`，验证启用「AI推荐」不再报找不到 Codex CLI，并观察实际出招建议与延迟。
2. 如需改用其他模型/终端，可配置 `%LOCALAPPDATA%\Mimi\advice.json` 或基于 [scripts/advice_adapter.py](../../scripts/advice_adapter.py) 接入。
