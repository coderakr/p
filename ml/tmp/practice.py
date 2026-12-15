import pandas as pd
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

df = pd.read_csv("data.csv", encoding="latin1")

x = df[["SALES", "QUANTITYORDERED", "PRICEEACH", "MSRP"]]

x = x.fillna(x.mean())

scaler = StandardScaler()
x_scaled = scaler.fit_transform(x)

wcss = []
for k in range(1, 11):
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    model = model.fit(x_scaled)
    wcss.append(model.inertia_)


plt.plot(range(1,11), wcss, marker='o')
plt.show()

kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["Cluster"] = kmeans.fit_predict(x_scaled)

print(df["Cluster"].value_counts())