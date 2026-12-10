# References Index · 医疗剧专家团

本目录是**医疗剧专家团**（Medical Drama Expert Team，独立技能包）的运行时知识层，自包含所有依赖文档。
目标：以最少文档承载最多可执行规则，减少冗余、提高调度稳定性。

## 文档清单（本包实际包含）

### 核心方法论（A 级 - 必读）
1. `23-medical-science-drama.md` — **医疗科普短剧创作方法论**（三转一钩 / 三级钩子 / 四级审核 / 外婆测试 / 胶片质感 / 创作圣经标准）—— 医疗赛道核心，所有 Agent 与 Skill 必读

### 自包含依赖（按需引用）
| 文档 | 用途 | 被引用方 |
| --- | --- | --- |
| `00-first-principles.md` | 第一性原理与目标函数 | 全部 6 个医疗 skill |
| `02-episode-architecture.md` | 分集与情绪曲线系统 | 23 方法论 |
| `03-script-writing-standard.md` | 单集写作标准 | medical-script-writing-skill, 23 |
| `04-review-gates.md` | 业务审核与一致性门控 | 23 方法论 |
| `05-compliance-boundaries.md` | 合规红线与风险分级 | medical-risk-review-skill, 23 |
| `14-story-psychology.md` | 故事心理学（情绪曲线、悬念） | medical-script-writing-skill, 23 |
| `19-micro-drama-storyboard-system.md` | 微短剧分镜两阶段系统 | hongguo-platform-skill |
| `21-agent-logging-standard.md` | Agent 日志记录规范 | 全部 Agent |

## 优先级说明

- **A 级（必读）**：23 号医疗方法论，所有 Agent 和 Skill 必读
- **按需依赖**：由具体 Skill 按其「必读」章节引用

## 使用规则

1. `skills/` 只允许引用本目录文档作为执行依据
2. 每个知识点只在一个位置维护（单一信息源原则）
3. 23 号方法论是医疗赛道特化层，其余为通用底座

## 医疗剧工作流映射

- 创作圣经：`23`, `02`
- 选题评级/红线：`23`, `05`
- 剧本创作（三转一钩）：`23`, `03`, `14`
- 四级医学审核：`23`, `04`, `05`
- 平台适配/钩子：`23`, `19`
- 日志记录：`21`

## 更新记录

- 2026-11-30：医疗剧专家团独立技能包建立，从 VCOS 抽取医疗赛道资产并自包含化
