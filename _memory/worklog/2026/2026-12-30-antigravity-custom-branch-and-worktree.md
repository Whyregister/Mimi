---
date: 2026-12-30
author: agent:antigravity
workpackages: [WP-0001, WP-0003]
---

# 2026-12-30 建立 custom 自制分支与上游镜像 git worktree

## 本次目标

确立自制 Fork 与上游 `StarComeCanGrip/Mimi` 的长期同步架构：主工作区切到 `custom` 分支提交自制改动并推送至 `origin/custom`，在同级目录 `../rockfight-upstream` 挂载 `main` 分支作为纯上游只读镜像。

## 完成了什么

- 更新 [_memory/open-questions.md](../../open-questions.md) 与 [_memory/01-status.md](../../01-status.md)，将上游同步策略记为已解决。
- 保持 `main` 停留在纯净上游基线 `93b81c8`，切出 `custom` 分支并将已有改动分为两笔提交（记忆架构与 `.gitignore` 防护；`CodexBattleAdvisor.cs` 自动查找独立版与 PATH 中的 Codex CLI）推送至 `origin/custom`。
- 执行 `git worktree add ../rockfight-upstream main`，建立同级纯上游镜像工作树，方便随时并排对照、审阅上游更新并按需 `cherry-pick` 或 `merge`。

## 验证情况

本地验证（`verified_local`）：`py -3 tools/memory.py check` 0 错误 0 提醒；`git worktree list`、`git status` 与 `git push -u origin custom` 均验证通过，无私有资源进入 Git。

## 遇到的问题与决定

- 无阻塞；后续日常开发统一在 `custom` 分支进行，参考上游更新时在 `../rockfight-upstream` 执行 `git pull --ff-only upstream main` 即可。

## 交接：下一步

- 负责人实机验证 `奶龙微端78.91.exe` 启用「AI推荐」效果，随后继续推进 WP-0003 或 WP-0004。
