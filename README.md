# 🖥️ Informatique Tunisia – Price Scraping & Clustering

## 📌 Project Description

This project collects computer product prices from Tunisian e-commerce websites and applies Machine Learning techniques to analyze and cluster products.

The dataset is built from the **Informatique category** and contains:

- Product Name
- Price (TND)
- Website Source

The project also uses **MLflow** to track clustering experiments and compare model performance.

---

## 🚀 Features

- 🔎 Web scraping of Informatique category
- 🧹 Data cleaning and preprocessing
- 📊 Clustering using KMeans
- 📈 MLflow experiment tracking
- 💾 CSV dataset generation

---

## 📂 Project Structure
project/
├──src/
 ├──── data/
 ├──── raw/ # Raw scraped data
 └──── processed/ # Cleaned & processed data

 ├────scraper/ # Scraping scripts
 ├────preprocessing/ # Data preprocessing & fusion
 ├──mlflow-tracking -- # Clustering + MLflow tracking
 ├────main.py
# ⚙️ Installation

## 1️⃣ Clone the repository

```bash
git clone  https://github.com/moufidamenif/E-commerce-Product-Price-Prediction-Monitoring-System.git
## 2  create virtual environment 
```bash 
python -m venv venv
## 3 install dependencies 
pip install -r requirements.txt
🔁 Project Workflow

When running the project, the following steps are executed automatically:
Web Scraping

Scrapes Informatique products from:

Tunisianet

Spacenet

Extracts:

Product name

Product price

Product link

Saves raw data into:
data/raw/
Data Fusion

Merges both websites' datasets

Removes duplicates

Saves the cleaned dataset into: 
data/processed/informatique_tunisie.csv
3️⃣ Preprocessing

Normalizes prices

Converts product names into TF-IDF vectors

Encodes website source (One-Hot Encoding)

Combines all features into a single matrix 
4️⃣ Clustering

Applies KMeans clustering

Assigns a cluster label to each product 
MLflow Tracking

Logs the following:

Model parameters (e.g., number of clusters)

Metrics (Silhouette Score, Inertia)

Trained model

Output dataset with clusters 
🚀 Run the Project
Step 1: Start MLflow UI (in terminal 1)
mlflow ui
http://127.0.0.1:5000
Step 2: Run the full pipeline (in terminal 2)
python src/main.py
This command will automatically:

Scrape data (if not already scraped)

Merge datasets

Preprocess data

Train clustering model

Track experiment in MLflow
Technologies Used

Python

BeautifulSoup

Requests

Pandas

Scikit-learn

MLflow
📌 Author

Moufida Menif
Data & AI Project – Tunisia