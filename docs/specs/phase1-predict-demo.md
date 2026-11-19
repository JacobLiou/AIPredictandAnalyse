# Spec：Phase 1 Predict Demo（synthetic）

| 字段 | 值 |
|------|-----|
| 状态 | Draft |
| 阶段 | Phase 1 POC |
| Owner | AI分析项目团队 |
| 日期 | 2026-08-07 |
| 对齐 PRD | prd.md |
| 能力轴 | Predict（Diagnose 辅助） |

## 1. 背景与问题

当前暂无真实工厂数据直连，需要一个可离线运行的最小 demo，验证 ETL 到统一数据模型后可以支撑测试失败预测与可解释输出。

## 2. 用户与场景

| 用户 | 触发 | 期望动作 |
|------|------|----------|
| 质量工程师 | 每日批次测试结束 | 查看高风险样本与影响因子 |
| 工艺工程师 | 失败率波动上升 | 基于证据链复核参数偏移 |
| IT/数字化 | 评估可落地性 | 确认数据契约与可运行流程 |

## 3. 范围

### In Scope

- 使用 synthetic 数据模拟测试/工艺/设备三类来源。
- 通过 ETL 生成统一逻辑模型 fact_quality_trace。
- 执行数据质量检查并输出结果。
- 训练失败预测模型并输出风险分层与特征重要性。
- 生成离线 markdown 报告。

### Out of Scope

- 真实工厂系统接口对接。
- 生产部署、服务高可用、权限体系。
- 自动下发工艺参数或任何控制动作。

## 4. 数据契约

| 输入 | 来源系统 | 字段/粒度 | 质量要求 |
|------|----------|-----------|----------|
| test_source.csv | synthetic 测试系统 | sn、lot_id、route_step、station_id、event_time、test_result、defect_code | 主键完整率 >= 99% |
| process_source.csv | synthetic 工艺系统 | sn、lot_id、route_step、station_id、event_time、temp_profile、pressure、speed、recipe_id | 时间格式统一、字段类型稳定 |
| equipment_source.csv | synthetic 设备系统 | sn、lot_id、route_step、station_id、event_time、alarm_count、run_mode、vib_rms | 缺失率可监控 |

| 输出 | 消费者 | 形式 |
|------|--------|------|
| fact_quality_trace.csv | 建模与分析模块 | 统一宽表文件 |
| dq_summary.json | 质量/IT | 质量规则结果 |
| model_metrics.json、top_features.csv、scored_samples.csv | 质量/工艺 | 模型指标与风险明细 |
| demo-report.md | 项目管理与评审 | 离线报告 |

## 5. 逻辑流程（文字或 mermaid）

```mermaid
flowchart LR
    A[Synthetic Sources\nTest/Process/Equipment] --> B[ETL Normalize + Join]
    B --> C[fact_quality_trace]
    C --> D[DQ Checks]
    C --> E[Train Predictor]
    E --> F[Risk Bands + Top Features]
    D --> G[Demo Report]
    F --> G
    G --> H[HITL Human Review]
```

## 6. HITL 与安全

- 自动做什么：数据处理、模型训练、风险评分与报告生成。
- 必须人确认什么：任何风险建议和参数解读均需人工复核后才可进入处置流程。
- 安全边界：仅使用 synthetic 数据；禁止提交真实 SN、配方、客户信息。

## 7. 验收标准（可测试）

| ID | 标准 | 测量方法 |
|----|------|----------|
| AC1 | 一条命令可跑通 ETL -> 统一模型 -> DQ -> 训练 -> 报告 | 运行 src/run_demo.py 成功并产出文件 |
| AC2 | 关键 DQ 指标可输出并可追溯阈值判断 | 检查 dq_summary.json |
| AC3 | 预测指标与风险分层可输出 | 检查 model_metrics.json 与 scored_samples.csv |
| AC4 | HITL 说明在报告中明确 | 检查 demo-report.md |

## 8. 非功能

- 延迟：离线批处理，单次运行目标 < 5 分钟（普通开发机）。
- 权限：本地 demo，不涉及外部暴露认证。
- 审计日志：输出文件保留时间戳与版本路径。
- 脱敏：仅 synthetic，不含真实标识。

## 9. 开放问题

- Q001: 优先产线/工厂仍待确认。
- Q002: Phase 1 最终主用例是否保持 Predict。
- Q003: 真实系统接口方式（API/DB/File）待定。

## 10. 修订

| 版本 | 日期 | 说明 |
|------|------|------|
| 0.1 | 2026-08-07 | 新增离线最小 demo spec |
