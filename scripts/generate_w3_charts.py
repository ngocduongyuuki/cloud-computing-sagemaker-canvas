"""Generate Week 3 comparison and feature-importance charts from real Week 2 metrics and local train/test CSV."""

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "evidence" / "Evidence_W3"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def plot_model_comparison() -> Path:
    models = [
        "Canvas Quick Build\n(val nội bộ)",
        "Studio LogisticRegression\n(test.csv)",
        "Studio XGBoost\n(test.csv)",
        "Studio RandomForest\n(test.csv)",
    ]
    accuracy = [0.7507, 0.8055, 0.7864, 0.7757]
    f1 = [0.6310, 0.6040, 0.5657, 0.5241]
    auc = [0.8380, 0.8419, 0.8310, 0.8186]

    x = np.arange(len(models))
    width = 0.25

    fig, ax = plt.subplots(figsize=(10, 5.2))
    bars1 = ax.bar(x - width, accuracy, width, label="Accuracy", color="#2563eb")
    bars2 = ax.bar(x, f1, width, label="F1-score (Churn=Yes)", color="#f59e0b")
    bars3 = ax.bar(x + width, auc, width, label="AUC-ROC", color="#10b981")

    for bars in (bars1, bars2, bars3):
        for bar in bars:
            h = bar.get_height()
            ax.annotate(
                f"{h:.3f}",
                xy=(bar.get_x() + bar.get_width() / 2, h),
                xytext=(0, 3),
                textcoords="offset points",
                ha="center",
                va="bottom",
                fontsize=8,
            )

    ax.set_ylabel("Score")
    ax.set_title("So sánh hiệu năng: SageMaker Canvas Quick Build vs Studio Notebook (Tuần 2)")
    ax.set_xticks(x)
    ax.set_xticklabels(models)
    ax.set_ylim(0, 1.0)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.legend(loc="upper right")
    plt.tight_layout()

    out_path = OUT_DIR / "w3-01-model-comparison.png"
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


def plot_feature_importance() -> Path:
    train_df = pd.read_csv(ROOT / "data" / "train.csv")
    X_train = train_df.drop(columns=["Churn", "customerID"])
    X_train["TotalCharges"] = pd.to_numeric(X_train["TotalCharges"], errors="coerce")
    y_train = train_df["Churn"].astype(str).str.strip().map({"No": 0, "Yes": 1})

    num_cols = X_train.select_dtypes(include=["number", "bool"]).columns.tolist()
    cat_cols = [c for c in X_train.columns if c not in num_cols]

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "num",
                Pipeline([("imputer", SimpleImputer(strategy="median")), ("scaler", StandardScaler())]),
                num_cols,
            ),
            (
                "cat",
                Pipeline([("imputer", SimpleImputer(strategy="most_frequent")), ("onehot", OneHotEncoder(handle_unknown="ignore"))]),
                cat_cols,
            ),
        ]
    )
    pipe = Pipeline(
        [
            ("preprocessor", preprocessor),
            ("classifier", LogisticRegression(max_iter=1000, random_state=42)),
        ]
    )
    pipe.fit(X_train, y_train)

    feat_names = pipe.named_steps["preprocessor"].get_feature_names_out()
    coefs = pipe.named_steps["classifier"].coef_[0]
    top_df = (
        pd.DataFrame({"feature": feat_names, "coef": coefs, "abs_coef": np.abs(coefs)})
        .sort_values("abs_coef", ascending=False)
        .head(10)
        .iloc[::-1]
    )

    canvas_features = ["PaymentMethod", "InternetService", "tenure", "Contract"]
    canvas_impacts = [7.2, 8.84, 14.145, 26.861]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

    ax1.barh(canvas_features, canvas_impacts, color="#0284c7")
    for idx, val in enumerate(canvas_impacts):
        ax1.text(val + 0.4, idx, f"{val:.2f}%", va="center", fontsize=9)
    ax1.set_xlim(0, 32)
    ax1.set_xlabel("Column Impact (%)")
    ax1.set_title("SageMaker Canvas Quick Build — Top Column Impact")
    ax1.grid(axis="x", linestyle="--", alpha=0.4)

    colors = ["#dc2626" if c > 0 else "#16a34a" for c in top_df["coef"]]
    clean_labels = [f.replace("num__", "").replace("cat__", "") for f in top_df["feature"]]
    ax2.barh(clean_labels, top_df["abs_coef"], color=colors)
    for idx, (abs_v, raw_c) in enumerate(zip(top_df["abs_coef"], top_df["coef"])):
        sign = "+" if raw_c > 0 else "-"
        ax2.text(abs_v + 0.02, idx, f"{sign}{abs_v:.3f}", va="center", fontsize=8)
    ax2.set_xlim(0, top_df["abs_coef"].max() * 1.22)
    ax2.set_xlabel("|Coefficient| (đỏ: tăng Churn=Yes, xanh: giảm Churn=Yes)")
    ax2.set_title("Studio LogisticRegression — Top 10 |coef_| (train.csv)")
    ax2.grid(axis="x", linestyle="--", alpha=0.4)

    plt.tight_layout()
    out_path = OUT_DIR / "w3-02-feature-importance.png"
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
    return out_path


if __name__ == "__main__":
    p1 = plot_model_comparison()
    p2 = plot_feature_importance()
    print(f"Generated: {p1}")
    print(f"Generated: {p2}")
