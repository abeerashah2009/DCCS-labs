"""PCA and k-means on sklearn's wine dataset; labels used only for evaluation."""
import json
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.datasets import load_wine
from sklearn.decomposition import PCA
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.preprocessing import StandardScaler

data = load_wine(as_frame=True)
X, y_true = data.data, data.target
print(f"Wine dataset: {X.shape[0]} rows, {X.shape[1]} features, {y_true.nunique()} true cultivars")

X_scaled = StandardScaler().fit_transform(X)
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)
evr = pca.explained_variance_ratio_
print(f"Explained variance ratio PC1, PC2: {evr.round(3)}  cumulative: {evr.sum():.3f}")

scores = {}
for k in range(2, 7):
    labels = KMeans(n_clusters=k, n_init=10, random_state=42).fit_predict(X_scaled)
    scores[k] = float(silhouette_score(X_scaled, labels))

print("Silhouette score by k:")
for k, s in scores.items():
    print(f"  k={k}  {s:.3f}")
best_k = max(scores, key=scores.get)
km = KMeans(n_clusters=best_k, n_init=10, random_state=42).fit(X_scaled)
ari = adjusted_rand_score(y_true, km.labels_)
print(f"Best k by silhouette: {best_k}")
print(f"Adjusted Rand Index vs true cultivar: {ari:.3f}")

print("\nCultivar (rows) vs cluster (columns):")
print(pd.crosstab(y_true, km.labels_, rownames=["cultivar"], colnames=["cluster"]).to_string())

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
axes[0].scatter(X_pca[:, 0], X_pca[:, 1], c=y_true, cmap="viridis", s=25)
axes[0].set(title="True cultivar", xlabel="PC1", ylabel="PC2")
axes[1].scatter(X_pca[:, 0], X_pca[:, 1], c=km.labels_, cmap="viridis", s=25)
axes[1].set(title=f"k-means clusters (k={best_k})", xlabel="PC1", ylabel="PC2")
fig.tight_layout()
fig.savefig("reports/figures/wine_pca_kmeans.png", dpi=120)

with open("reports/cluster_results.json", "w") as fh:
    json.dump({"explained_variance": evr.round(4).tolist(),
               "silhouette": {str(k): round(v, 4) for k, v in scores.items()},
               "best_k": int(best_k), "ari": round(float(ari), 4)}, fh, indent=2)
print("\nWrote reports/cluster_results.json and reports/figures/wine_pca_kmeans.png")
