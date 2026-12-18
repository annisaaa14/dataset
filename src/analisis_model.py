"""Inspect a saved NutriScan Decision Tree and create analysis plots."""

from pathlib import Path

import joblib
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.tree import plot_tree


FEATURES = [
    "energy_100g",
    "fat_100g",
    "saturated-fat_100g",
    "carbohydrates_100g",
    "sugars_100g",
    "proteins_100g",
    "salt_100g",
    "fiber_100g",
]


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    model_path = root / "models" / "decision_tree_model.pkl"
    output_dir = root / "hasil_analisis"
    output_dir.mkdir(parents=True, exist_ok=True)

    model = joblib.load(model_path)
    model_features = list(getattr(model, "feature_names_in_", FEATURES))
    if model_features != FEATURES:
        raise ValueError(
            "Urutan/nama fitur model tidak sesuai dengan daftar NutriScan. "
            f"Model={model_features}; diharapkan={FEATURES}"
        )

    tree_depth = model.get_depth()
    leaf_count = model.get_n_leaves()
    importance = pd.Series(model.feature_importances_, index=FEATURES).sort_values(
        ascending=False
    )

    print("Analisis Decision Tree Regressor")
    print(f"Kedalaman pohon: {tree_depth}")
    print(f"Jumlah leaf nodes: {leaf_count}")
    print("Feature importance (terbesar ke terkecil):")
    for feature, value in importance.items():
        print(f"- {feature}: {value:.6f}")

    tree_path = output_dir / "visualisasi_decision_tree.png"
    figure, axis = plt.subplots(figsize=(24, 14))
    plot_tree(
        model,
        feature_names=FEATURES,
        max_depth=3,
        filled=True,
        rounded=True,
        fontsize=8,
        ax=axis,
    )
    axis.set_title(
        f"Decision Tree Regressor (visualisasi dibatasi sampai depth 3; depth model {tree_depth})"
    )
    figure.tight_layout()
    figure.savefig(tree_path, dpi=180, bbox_inches="tight")
    plt.close(figure)

    importance_path = output_dir / "feature_importance.png"
    figure, axis = plt.subplots(figsize=(11, 6))
    importance.sort_values(ascending=True).plot.barh(ax=axis, color="#2878B5")
    axis.set_title("Feature Importance — Decision Tree Regressor")
    axis.set_xlabel("Importance")
    axis.set_ylabel("Fitur")
    axis.grid(axis="x", linestyle="--", alpha=0.35)
    figure.tight_layout()
    figure.savefig(importance_path, dpi=180, bbox_inches="tight")
    plt.close(figure)

    print(f"Visualisasi pohon disimpan: {tree_path.relative_to(root)}")
    print(f"Grafik feature importance disimpan: {importance_path.relative_to(root)}")


if __name__ == "__main__":
    main()
