from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Chemin du dataset
RACINE = Path(__file__).resolve().parent.parent
CHEMIN_CSV = RACINE / "dataset" / "StudentPerformanceFactors_Dataset.csv"


def explorer_donnees():
    # 1. Charger le fichier CSV
    if not CHEMIN_CSV.is_file():
        raise FileNotFoundError(f"Fichier introuvable : {CHEMIN_CSV}")

    df = pd.read_csv(CHEMIN_CSV)

    # 2. Afficher les premières lignes
    print("\n===== PREMIERES LIGNES =====")
    print(df.head())

    # 3. Afficher les dimensions
    print("\n===== DIMENSIONS =====")
    print(f"Nombre de lignes : {df.shape[0]}")
    print(f"Nombre de colonnes : {df.shape[1]}")

    # 4. Afficher les colonnes et leurs types
    print("\n===== TYPES DES COLONNES =====")
    print(df.dtypes)

    # 5. Détecter les valeurs manquantes
    print("\n===== VALEURS MANQUANTES =====")
    print(df.isnull().sum())

    # 6. Détecter les doublons
    print("\n===== DOUBLONS =====")
    print(f"Nombre de lignes dupliquées : {df.duplicated().sum()}")

    # 7. Statistiques descriptives
    print("\n===== STATISTIQUES =====")
    print(df.describe(include="all").to_string())

    # 8. Identifier les variables numériques
    colonnes_numeriques = df.select_dtypes(
        include="number"
    ).columns.tolist()

    # 9. Identifier les variables catégorielles
    colonnes_categorielles = df.select_dtypes(
        include=["object", "category", "string"]
    ).columns.tolist()

    print("\n===== VARIABLES NUMERIQUES =====")
    print(colonnes_numeriques)

    print("\n===== VARIABLES CATEGORIELLES =====")
    print(colonnes_categorielles)

    # 10. Examiner la variable cible
    if "Exam_Score" in df.columns:
        print("\n===== NOTES AUX EXAMENS =====")
        print(df["Exam_Score"].describe())

        # Graphique de distribution
        df["Exam_Score"].hist(bins=20)

        plt.title("Distribution des notes aux examens")
        plt.xlabel("Note à l'examen")
        plt.ylabel("Nombre d'étudiants")
        plt.tight_layout()
        plt.show()
    else:
        print("\nColonne Exam_Score introuvable.")

    return df


if __name__ == "__main__":
    explorer_donnees()
