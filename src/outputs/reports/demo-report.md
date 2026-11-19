# Demo Report - Industrial AI Predict

- Generated at: 2026-08-07 00:51 UTC
- Data source: synthetic sample
- Workflow: ETL -> Unified Model -> DQ -> Training -> Explainability

## Data Quality Summary

- key_completeness: 1.0000
- duplicate_rate: 0.0000
- time_violation_rate: 0.0000
- code_mapping_ok_rate: 1.0000

## Model Metrics

- roc_auc: 0.6430
- pr_auc: 0.7128
- recall_at_high_risk: 0.2402
- high_risk_threshold: 0.7100

## Top Features

| feature | importance |
|---|---:|
| num__temp_profile | 0.222969 |
| num__vib_rms | 0.167661 |
| num__pressure | 0.159748 |
| num__speed | 0.148750 |
| num__alarm_count | 0.064280 |
| cat__station_id_ST04 | 0.021915 |
| cat__route_step_BURN_IN | 0.020874 |
| cat__route_step_FCT | 0.019284 |
| cat__station_id_ST01 | 0.019050 |
| cat__recipe_id_RCP_B | 0.018954 |

## HITL Note

All risk outputs are recommendations only and require human review before any process action.