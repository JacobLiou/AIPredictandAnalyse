# AI分析 — 工业 AI / 数据驱动制造

用工厂**测试数据 + 工艺数据**，推进：**预测（Predict）→ 诊断（Diagnose）→ 优化（Optimize）**。

当前阶段：**Phase 0 — 初期调研**（见 [`prd.md`](./prd.md)）

---

## 快速入口（Agentic Harness）

| 文档 | 作用 |
|------|------|
| [`AGENTS.md`](./AGENTS.md) | Agent 操作契约（最高优先级） |
| [`prd.md`](./prd.md) | 阶段 PRD 与退出标准 |
| [`docs/harness.md`](./docs/harness.md) | SPRC / 门禁说明 |
| [`brainstorm.md`](./brainstorm.md) | 战略脑暴（候选，非承诺范围） |
| [`AI Imagine.md`](./AI%20Imagine.md) | 更发散的 AI 行业/项目/案例想象地图 |
| [`design.md`](./design.md) | 技术方案（选型、架构图、关键决策） |
| [`.cursor/rules/`](./.cursor/rules/) | Constitution · SPARC · Research · Docs · Safety |

调研工件：[`docs/research/`](./docs/research/) · Spec：[`docs/specs/`](./docs/specs/) · 决策：[`docs/decisions/`](./docs/decisions/)

---

## 给 Agent 的开场提示（复制即用）

```
按 AGENTS.md 与 prd.md，当前仅 Phase 0。
请完成：docs/research/systems-inventory.md（系统清单初稿），
未知项标「待确认」，并更新 docs/research/open-questions.md。
```

---

## 工业 AI 三大目标

1. **预测（Predict）**
2. **诊断（Diagnose）**
3. **优化（Optimize）**

---

## 最小 Demo（src）

当前仓库已提供一个 Python-first 的离线 demo（synthetic 数据），用于验证：

1. ETL 到统一数据模型（`fact_quality_trace`）
2. 数据质量规则检查
3. 失败预测模型训练与可解释输出
4. HITL 约束下的报告生成

运行方式：

```bash
python -m pip install -r requirements-demo.txt
python src/run_demo.py
```

输出目录：`src/outputs/`
