---
date: 2026-12-29
author: agent:antigravity
workpackages: [WP-0001]
---

# 2026-12-29 Fork 建库、源码梳理与项目记忆架构搭建

## 本次目标

1. 将上游仓库 `StarComeCanGrip/Mimi` Fork 到 `Whyregister/Mimi` 并克隆至本地工作区。
2. 通读项目介绍、业务验收清单、迁移架构、模块盘点、AI 接入文档与 `mimi-battle-turn` Skill。
3. 参照既有的仓库内纯 Markdown 分层记忆规范，搭建本项目专属的 `AGENTS.md`、`_memory/` 与 `tools/memory.py`。

## 完成了什么

- 通过 `gh repo fork StarComeCanGrip/Mimi --clone -- .` 完成 Fork 与克隆，基线提交为 `93b81c8`，配置 `origin`（`Whyregister/Mimi`）与 `upstream`（`StarComeCanGrip/Mimi`）。
- 梳理了 `Mimi.sln`、`src/Mimi/Mimi.csproj`、`docs/`、`Core/Combat` 与 `.agents/skills/mimi-battle-turn/`，提炼出 7 大业务域、11 个已完成迁移批次、双路 AI 协议及 4 条核心架构不变量。
- 创建根级 Agent 入口：[AGENTS.md](../../../AGENTS.md)、[CLAUDE.md](../../../CLAUDE.md)、[GEMINI.md](../../../GEMINI.md)。
- 创建校验与索引脚本：[tools/memory.py](../../../tools/memory.py)（仅用 Python 标准库，支持 URL 解码后的中文相对路径链接校验）。
- 创建 `_memory/` 全套分层文件：
  - 稳定层：`00-project-brief.md`、`glossary.md`、`ADR-0001`、`ADR-0002`
  - 状态层：`01-status.md`、`02-roadmap.md`、`WP-0001`～`WP-0004`
  - 过程层：本工作日志
  - 资产层：`registry/README.md`、`builds.md`、`skills.md`、`experiments.md`
  - 待决层与模板：`open-questions.md`、`templates/{adr,worklog,workpackage}.md`

## 验证情况

本地验证（`verified_local`）：运行 `py -3 tools/memory.py check`，校验所有必需文件、frontmatter 字段、状态/验证值、日期一致性与 Markdown 站内链接，并自动生成 `workpackages/INDEX.md` 与 `decisions/INDEX.md`。

## 遇到的问题与决定

- **决定（ADR-0001）**：沿用纯 Markdown 分层记忆 + `tools/memory.py` 校验体系，确保跨 Agent 与跨机器协作零外部依赖。
- **决定（ADR-0002）**：严格遵守上游开源与隐私边界，不在 Git 与记忆文件中写入私有依赖、游戏数据库或个人绝对路径。
- **脚本适配**：因上游 `README.md` 与 `docs/` 包含中文文件名链接，在 `tools/memory.py` 中对链接目标增加 `urllib.parse.unquote` 处理，避免中文 URL 编码误报断链。

## 交接：下一步

- 负责人确认 [open-questions.md](../../open-questions.md) 中的后续优先级（本机构建依赖、AI 终端选型、改造重点）。
- 按需将本次新增的记忆架构文件提交并推送到 `origin/main`，随后认领 WP-0002 或 WP-0003。
