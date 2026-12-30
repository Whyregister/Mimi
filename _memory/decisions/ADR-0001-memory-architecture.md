---
id: ADR-0001
title: 采用仓库内纯 Markdown 分层记忆架构
status: accepted
date: 2026-12-29
deciders: [human:项目负责人, agent:antigravity]
supersedes: []
superseded_by:
---

# ADR-0001 采用仓库内纯 Markdown 分层记忆架构

## 背景

本项目（Mimi / `rockfight`）体量较大（39 万行 C#，涵盖桌面宿主、战斗领域、双路 AI 建议与内嵌 Skill、离线回放与 42+ 检查工程），需要支持跨会话、跨 Agent、跨机器的持续迭代与稳定交接。

## 决策

1. 所有项目共享记忆放在仓库的 `_memory/` 目录下，格式为纯 Markdown + 简单 frontmatter，通过 Git 同步。
2. 以 [AGENTS.md](../../AGENTS.md) 作为唯一的 Agent 规则入口；`CLAUDE.md`、`GEMINI.md` 只负责指向它。
3. 按变化频率分层：稳定层（总纲、术语、ADR）、状态层（状态快照、路线图、工作包）、过程层（只追加的工作日志）、资产层（构建基线、Skill 登记、实验验证）、待决层（`open-questions.md`）。
4. 工作以工作包为单位，一个工作包一个文件，带认领字段；**`status` 与 `verification` 分开记录**。
5. 看板索引（`workpackages/INDEX.md`、`decisions/INDEX.md`）由 [tools/memory.py](../../tools/memory.py) 自动生成并校验格式与站内链接；脚本仅依赖 Python 标准库。

## 理由

- 纯文件、零外部服务：不绑定特定 Agent 产品，换机只需 `git clone`。
- 单工作包单文件 + 只追加日志，降低并行与合并上游代码时的冲突面。
- 与负责人此前项目（`shwayjeen` / `MemoryBase`）的记忆体系保持一致，减少切换成本。
- 状态与验证分离，避免把“代码改完”或“公开子集可编译”误判为“实机验证通过”。

## 后果

- 每次会话收尾必须追加工作日志、更新工作包与状态快照，并运行 `py -3 tools/memory.py check`。
- 同步 `upstream/main` 时，仓库根目录新增的 `AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`_memory/`、`tools/memory.py` 与上游文件几乎无重叠，冲突风险极低。

## 备选方案

- 仅使用会话级临时文档或外部记忆服务：跨会话、跨工具复用困难，不采用。
- 单一大文件记录进度：随着战斗规则和 Skill 调优增多会迅速膨胀且难以维护，不采用。
