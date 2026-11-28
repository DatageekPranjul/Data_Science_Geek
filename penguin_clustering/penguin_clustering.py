from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


PROJECT_DIR = Path(__file__).resolve().parent
DATA_PATH = PROJECT_DIR / "penguins.csv"
NUMERIC_COLUMNS = [
    "culmen_length_mm",
    "culmen_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
]
REQUIRED_COLUMNS = NUMERIC_COLUMNS + ["sex"]


def load_penguins(path: Path) -> pd.DataFrame:
    """Load the expected dataset and prepare features for K-means."""
    if not path.is_file():
        raise FileNotFoundError(
            f"Could not find {path}. Download/copy penguins.csv into the project directory."
        )

    data = pd.read_csv(path)
    missing_columns = sorted(set(REQUIRED_COLUMNS) - set(data.columns))
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {', '.join(missing_columns)}")

    data = data[REQUIRED_COLUMNS].copy()
    for column in NUMERIC_COLUMNS:
        data[column] = pd.to_numeric(data[column], errors="coerce")
        data[column] = data[column].fillna(data[column].median())

    # Keep rows if the entire sex column is missing; use an explicit category in that case.
    if data["sex"].notna().any():
        data["sex"] = data["sex"].fillna(data["sex"].mode().iloc[0])
    else:
        data["sex"] = "Unknown"

    # One-hot encode sex, matching the feature preparation in the original example.
    features = pd.concat(
        [data[NUMERIC_COLUMNS], pd.get_dummies(data["sex"], prefix="sex", dtype=float)],
        axis=1,
    )
    return data, features


def main() -> None:
    penguins, features = load_penguins(DATA_PATH)
    if len(penguins) < 3:
        raise ValueError("At least three penguin rows are needed for three-cluster K-means.")

    scaled = StandardScaler().fit_transform(features)
    max_clusters = min(9, len(penguins))
    cluster_counts = range(1, max_clusters + 1)
    inertias = []

    for count in cluster_counts:
        model = KMeans(n_clusters=count, random_state=42, n_init=10)
        model.fit(scaled)
        inertias.append(model.inertia_)

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(list(cluster_counts), inertias, "-o")
    ax.set(title="K-means elbow plot", xlabel="Number of clusters", ylabel="Inertia")
    ax.set_xticks(list(cluster_counts))
    fig.tight_layout()
    fig.savefig(PROJECT_DIR / "penguin_elbow.png", dpi=150)
    plt.close(fig)

    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    penguins["label"] = kmeans.fit_predict(scaled)

    fig, ax = plt.subplots(figsize=(7, 5))
    points = ax.scatter(
        penguins["culmen_depth_mm"],
        penguins["culmen_length_mm"],
        c=penguins["label"],
        cmap="viridis",
        alpha=0.8,
    )
    ax.set(
        title="Penguins grouped by K-means",
        xlabel="Culmen depth (mm)",
        ylabel="Culmen length (mm)",
    )
    fig.colorbar(points, ax=ax, label="Cluster label")
    fig.tight_layout()
    fig.savefig(PROJECT_DIR / "penguin_clusters.png", dpi=150)
    plt.close(fig)

    cluster_means = penguins.groupby("label")[NUMERIC_COLUMNS].mean().round(2)
    cluster_means.to_csv(PROJECT_DIR / "penguin_cluster_means.csv")
    print("Mean measurements by cluster:")
    print(cluster_means)
    print(f"\nSaved plots and cluster means in {PROJECT_DIR}")


if __name__ == "__main__":
    main()
