---
updated: 2026-12-29
---

# 项目路线图

按阶段推进；每个阶段的交付物落到具体工作包（见 [workpackages/INDEX.md](workpackages/INDEX.md)）。

## 阶段 0：仓库初始化与记忆架构（M0）

- Fork `StarComeCanGrip/Mimi` 到 `Whyregister/Mimi`，配置 `origin` 与 `upstream`。
- 梳理文档、源码拓扑、核心不变量与近期提交热点。
- 建立 `AGENTS.md` + `_memory/` + `tools/memory.py` 共享记忆体系（WP-0001）。

## 阶段 1：本地构建与离线验证基线（M1）

- 验证本机 .NET 8 SDK 与 Python 3 工具链，跑通 `ReplayVideoWorker` 构建与 `tools/ProjectInventory`。
- 明确本地完整构建所需外部依赖与 `data/` 资料来源（放在仓库外或忽略路径，不入 Git）。
- 建立离线验证基线（`CombatRecoveryChecks --advice` / `--advice-replay`、`Test-ModuleMigration.py`），并在 [registry/builds.md](registry/builds.md) 登记（WP-0002）。

## 阶段 2：双路 AI 接入与对战 Skill 定制（M2）

- 配置并验证 `%LOCALAPPDATA%\Mimi\advice.json` 双路终端（实时 `turn` + 全局 `strategy`）。
- 结合个人常用阵容、配招和实战复盘，调优 [SKILL.md](../.agents/skills/mimi-battle-turn/SKILL.md)、种族专精与 [combos.json](../.agents/skills/mimi-battle-turn/references/combos.json)，同步维护 `Mimi.csproj` 内嵌资源与 [registry/skills.md](registry/skills.md)（WP-0003）。

## 阶段 3：战斗领域与桌面模块演进（M3）

- 沿 [migration-architecture.md](../docs/migration-architecture.md) 路线推进专属宠物规则拆分、命中/闪避与预测模型增强、或桌面 UI/回放体验改进。
- 每次改造保持新旧版本离线对照，定期同步 `upstream/main`（WP-0004）。
