---
id: WP-0001
title: 仓库 Fork、源码盘点与项目记忆架构搭建
status: done
verification: verified_local
owner: agent:antigravity
depends_on: []
milestone: M0
updated: 2026-12-29
---

# WP-0001 仓库 Fork、源码盘点与项目记忆架构搭建

## 目标

将 `StarComeCanGrip/Mimi` Fork 到个人仓库并建立本地仓库，通读文档与源码结构，在仓库内搭建纯 Markdown 分层项目记忆架构与校验脚本。

## 验收标准

- [x] 完成 `StarComeCanGrip/Mimi` → `Whyregister/Mimi` Fork 与本地克隆，配置好 `origin` 与 `upstream`
- [x] 梳理项目介绍、业务验收清单、迁移架构、模块盘点、双路 AI 接入与 `mimi-battle-turn` Skill 结构
- [x] 建立 `AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`_memory/` 全套分层文件与 `tools/memory.py`
- [x] 运行 `py -3 tools/memory.py check` 通过（0 错误）并生成看板索引

## 相关

- [ADR-0001](../decisions/ADR-0001-memory-architecture.md)
- [ADR-0002](../decisions/ADR-0002-upstream-sync-and-privacy-boundary.md)
- [日志 2026-12-29](../worklog/2026/2026-12-29-antigravity-fork-and-memory-bootstrap.md)

## 进展

- 2026-12-29：已完成 Fork、源码盘点、全套记忆文件与 `tools/memory.py` 创建；`py -3 tools/memory.py check` 校验通过（0 错误，0 提醒）。

## 下一步

- 负责人确认 [open-questions.md](../open-questions.md) 中的优先级后，认领 WP-0002 或 WP-0003。
