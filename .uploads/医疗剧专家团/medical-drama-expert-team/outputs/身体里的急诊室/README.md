# 《身体里的急诊室》项目

> 医疗科普短剧 ｜ 120 集 ｜ 6 季 × 20 集 ｜ 目标：红果/抖音热播榜前十 S++

## 项目简介

每集以一个"闯入者"（馒头、牛肉、细菌、药片、酒精、异物）的视角进入人体，用 90–120 秒完成一次"微观灾难—医学解析—化险为夷"的完整叙事。对标红果 2026 榜单趋势：情绪克制、靠内容留人的作品正在取代狗血投流模式。

## 创作团

本项目由独立技能包 **医疗剧专家团**（一总三核一卫，基于 VCOS 架构构建）承接：

| 角色 | Agent | 职责 |
| --- | --- | --- |
| 医疗内容总监 | `medical-showrunner` | 全流程调度、冲突仲裁 |
| 首席医学顾问 | `chief-medical-officer` | 四节点嵌入，医学红线一票否决 |
| 医疗科普编剧 | `medical-script-writer` | 三转一钩 + 闯入者视角 |
| 平台增长策略师 | `platform-growth-strategist` | 红果算法适配、数据裁决 |
| 医学风险审核官 | `medical-risk-auditor` | L4 风险、外婆测试、放行单 |

> 决策铁律：编剧负责"好看"，顾问负责"不错"，制片人负责"活下来"。冲突时医学红线一票否决，其余数据裁决。

## 目录结构

```
身体里的急诊室/
├── .agent-state.json          # Agent 上下文状态
├── README.md                  # 本文件
├── bible/                     # 创作圣经（五件套）
│   ├── 00-创作圣经总纲.md
│   ├── 01-120集知识地图.md
│   ├── 02-角色设定卡.md
│   ├── 03-口语化医学表达对照库.md
│   ├── 04-每集标准结构模板.md
│   └── 05-S++质检清单.md
├── planning/                  # 选题会纪要、钩子设计表、进度表
├── medical/                   # 医学评级、红线清单、批注、放行单、外婆测试
├── scripts/                   # 剧本 ep<N>.md
├── review/                    # 审核记录
├── qa/                        # 质检与数据判定
└── logs/                      # Agent 执行日志
```

## 生产流程

```
~med-bible → ~med-select → ~med-plan → ~med-write N → ~med-review N → ~med-release N
                                    ↓ 每 10 集
                                 ~med-qa → ~final-check
```

详细流程见 `AGENTS.md` 医疗剧专家团命令集，组织宪法见 `knowledge/medical-creative-team.md`，方法论见 `references/23-medical-science-drama.md`。

## 新人上手路径

1. 读 `bible/00-创作圣经总纲.md` 了解全局
2. 查 `bible/01-120集知识地图.md` 确定本集知识点/误区/红线
3. 查 `bible/02-角色设定卡.md` 确定闯入者性格
4. 查 `bible/03-口语化医学表达对照库.md` 确认用语
5. 套用 `bible/04-每集标准结构模板.md` 写剧本
6. 对照 `bible/05-S++质检清单.md` 七项自检
7. 交 CMO（L1–L3）与风险审核官（L4 + 外婆测试）双签放行
