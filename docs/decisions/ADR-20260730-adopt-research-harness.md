# ADR-20260730：采用 Research Harness（SPRC + SPARC）治理本项目

| 字段 | 值 |
|------|-----|
| 状态 | Accepted |
| 日期 | 2026-07-30 |
| 决策人 | 项目发起人 |

## Context

项目要从「脑暴」进入可治理的工业 AI 落地。若无 Agent 契约与阶段门禁，易出现范围膨胀（直接上平台）或试点炼狱（无资产化）。

## Options

1. **无正式治理**：靠聊天推进  
2. **完整企业 PMO**：大量流程文档，调研期过重  
3. **Research Harness（SPRC）**：AGENTS + PRD + Rules + 轻量 SPARC + 调研模板  

## Decision

采用选项 3。当前阶段锁定 **Phase 0 初期调研**；实现与训练默认禁止，直至 PRD Exit Criteria E1–E6 满足。

## Consequences

### 正面

- Agent 行为可预期；产出可索引、可评审  
- 与灯塔「价值回溯 + 资产化」一致  

### 负面 / 后续工作

- 需持续维护 open-questions 与 ADR  
- 退出调研进入 POC 时要显式改 `prd.md` / `AGENTS.md` 阶段边界  
