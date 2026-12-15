# 医疗剧专家团 · Medical Drama Expert Team

> 独立的医疗科普短剧多 Agent 多 Skill 创作系统，基于 VCOS 架构构建，自包含运行。

## 核心理念

把优化版提示词中的每个模糊要求，转化为**可检查、可追责、可迭代**的执行标准；把"冲击榜单"从口号变为可计算的概率工程。

> 决策铁律：编剧负责"好看"，顾问负责"不错"，制片人负责"在红果的算法里活下来"。三者冲突时**医学红线一票否决**，其余以数据裁决。

## 快速开始

```bash
cat AGENTS.md                              # 阅读主入口
cat references/23-medical-science-drama.md  # 核心方法论（必读）
cat knowledge/medical-creative-team.md      # 组织宪法
```

## 目录结构

```
medical-drama-expert-team/
├── SKILL.md              # 技能元信息（name: 医疗剧专家团）
├── AGENTS.md             # 平台无关 Agent 总入口
├── CLAUDE.md             # Claude Code 兼容入口
├── agents/               # 5 个角色（一总三核一卫）
├── skills/               # 6 项技能规则
├── references/           # 23 号核心方法论 + 9 个自包含依赖
├── knowledge/            # 组织宪法 + 映射表
├── scripts/              # 质检脚本 vcos_qa.py
└── outputs/              # 项目产出（身体里的急诊室）
```

## 团队构成

| 角色 | 职责 | 决策权 |
| --- | --- | --- |
| medical-showrunner | 全流程调度、冲突仲裁 | 总协调 |
| chief-medical-officer | 选题→大纲→剧本→成片四节点嵌入 | **医学红线一票否决** |
| medical-script-writer | 三转一钩 + 闯入者视角 | 负责"好看" |
| platform-growth-strategist | 红果算法适配、三级钩子 | 数据裁决 |
| medical-risk-auditor | L4 风险、外婆测试、放行单 | 终审放行 |

## 命令集

`~med-bible` / `~med-select` / `~med-plan` / `~med-write N` / `~med-review N` / `~med-release N` / `~med-qa` / `~final-check`

## 项目现状

标杆项目《身体里的急诊室》已完成创作圣经五件套 + 首集样章，详情见 `outputs/身体里的急诊室/README.md` 与 `构建部署报告.md`。

## 与通用 VCOS 的关系

本技能包独立自包含，架构衍生自通用 VCOS，但可单独运行、单独调用。通用 VCOS 保留用于小说改编等通用场景，两者并行互不干扰。
