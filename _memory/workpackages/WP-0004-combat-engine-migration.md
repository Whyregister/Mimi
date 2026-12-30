---
id: WP-0004
title: 战斗领域与桌面模块渐进迁移
status: todo
verification: none
owner:
depends_on: [WP-0002]
milestone: M3
updated: 2026-12-29
---

# WP-0004 战斗领域与桌面模块渐进迁移

## 目标

遵循 [docs/migration-architecture.md](../../docs/migration-architecture.md) 的渐进迁移原则与不变量，按需推进战斗规则拆分、预测/命中模型增强或桌面宿主体验改进，并保持双版本离线对照通过。

## 验收标准

- [ ] 每次改动前保留可回退的旧版基线并在 [_memory/registry/builds.md](../registry/builds.md) 登记
- [ ] 仅切换单个状态的写入方，同时核对 `CombatRound` 与 `CombatSession` 两条入口
- [ ] 通过对应的 `tests/` 离线检查或 `py -3 tests/Test-ModuleMigration.py` 对照测试

## 相关

- [docs/business-requirements.md](../../docs/business-requirements.md)
- [docs/migration-architecture.md](../../docs/migration-architecture.md)
- [docs/project-inventory.md](../../docs/project-inventory.md)

## 进展

尚未认领（上游已完成 11 个战斗迁移批次，最新基线为 `93b81c8`）。

## 下一步

1. 完成 WP-0002 建立可对照的本地基线。
2. 按实际需求选取具体子模块（专属规则、预测模型或 UI 渲染）拆分子任务或新工作包。
