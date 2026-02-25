# src/mlflow_tracking/mlflow.py

import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.sparse import hstack
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
import mlflow
import mlflow.sklearn
from preprocessing.preprocessing import preprocessing
import os
def run_clustering_mlflow():
    # Load dataset
    dataset = pd.read_csv("data/processed/informatique_tunisie.csv")

    # Preprocessing
    X = preprocessing(dataset)

    # Hyperparameters
    n_clusters = 5

    # Experiment
    mlflow.set_experiment("clustering_informatique_tunisie")
    with mlflow.start_run():
        mlflow.log_param("n_clusters", n_clusters)
        mlflow.log_param("tfidf_max_features", 100)

        # Clustering
        kmeans = KMeans(n_clusters=n_clusters, random_state=42)
        labels = kmeans.fit_predict(X)

        # Add clusters to dataset
        dataset["cluster"] = labels

        # Metrics
        inertia = kmeans.inertia_
        silhouette = silhouette_score(X, labels)
        mlflow.log_metric("inertia", inertia)
        mlflow.log_metric("silhouette_score", silhouette)

        # Save CSV
        os.makedirs("data/raw", exist_ok=True)
        dataset.to_csv("data/raw/informatique_tunisie_clusters.csv", index=False)
        mlflow.log_artifact("data/raw/informatique_tunisie_clusters.csv")

        # Save model
        mlflow.sklearn.log_model(kmeans, "kmeans_model")

    print("Clustering terminé et tracké dans MLflow ✅")