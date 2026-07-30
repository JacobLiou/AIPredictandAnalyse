# 用例优先级

| 字段 | 值 |
|------|-----|
| 状态 | Draft |
| 更新 | 2026-07-30 |
| PRD 验收 | E3 |

评分细则见 `_template-use-case-score.md`。优先分建议：  
`价值*2 + 数据就绪 + 可复制性 - 复杂度 - HITL风险`（各 1–5）。

## 候选池（来自 brainstorm，未锁定）

| 用例 | 轴 | 优先分 | 数据就绪 | 建议 |
|------|----|--------|----------|------|
| 测试失败预测 | Predict | TBD | TBD | 候选 |
| 缺陷根因 Top-N | Diagnose | TBD | TBD | 候选 |
| 工艺漂移检测 | Diagnose | TBD | TBD | 后续 |
| 工艺参数推荐 | Optimize | TBD | TBD | Phase 2+ |
| 测试策略优化 | Optimize | TBD | TBD | Phase 2+ |

## Phase 1 锁定

| 字段 | 值 |
|------|-----|
| 选定用例 | **待决策**（Q002） |
| 优先产线 | **待决策**（Q001） |
| 北极星 KPI | **待决策**（Q006） |
| Spec 路径 | `docs/specs/phase1-*.md`（锁定后创建） |

## 决策记录

锁定后写 ADR，并更新本表与 `open-questions.md`。
