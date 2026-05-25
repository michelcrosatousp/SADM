"""
clustering.py — matriz de distância + algoritmos de cluster
"""
from __future__ import annotations
import numpy as np
from PIL import Image
from utils.similarity import _prepare, compute_ssim, compute_hist_corr, compute_all


def build_distance_matrix(items: list[dict], metric: str = "Combinada") -> np.ndarray:
    n    = len(items)
    dist = np.zeros((n, n), dtype=np.float32)
    for i in range(n):
        for j in range(i+1, n):
            ia, ib = items[i]["img"], items[j]["img"]
            if metric == "SSIM":
                d = 1.0 - max(0.0, compute_ssim(_prepare(ia), _prepare(ib)))
            elif metric == "Correlação de Histograma":
                d = 1.0 - (compute_hist_corr(ia, ib) + 1) / 2.0
            else:
                d = 1.0 - compute_all(ia, ib)["overall"]
            dist[i,j] = dist[j,i] = float(np.clip(d, 0, 1))
    return dist


def run_clustering(dist_matrix: np.ndarray, method: str, n_clusters: int) -> list[int]:
    n = dist_matrix.shape[0]
    nc = min(n_clusters, n)

    if method == "Hierárquico":
        from scipy.cluster.hierarchy import linkage, fcluster
        from scipy.spatial.distance  import squareform
        cond = squareform(dist_matrix, checks=False)
        Z    = linkage(cond, method="ward")
        return (fcluster(Z, t=nc, criterion="maxclust") - 1).tolist()

    elif method == "K-Means":
        from sklearn.cluster   import KMeans
        from sklearn.manifold  import MDS
        n_comp = min(n-1, 10)
        coords = MDS(n_components=n_comp, dissimilarity="precomputed",
                     random_state=42, normalized_stress="auto").fit_transform(dist_matrix)
        return KMeans(n_clusters=nc, random_state=42, n_init=10).fit_predict(coords).tolist()

    elif method == "DBSCAN":
        from sklearn.cluster import DBSCAN
        eps  = float(np.percentile(dist_matrix[dist_matrix>0], 30)) if (dist_matrix>0).any() else 0.3
        lbls = DBSCAN(eps=max(eps,.05), min_samples=1, metric="precomputed").fit_predict(dist_matrix)
        cur  = int(lbls.max()) + 1
        for i in range(len(lbls)):
            if lbls[i] == -1:
                lbls[i] = cur; cur += 1
        return lbls.tolist()

    return [0]*n


def top_matches(items, dist_matrix, names, types) -> list[tuple[str,str,float]]:
    res = []
    for i,ti in enumerate(types):
        for j,tj in enumerate(types):
            if ti=="AM" and tj=="PM":
                res.append((names[i], names[j], float(1.0 - dist_matrix[i,j])))
    return sorted(res, key=lambda x: -x[2])
