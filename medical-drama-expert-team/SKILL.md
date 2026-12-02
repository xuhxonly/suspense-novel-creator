---
name: 医疗剧专家团
description: 医疗剧专家团（Medical Drama Expert Team）—— 独立的医疗科普短剧多Agent多Skill创作系统。以"首席医学顾问(CMO)一票否决 + 四级医学审核 + 外婆测试 + 红果平台数据裁决"为核心，覆盖选题、知识地图、剧本、医学审核、放行、分镜视频化全流程。适用于医疗科普短剧、健康科普视频、人体器官视角剧等医疗题材创作。触发词：医疗剧、医疗科普剧、科普短剧、身体里的急诊室、CMO、医学顾问、外婆测试、红果短剧、医学审核。基于 VCOS 架构独立构建，自包含运行，不依赖通用 VCOS 技能包。
version: 1.0.0
author: 医疗剧专家团
---

# 医疗剧专家团 · Medical Drama Expert Team

> 独立的医疗科普短剧创作操作系统。以医学严谨性为底线、以平台留存为目标，把"要求"转化为可检查、可追责、可迭代的执行标准。

## 一句话定位

> **"身体里的急诊室"**——每集以一个"闯入者"（馒头、牛肉、细菌、药片、酒精、异物）的视角进入人体，用 90–120 秒完成一次"微观灾难—医学解析—化险为夷"的完整叙事。

## 运行入口

1. `./AGENTS.md`：平台无关的 Agent 总入口（推荐，含完整阶段流程与命令集）
2. `./CLAUDE.md`：Claude Code 兼容入口
3. `./SKILL.md`：本文件（技能元信息）

## 组织架构（一总三核一卫）

| 角色 | Agent | 职责 | 决策权 |
| --- | --- | --- | --- |
| 医疗内容总监 | `medical-showrunner` | 全流程调度、冲突仲裁 | 总协调 |
| 首席医学顾问 | `chief-medical-officer` | 选题→大纲→剧本→成片四节点嵌入 | **医学红线一票否决** |
| 医疗科普编剧 | `medical-script-writer` | 三转一钩 + 闯入者视角 | 负责"好看" |
| 平台增长策略师 | `platform-growth-strategist` | 红果算法适配、三级钩子 | 数据裁决 |
| 医学风险审核官 | `medical-risk-auditor` | L4 风险、外婆测试、放行单 | 终审放行 |

> **决策铁律**：编剧负责"好看"，顾问负责"不错"，制片人负责"在红果的算法里活下来"。三者冲突时**医学红线一票否决**，其余以数据测试结果裁决。

## 技能清单（7 项）

| 技能 | 用途 |
| --- | --- |
| `medical-fact-check-skill` | L1 事实 / L2 表述 / L3 操作三级医学核查 |
| `medical-redline-skill` | 医学红线清单 + 一票否决机制 |
| `medical-expression-skill` | 口语化医学表达对照库 + 外婆测试 |
| `medical-script-writing-skill` | 三转一钩 + 闯入者视角剧本创作 |
| `medical-risk-review-skill` | L4 风险核查 + 片尾免责 + 放行单 |
| `hongguo-platform-skill` | 红果平台适配 + 三级钩子 + 数据裁决 |
| `comic-image-generation-skill` | 漫画图片生成最高规范：真实电影胶片彩色质感 + 3D 立体实体材质（全作品独立创作包适用） |

## 命令集

| 命令 | 说明 |
| --- | --- |
| `~med-bible` | 产出/更新《创作圣经》全套资产 |
| `~med-select` | 选题医学评级会 |
| `~med-plan` | 120 集知识地图与 6 季 × 20 集季结构 |
| `~med-write N` | 创作第 N 集剧本（三转一钩 + CMO 批注） |
| `~med-review N` | 医疗四级审核 L1–L4 |
| `~med-release N` | CMO + 风险审核官联合签发医学放行单 |
| `~med-qa` | 医疗专项机械质检（每 10 集一批） |
| `~final-check` | 工作流完成检查 |

## 执行序列

`~med-bible → ~med-select → ~med-plan → ~med-write N → ~med-review N → ~med-release N`（每 10 集插入 `~med-qa`）

## 目录职责

1. `agents/`：5 个医疗角色定义
2. `skills/`：7 项可执行规则
3. `references/`：方法论（23 号为核心，其余为自包含依赖）
4. `knowledge/`：组织宪法、Agent-Skill 映射表
5. `scripts/`：质检脚本（vcos_qa.py，六合一机械质检）
6. `outputs/`：项目产出（当前：身体里的急诊室）

## 运行约束

1. 运行时优先读取 `references/23-medical-science-drama.md`（A 级必读）与 `knowledge/medical-creative-team.md`（组织宪法）
2. 所有产出必须通过四级医学审核（L1–L4）+ 双签放行 + 机械质检
3. 使用 `outputs/{剧本名}/.agent-state.json` 保持 agent 上下文连续性
4. 医学红线一票否决，不可被平台数据裁决覆盖

## 核心资产（已就绪）

- 120 集知识地图（6 季 × 20 集，季末大事件集齐全）
- 口语化医学表达对照库（200 条，9 大系统）
- 角色设定卡（旁白"老医" + 12 位闯入者）
- 每集标准结构模板 + S++ 质检清单
- 首集样章 ep01（流程验证已通过质检）

## 与通用 VCOS 的关系

本技能包**独立自包含**，从 VCOS 架构衍生而来但可单独运行。通用 VCOS 保留为小说改编等通用场景的底座，本技能专注医疗科普短剧赛道。两者可并行存在，互不干扰。
