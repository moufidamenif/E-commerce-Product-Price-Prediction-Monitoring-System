import pandas as pd
def fusionner_datasets():
# Lire les fichiers CSV existants
    tunisianet = pd.read_csv("data/raw/tunisianet.csv", names=["nom", "prix", "lien"])
    tunisianet["site"] = "Tunisianet"

    spacenet = pd.read_csv("data/raw/spacenet.csv", names=["nom", "prix", "lien"])
    spacenet["site"] = "Spacenet"

    # Supprimer la colonne lien
    tunisianet = tunisianet.drop(columns=["lien"])
    spacenet = spacenet.drop(columns=["lien"])

    # Fusionner
    dataset = pd.concat([tunisianet, spacenet], ignore_index=True)

    # Supprimer doublons sur nom + prix + site
    dataset.drop_duplicates(subset=["nom", "prix", "site"], inplace=True)

    # Sauvegarder
    dataset.to_csv("data/processed/informatique_tunisie.csv", index=False, encoding="utf-8")
    print("Dataset final créé avec", len(dataset), "produits")