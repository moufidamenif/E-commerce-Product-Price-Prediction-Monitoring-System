from sklearn.preprocessing import StandardScaler
from sklearn.feature_extraction.text import TfidfVectorizer
from scipy.sparse import hstack
import pandas as pd
def preprocessing(dataset):

    # 🔥 Nettoyage robuste du prix
    dataset["prix"] = (
        dataset["prix"]
        .str.replace("DT", "", regex=False)
        .str.replace("\xa0", "", regex=False)  # 🔥 enlève espace insécable
        .str.replace(" ", "", regex=False)     # enlève espace normal
        .str.replace(",", ".", regex=False)
    )

    # Convertir en float
    dataset["prix"] = pd.to_numeric(dataset["prix"], errors="coerce")

    # Supprimer les lignes invalides
    dataset = dataset.dropna(subset=["prix"])

    # Normalisation
    scaler = StandardScaler()
    prix_scaled = scaler.fit_transform(dataset[["prix"]])

    # TF-IDF
    vectorizer = TfidfVectorizer(max_features=100)
    nom_tfidf = vectorizer.fit_transform(dataset["nom"])

    # One-hot site
    site_encoded = pd.get_dummies(dataset["site"])

    # Combinaison
    X = hstack([prix_scaled, nom_tfidf, site_encoded.values])

    return X