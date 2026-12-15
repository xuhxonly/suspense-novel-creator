# Agent-Skill-Reference 映射关系 · 医疗剧专家团

生成时间：2026-11-30（独立技能包建立）

## 概览统计

- **Agents**：5 个（一总三核一卫）
- **Skills**：7 项
- **References**：10 个（1 核心方法论 + 9 自包含依赖）

## 完整映射表

### Agent → Skills 映射

| Agent | Skills | 决策权 | 状态 |
|-------|--------|--------|------|
| medical-showrunner | comic-image-generation-skill（主责；其余直接读 23, medical-creative-team.md） | 总协调 | ✅ 使用中 |
| chief-medical-officer | medical-fact-check-skill, medical-redline-skill, medical-expression-skill | **医学红线一票否决** | ✅ 使用中 |
| medical-script-writer | medical-script-writing-skill, medical-expression-skill | 负责"好看" | ✅ 使用中 |
| platform-growth-strategist | hongguo-platform-skill | 数据裁决 | ✅ 使用中 |
| medical-risk-auditor | medical-risk-review-skill, medical-expression-skill, comic-image-generation-skill（复核抽检） | 终审放行 | ✅ 使用中 |

### Skills 使用状态

| Skill | 使用 Agent | References | 状态 |
|-------|-----------|------------|------|
| medical-fact-check-skill | chief-medical-officer | 00, 23 | ✅ 使用中 |
| medical-redline-skill | chief-medical-officer | 00, 23 | ✅ 使用中 |
| medical-expression-skill | chief-medical-officer, medical-script-writer, medical-risk-auditor | 00, 23 | ✅ 使用中 |
| medical-script-writing-skill | medical-script-writer | 00, 03, 14, 23 | ✅ 使用中 |
| medical-risk-review-skill | medical-risk-auditor | 00, 05, 23 | ✅ 使用中 |
| hongguo-platform-skill | platform-growth-strategist | 00, 19, 23 | ✅ 使用中 |
| comic-image-generation-skill | medical-showrunner（主责）, medical-risk-auditor（复核抽检） | 19, 23 | ✅ 使用中 |

### References 使用状态

| Reference | 类型 | 被引用 | 状态 |
|-----------|------|--------|------|
| 23-medical-science-drama.md | 核心方法论 | 全部 6 个 Skill | ✅ A 级必读 |
| 00-first-principles.md | 自包含依赖 | 全部 6 个 Skill | ✅ 使用中 |
| 02-episode-architecture.md | 自包含依赖 | 23 | ✅ 使用中 |
| 03-script-writing-standard.md | 自包含依赖 | medical-script-writing, 23 | ✅ 使用中 |
| 04-review-gates.md | 自包含依赖 | 23 | ✅ 使用中 |
| 05-compliance-boundaries.md | 自包含依赖 | medical-risk-review, 23 | ✅ 使用中 |
| 14-story-psychology.md | 自包含依赖 | medical-script-writing, 23 | ✅ 使用中 |
| 19-micro-drama-storyboard-system.md | 自包含依赖 | hongguo-platform, comic-image-generation | ✅ 使用中 |
| 21-agent-logging-standard.md | 自包含依赖 | 全部 Agent | ✅ 使用中 |
| index.md | 索引 | references 导航 | ✅ 使用中 |

## 决策机制

```
编剧负责"好看" ─┐
顾问负责"不错" ─┼→ 冲突时：医学红线一票否决（CMO），其余数据裁决（策略师）
制片负责"活下来"─┘
```

> 医学风险审核官与 CMO 联合签发医学放行单，任一未签字不得上线。

## 自包含性验证

本技能包所有依赖均已包含在自身 `references/` 目录内，运行时不依赖通用 VCOS 技能包。

```bash
# 检查所有 skill 的 references 引用是否都存在于本包
for ref in $(grep -rhoE '[0-9]{2}[a-z]?-[a-z-]+\.md' skills/ references/23-medical-science-drama.md | sort -u); do
  [ -f "references/$ref" ] || echo "缺失: $ref"
done
```
