# 项目记忆架构说明

本目录是 Mimi（rockfight）项目**唯一的共享记忆**。所有内容都是纯 Markdown，部分文件带 frontmatter，用 Git 同步，不依赖任何 Agent 产品、数据库或某一台电脑。设计依据见 [ADR-0001](decisions/ADR-0001-memory-architecture.md)。

## 分层

| 层 | 文件 | 变化频率 | 写入方式 |
| --- | --- | --- | --- |
| 稳定层 | `00-project-brief.md`、`glossary.md`、`decisions/` | 低 | 修改总纲需要先有 ADR；ADR 只新增，不删除 |
| 状态层 | `01-status.md`、`02-roadmap.md`、`workpackages/` | 中 | 直接覆写为最新状态，旧状态可以从 Git 历史查到 |
| 过程层 | `worklog/` | 高 | **只追加**：每次会话新建一份，不修改旧日志 |
| 资产层 | `registry/` | 中 | 构建基线、实验/回放验证、Skill 专精登记表，按行追加或更新 |
| 待决层 | `open-questions.md` | 中 | 问题解决后写明结论和去处（ADR 或工作包），然后移到“已解决” |

`templates/` 存放模板；`workpackages/INDEX.md` 和 `decisions/INDEX.md` 由 [tools/memory.py](../tools/memory.py) **自动生成，请勿手工编辑**。

## 记忆流向

```mermaid
flowchart LR
    S[会话 / 调试 / 回放实验] --> W[worklog 过程日志]
    W --> P[workpackages 工作包状态]
    P --> T[01-status 全局快照]
    W --> D[decisions ADR]
    D --> B[00-project-brief 总纲]
    S --> R[registry 资产登记]
```

一句话：**先写日志，再更新工作包，最后汇总到状态快照**。重要的选择从日志上升为 ADR，必要时再修改总纲。

## 字段取值

工作包的 `status` 字段：

| 值 | 含义 |
| --- | --- |
| `todo` | 未认领 |
| `in_progress` | 已认领，正在做 |
| `blocked` | 被依赖项或外部条件卡住（正文写明原因） |
| `review` | 做完了，等待评审或验收 |
| `done` | 已通过验收 |
| `dropped` | 已放弃（正文写明原因） |

工作包的 `verification` 字段（与 status 分开记录）：

| 值 | 含义 |
| --- | --- |
| `none` | 未验证 |
| `self_checked` | 作者自己检查过（读代码、跑过小样例） |
| `verified_local` | 在开发环境按验收标准（离线单测/对线测试/校验脚本）测试通过 |
| `verified_target` | 在真实微端运行环境或实机对局中验证通过 |

ADR 的 `status` 字段：`proposed`（提议中）、`accepted`（已采纳）、`superseded`（已被取代，必须填写 `superseded_by`）、`rejected`（已否决）。

## 命名规则

- 工作包：`workpackages/WP-0001-短英文名.md`，编号全局唯一，只增不复用。
- ADR：`decisions/ADR-0001-短英文名.md`，规则同上。
- 日志：`worklog/YYYY/YYYY-MM-DD-<作者>-<主题>.md`。同一天的多次会话在文件名后加 `-2`、`-3`。
- 作者标识：`agent:<产品>@<机器名>` 或 `human:<姓名>`。文件名里用连字符形式，例如 `antigravity`、`codex-pcA`。
- 日期一律使用北京时间，格式为 `YYYY-MM-DD`。

## 写入原则

1. **可追溯**：结论写明依据，例如日志文件、提交哈希、检查命令或实验编号。
2. **区分事实与推测**：未经验证的判断用“推测：”或“待验证：”开头。
3. **补录旧事**时，写明事实发生的日期，不要写成补录当天发生的事。
4. **少而准**：状态快照控制在一屏左右；细节放进工作包或日志，快照里只放链接。
5. **不写私有信息**：不记录本机绝对路径、账号、证书、密钥、抓包和原始回放内容。
