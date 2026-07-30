# Research Harness — Agentic Engineering 说明书

本仓库用 **SPRC + SPARC** 治理 Agent 协作，目标是让初期调研可重复、可审计、可退出。

---

## SPRC 四件套

| 字母 | 含义 | 文件 |
|------|------|------|
| **S** | Spec | `docs/specs/` + SPARC 中的 Spec 步 |
| **P** | PRD | `prd.md` |
| **R** | Rules | `.cursor/rules/*.mdc` |
| **C** | Constitution / Contract | `AGENTS.md` + `00-constitution.mdc` |

SPARC 工作流（Spec → Plan → Architecture → Refine → Complete）由 `10-sparc-workflow.mdc` 强制轻量执行。

---

## 目录职责

```
AI分析项目/
├── AGENTS.md                 # Agent 契约
├── prd.md                    # 阶段 PRD
├── brainstorm.md             # 战略候选（非承诺）
├── readme.md                 # 入口
├── .cursor/rules/            # Cursor 持久规则
└── docs/
    ├── harness.md            # 本文件
    ├── research/             # 调研工件
    ├── specs/                # 用例 Spec
    └── decisions/            # ADR
```

---

## 门禁（Gates）

```mermaid
flowchart LR
    H[M0 Harness] --> D[M1 数据摸底]
    D --> T[M2 追溯探针]
    T --> U[M3 用例+Spec]
    U --> G{E1-E6?}
    G -->|否| D
    G -->|是| P1[Phase 1 POC]
```

详情见 `prd.md` §5 Exit Criteria。

---

## Agent 日常用法（给人类）

1. 新开 Chat 时说：「按 AGENTS.md，完成 `docs/research/xxx`」  
2. 需要找茬时说：「以 Critic Agent 评审这份 Spec」  
3. 决策拍板后说：「写 ADR 记录选择产线/用例」  
4. 阶段切换前：人工勾选 E1–E6，再改 `prd.md` 当前阶段  

---

## 最小可行调研包（MVP Research Pack）

复制模板填写即可：

| 模板 | 目标 |
|------|------|
| `research/_template-interview.md` | 干系人访谈 |
| `research/_template-data-audit.md` | 单系统数据审计 |
| `research/_template-use-case-score.md` | 用例打分 |
| `decisions/ADR-template.md` | 决策记录 |
| `specs/_template-spec.md` | Phase 1 Spec |

---

## 健康检查（每周）

- [ ] open-questions 是否在消化（关闭或升级为 ADR）？  
- [ ] 是否出现范围膨胀（平台/孪生/多工厂）？  
- [ ] 追溯探针是否有新样本？  
- [ ] PRD 开放决策是否有进展？  
