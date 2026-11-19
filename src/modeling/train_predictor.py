from __future__ import annotations

import json

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import average_precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

from common.config import DATA_PROCESSED_DIR, METRICS_DIR


NUMERIC_FEATURES = ["temp_profile", "pressure", "speed", "vib_rms", "alarm_count"]
CATEGORICAL_FEATURES = ["route_step", "station_id", "run_mode", "recipe_id"]


def train_failure_predictor() -> dict[str, str]:
    df = pd.read_csv(DATA_PROCESSED_DIR / "fact_quality_trace.csv")

    required = [*NUMERIC_FEATURES, *CATEGORICAL_FEATURES, "is_fail", "sn"]
    model_df = df[required].copy()

    X = model_df[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    y = model_df["is_fail"].astype(int)

    X_train, X_test, y_train, y_test, idx_train, idx_test = train_test_split(
        X,
        y,
        model_df.index,
        test_size=0.25,
        random_state=42,
        stratify=y,
    )

    numeric_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
        ]
    )

    categorical_transformer = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", numeric_transformer, NUMERIC_FEATURES),
            ("cat", categorical_transformer, CATEGORICAL_FEATURES),
        ]
    )

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced_subsample",
        min_samples_leaf=2,
    )

    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", model),
        ]
    )

    pipeline.fit(X_train, y_train)
    y_proba = pipeline.predict_proba(X_test)[:, 1]

    high_risk_threshold = float(pd.Series(y_proba).quantile(0.8))
    y_high_risk = (y_proba >= high_risk_threshold).astype(int)

    metrics = {
        "roc_auc": float(roc_auc_score(y_test, y_proba)),
        "pr_auc": float(average_precision_score(y_test, y_proba)),
        "recall_at_high_risk": float(recall_score(y_test, y_high_risk)),
        "high_risk_threshold": high_risk_threshold,
        "sample_size_test": int(len(y_test)),
    }

    METRICS_DIR.mkdir(parents=True, exist_ok=True)

    metrics_path = METRICS_DIR / "model_metrics.json"
    with open(metrics_path, "w", encoding="utf-8") as f:
        json.dump(metrics, f, ensure_ascii=False, indent=2)

    scored_df = df.loc[idx_test, ["sn", "lot_id", "route_step", "station_id", "event_time", "is_fail"]].copy()
    scored_df["risk_score"] = y_proba
    scored_df["risk_band"] = pd.cut(
        scored_df["risk_score"],
        bins=[-0.01, 0.4, 0.7, 1.01],
        labels=["LOW", "MEDIUM", "HIGH"],
    )

    scored_path = METRICS_DIR / "scored_samples.csv"
    scored_df.to_csv(scored_path, index=False)

    fitted_preprocessor = pipeline.named_steps["preprocessor"]
    fitted_model = pipeline.named_steps["model"]
    feature_names = fitted_preprocessor.get_feature_names_out()
    feature_importances = fitted_model.feature_importances_

    importance_df = pd.DataFrame(
        {
            "feature": feature_names,
            "importance": feature_importances,
        }
    ).sort_values("importance", ascending=False)

    top_features_path = METRICS_DIR / "top_features.csv"
    importance_df.head(20).to_csv(top_features_path, index=False)

    return {
        "metrics": str(metrics_path),
        "scored": str(scored_path),
        "top_features": str(top_features_path),
    }
