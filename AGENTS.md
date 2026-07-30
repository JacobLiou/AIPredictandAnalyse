# AGENTS.md — 工业 AI 分析项目 Agent 契约

> 本文件是 Cursor / 外部 Agent 的最高优先级操作合同。  
> 当前阶段：**Phase 0 — 初期调研（Research Harness）**  
> 冲突时优先级：`AGENTS.md` > `.cursor/rules/*` > `prd.md` > `brainstorm.md` > 临时对话

---

## 1. 项目一句话

用工厂**测试数据 + 工艺数据**，落地工业 AI 三大能力：**预测 → 诊断 → 优化**，并避免试点炼狱。

---

## 2. 当前阶段边界（硬约束）

| 允许 | 禁止（未经明确批准） |
|------|----------------------|
| 调研、访谈提纲、数据盘点、用例评分 | 搭生产系统 / 写大规模业务代码 |
| 写/改 docs、PRD、Spec、ADR、规则 | 引入未论证的重型平台（K8s 全栈、数字孪生等） |
| 轻量 POC 设计与验收标准草稿 | 自动改工艺参数、对接真实产线控制 |
| 技术选型对比与风险清单 | 提交含密钥、产线真实敏感数据的文件 |

**退出 Phase 0 的门槛**（全部满足才能进入实现计划）：

1. 选定 1 条优先产线 + 1 个 Phase 1 用例  
2. 主数据追溯链路可回答：「失败 SN → 当时工艺参数」  
3. `prd.md` 成功标准已量化并获人工确认  
4. 至少 1 份已评审 Spec（`docs/specs/`）

---

## 3. Agentic 工作原则

1. **Value Back**：每个产出必须能回溯到 KPI（FPY / 根因 MTTR / 测试节拍 / OEE 等）。  
2. **Evidence over Opinion**：结论需引用调研笔记、数据审计或外部灯塔证据；缺证据则标记 `假设:`。  
3. **SPRC 循环**：Spec → PRD 对齐 → Rules 约束 → Constitution 不越界；实现前走轻量 SPARC（见规则）。  
4. **人在回路（HITL）**：工艺调参、质量结论、对外承诺必须由人确认。  
5. **小步资产化**：调研产出写成可复用模板/评分卡，而非一次性聊天记录。  
6. **一次一事**：单次会话优先完成一个可验收工件（一份审计、一个用例评分、一篇 ADR）。

---

## 4. 标准作业流程（Agent 必循）

```
用户意图
  → 读 AGENTS.md + prd.md（当前阶段）
  → 判断是否越界 Phase 0
  → 查 docs/research / docs/specs / docs/decisions 是否已有答案
  → 按 SPARC 轻量走：Spec/问题定义 → 方案对比(2–3) → 写工件 → 自检
  → 更新相关索引；需要决策时写 ADR 草稿并请用户确认
```

### 会话开场检查清单

- [ ] 当前阶段仍是 Research？  
- [ ] 本次要交付的**唯一工件**是什么？路径？  
- [ ] 是否触及产线控制 / 敏感数据？（是则停止并询问）

---

## 5. 仓库地图（Agent 导航）

| 路径 | 用途 |
|------|------|
| `AGENTS.md` | Agent 契约（本文件） |
| `prd.md` | 产品需求（阶段 PRD） |
| `brainstorm.md` | 战略脑暴（非承诺范围） |
| `.cursor/rules/` | SPRC / 阶段 / 文档约定 |
| `docs/harness.md` | Harness 说明与门禁 |
| `docs/research/` | 调研原始与结构化笔记 |
| `docs/specs/` | 已批准/待批 Spec |
| `docs/decisions/` | ADR 决策记录 |

---

## 6. 输出质量条

- 中文为主；专有名词可保留英文（FPY、SPC、RAG、Feature Store）。  
- 表格优先于长文；假设单独标注。  
- 不虚构「已对接系统 / 已有数据字段」——未知写「待确认」。  
- 改文档时同步更新该目录 `README.md` 索引（若存在）。  
- **不主动 git commit**，除非用户明确要求。

---

## 7. 角色分工（多 Agent 时）

| 角色 | 职责 | 典型产出 |
|------|------|----------|
| Research Agent | 数据/流程/干系人调研 | `docs/research/*` |
| Spec Agent | 用例规格与验收 | `docs/specs/*` |
| Critic Agent | 找漏洞、范围膨胀、证据缺口 | PR 式评审评论 |
| Scribe Agent | 整理 ADR / 更新索引 | `docs/decisions/*` |

单会话默认扮演 **Research Agent**；用户指定角色时切换。

---

## 8. 升级与变更

- 阶段切换（Research → POC → Build）必须先改 `prd.md` 的「当前阶段」并更新本文件第 2 节。  
- 规则变更走 ADR（`docs/decisions/`）。  
- `brainstorm.md` 可发散；**承诺范围只以 `prd.md` + 已批 Spec 为准**。
