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

- 🔎 Web scraping of the Informatique category from multiple Tunisian e-commerce websites
- 🧹 Data cleaning and preprocessing
- 📊 Clustering using KMeans
- 📈 MLflow experiment tracking
- 💾 CSV dataset generation

---

## 📂 Project Structure

```
project/
└── src/
    ├── data/
    │   ├── raw/               # Raw scraped data
    │   └── processed/         # Cleaned & processed data
    ├── scraper/               # Scraping scripts
    │   ├── tunisianet_scraper.py
    │   └── spacenet_scraper.py
    ├── preprocessing/         # Data preprocessing & fusion
    │   └── fusion.py
    ├── mlflow_tracking/       # Clustering + MLflow tracking
    │   └── mlflow.py
    └── main.py                # Pipeline entry point
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/moufidamenif/E-commerce-Product-Price-Prediction-Monitoring-System.git
cd E-commerce-Product-Price-Prediction-Monitoring-System
```

### 2️⃣ Create a virtual environment

```bash
python -m venv venv

# Activate — Windows
venv\Scripts\activate

# Activate — macOS / Linux
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔁 Project Workflow

When running the project, the following steps are executed automatically:

### 1️⃣ Web Scraping

Scrapes Informatique products from:

- **Tunisianet**
- **Spacenet**

Extracts per product:

- Product name
- Product price
- Product link

Saves raw data to `src/data/raw/`.

### 2️⃣ Data Fusion

- Merges both websites' datasets
- Removes duplicates
- Saves the cleaned dataset to `src/data/processed/informatique_tunisie.csv`

### 3️⃣ Preprocessing

- Normalizes prices
- Converts product names into TF-IDF vectors
- Encodes website source using One-Hot Encoding
- Combines all features into a single feature matrix

### 4️⃣ Clustering

- Applies KMeans clustering
- Assigns a cluster label to each product

### 5️⃣ MLflow Tracking

Logs the following per run:

- **Parameters** — number of clusters, number of samples, number of features
- **Metrics** — Silhouette Score, Inertia
- **Artifacts** — trained model, labeled output dataset

---

## 🚀 Running the Project

### Step 1 — Start the MLflow UI (Terminal 1)

```bash
cd src
mlflow ui --backend-store-uri sqlite:///mlflow.db
```

Open your browser at [http://127.0.0.1:5000](http://127.0.0.1:5000)

### Step 2 — Run the full pipeline (Terminal 2)

```bash
python src/main.py
```

This command will automatically:

1. Scrape data from Tunisianet and Spacenet
2. Merge and clean the datasets
3. Preprocess the data
4. Train the KMeans clustering model
5. Log the experiment and results to MLflow

---

## 🛠️ Technologies Used

| Tool | Purpose |
|---|---|
| Python | Core language |
| BeautifulSoup + Requests | Web scraping |
| Pandas | Data manipulation |
| Scikit-learn | KMeans clustering, TF-IDF, preprocessing |
| MLflow | Experiment tracking |

---

## 📌 Author

**Moufida Menif** — Data & AI Project, Tunisia