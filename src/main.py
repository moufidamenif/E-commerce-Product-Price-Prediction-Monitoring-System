# src/main.py

import os
from scraper.tunisianet_scraper import scrape_tunisianet
from scraper.spacenet_scraper import scrape_spacenet
from preprocessing.fusion import fusionner_datasets
from mlflow_tracking.mlflow import run_clustering_mlflow
import mlflow

if __name__ == "__main__":
    # 1️⃣ Scrape websites
    print("\n=== Scraping Tunisianet ===")
    scrape_tunisianet()

    print("\n=== Scraping Spacenet ===")
    scrape_spacenet()

    # 2️⃣ Merge datasets
    print("\n=== Fusionner les datasets ===")
    fusionner_datasets()

    # 3️⃣ Run clustering + MLflow tracking
    print("\n=== Running clustering with MLflow ===")
    
    # Set MLflow to use mlruns inside src/
    src_path = os.path.dirname(os.path.abspath(__file__))  # src/
    mlruns_path = os.path.join(src_path, "mlruns")
    os.makedirs(mlruns_path, exist_ok=True)

    mlflow.set_tracking_uri(f"file:///{mlruns_path.replace(os.sep, '/')}")
    
    run_clustering_mlflow()