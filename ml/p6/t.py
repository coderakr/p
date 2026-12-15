# Implement K-Means clustering/ hierarchical clustering on sales_data_sample.csv dataset.
# Determine the number of clusters using the elbow method.
# Dataset link : https://www.kaggle.com/datasets/kyanyoga/sample-sales-data

# pip install pandas numpy matplotlib scikit-learn scipy

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.decomposition import PCA
from scipy.cluster.hierarchy import dendrogram, linkage

# 1. Load the dataset
df = pd.read_csv("data.csv", encoding="ISO-8859-1")

print("Dataset shape:", df.shape)
print(df.head())

# 2. Select useful numerical features
features = ["QUANTITYORDERED", "PRICEEACH", "SALES", "MSRP"]
X = df[features].copy()

# Handle missing and infinite values
X = X.replace([float("inf"), float("-inf")], float("nan"))
X = X.fillna(X.median())

# 3. Standardize the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 4. Elbow Method
wcss = []

for k in range(1, 11):
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )
    model.fit(X_scaled)
    wcss.append(model.inertia_)

plt.plot(range(1, 11), wcss, marker="o")
plt.title("Elbow Method")
plt.xlabel("Number of Clusters (K)")
plt.ylabel("WCSS / Inertia")
plt.xticks(range(1, 11))
plt.grid(True)
plt.show()

# 5. Apply K-Means
# Select K by inspecting the elbow graph.
# Here, K=4 is an initial choice; adjust if the graph
# suggests a different elbow.
k = 4

kmeans = KMeans(
    n_clusters=k,
    random_state=42,
    n_init=10
)

df["KMeans_Cluster"] = kmeans.fit_predict(X_scaled)

print("\nK-Means cluster counts:")
print(df["KMeans_Cluster"].value_counts().sort_index())

print("\nK-Means cluster averages:")
print(df.groupby("KMeans_Cluster")[features].mean().round(2))

# 6. Visualize K-Means clusters using PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

plt.scatter(
    X_pca[:, 0],
    X_pca[:, 1],
    c=df["KMeans_Cluster"],
    cmap="viridis",
    s=15
)
plt.title("K-Means Clustering (PCA Visualization)")
plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.show()

# 7. Hierarchical clustering
# Use a sample for a readable dendrogram
sample_size = min(300, len(X_scaled))
sample = X_scaled[:sample_size]

linked = linkage(sample, method="ward")

plt.figure(figsize=(12, 6))
dendrogram(linked, truncate_mode="lastp", p=20)
plt.title("Hierarchical Clustering Dendrogram")
plt.xlabel("Data Points / Merged Clusters")
plt.ylabel("Euclidean Distance")
plt.show()

# 8. Apply Agglomerative Clustering to the full dataset
hierarchical = AgglomerativeClustering(
    n_clusters=k,
    linkage="ward"
)

df["Hierarchical_Cluster"] = hierarchical.fit_predict(X_scaled)

print("\nHierarchical cluster counts:")
print(
    df["Hierarchical_Cluster"]
    .value_counts()
    .sort_index()
)

print("\nFirst 10 clustering results:")
print(
    df[features + ["KMeans_Cluster", "Hierarchical_Cluster"]]
    .head(10)
)
