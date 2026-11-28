# Antarctic Penguin Clustering

An unsupervised-learning project that groups penguins using culmen measurements, flipper length, body mass, and sex. It uses K-means clustering, an inertia/elbow plot, and a scatter plot to explore the resulting groups.

## Dataset

Place `penguins.csv` in this directory before running the script. It should contain these columns:

- `culmen_length_mm`
- `culmen_depth_mm`
- `flipper_length_mm`
- `body_mass_g`
- `sex`

The dataset attribution provided with this project: data collected and made available by Dr. Kristen Gorman and the Palmer Station, Antarctica LTER, a member of the Long Term Ecological Research Network. Penguin illustration credit: [Allison Horst](https://github.com/allisonhorst/penguins).

## Run

```bash
python -m pip install -r requirements.txt
python penguin_clustering.py
```

The script handles missing measurements and sex values, standardizes the features, computes inertia for 1–9 clusters (or fewer if the dataset is small), and fits a three-cluster K-means model. It writes:

- `penguin_elbow.png` — inertia versus cluster count
- `penguin_clusters.png` — culmen measurements colored by cluster
- `penguin_cluster_means.csv` — mean numeric measurements by cluster

Cluster labels are machine-generated group identifiers; they are not confirmed species labels. Compare their measurements with domain knowledge before interpreting them as Adelie, Chinstrap, or Gentoo.
