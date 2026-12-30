---
id: ADR-0002
title: 确立上游同步、开源合规与隐私构建边界
status: accepted
date: 2026-12-29
deciders: [human:项目负责人, agent:antigravity]
supersedes: []
superseded_by:
---

# ADR-0002 确立上游同步、开源合规与隐私构建边界

## 背景

本仓库是 `StarComeCanGrip/Mimi` 的个人 Fork（`Whyregister/Mimi`）。上游项目明确规定：修改后的代码须开源；公开源码包不包含第三方二进制依赖、加密运行时资源、游戏数据库与 SWF，也不得提交任何本机账号、证书、抓包、回放与日志。

## 决策

1. 保留双远程配置：`origin` 指向 `Whyregister/Mimi`，`upstream` 指向 `StarComeCanGrip/Mimi`，以便按需拉取上游更新。
2. 严守隐私与开源边界：绝不将本机账号配置、证书、日志、抓包、对局回放、私有运行资源、`dependencies/` 第三方 DLL 或 `content/data` 游戏数据库提交到 Git；记忆文件中不出现个人绝对路径。
3. 保持上游既有的隔离策略（X01–X04）：不重新启用已关闭的运营方验证、心跳、聊天、上传、自动更新等旧服务。
4. 本地如需补齐私有运行依赖以构建完整 `Mimi.exe`，须存放在被 `.gitignore` 忽略的路径或仓库外目录，仅在 [_memory/registry/builds.md](../registry/builds.md) 登记脱敏基线信息。

## 理由

- 遵守原作者与上游维护者的开源及许可要求，避免泄露个人凭证或分发未授权二进制资产。
- 降低与 `upstream/main` 同步时的冲突与污染风险。

## 后果

- 在纯公开源码环境下，仅能直接构建 `ReplayVideoWorker` 与独立工具，完整构建与实机验证需依赖本地额外准备的运行环境（见 WP-0002）。

## 备选方案

- 将完整运行目录与第三方依赖一并提交到私有仓库：违反上游开源边界且仓库体积膨胀、存在隐私泄露风险，不采用。
