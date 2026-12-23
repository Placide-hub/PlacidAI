"""Chargement et exploration des donnees tabulaires du projet PlacidAI.

Module de depart independant du jeu de donnees : la cible et les regles de
nettoyage seront choisies apres selection du dataset.
"""

import os
from pathlib import Path

import pandas as pd


def charger_csv(chemin: str | os.PathLike[str]) -> pd.DataFrame:
    """Charge un CSV en DataFrame.

    Args:
        chemin: Chemin du fichier CSV a lire.
    Returns:
        Tableau des donnees chargees.
    Raises:
        FileNotFoundError: Si le fichier est absent.
        ValueError: Si le chemin n'est pas un fichier CSV ou si le CSV est vide.
        pd.errors.ParserError: Si le CSV est mal forme.
    """
    fichier = Path(os.fspath(chemin))
    if not fichier.is_file():
        raise FileNotFoundError(f"Fichier introuvable : {fichier}")
    if fichier.suffix.lower() != ".csv":
        raise ValueError("Le fichier doit avoir l'extension .csv")

    try:
        with fichier.open("r", encoding="utf-8-sig", newline="") as entree:
            donnees = pd.read_csv(entree)
    except pd.errors.EmptyDataError as erreur:
        raise ValueError("Le fichier CSV est vide") from erreur

    if donnees.empty:
        raise ValueError("Le jeu de donnees ne contient aucune ligne")
    return donnees


def compter_valeurs_manquantes(donnees: pd.DataFrame) -> dict[str, int]:
    """Renvoie le nombre de cellules manquantes par colonne.

    Args:
        donnees: Tableau a examiner.
    Returns:
        Dictionnaire associant chaque colonne a son nombre de valeurs absentes.
    """
    return {str(colonne): int(nombre) for colonne, nombre in donnees.isna().sum().items()}


def resume_donnees(donnees: pd.DataFrame) -> dict[str, object]:
    """Calcule un bref bilan d'exploration sans modifier les donnees.

    Args:
        donnees: Tableau a examiner.
    Returns:
        Nombre de lignes, colonnes, doublons et valeurs manquantes.
    """
    return {
        "nombre_lignes": int(len(donnees)),
        "nombre_colonnes": int(len(donnees.columns)),
        "colonnes": list(map(str, donnees.columns)),
        "types": {str(nom): str(type_) for nom, type_ in donnees.dtypes.items()},
        "valeurs_manquantes": compter_valeurs_manquantes(donnees),
        "nombre_doublons": int(donnees.duplicated().sum()),
    }


class JeuDeDonnees:
    """Conserve un tableau et permet son exploration sans le modifier."""

    def __init__(self, chemin: str | os.PathLike[str]) -> None:
        """Charge le CSV defini par chemin, ou transmet une erreur de lecture."""
        self._chemin = Path(os.fspath(chemin))
        self._tableau = charger_csv(self._chemin)

    def obtenir_tableau(self) -> pd.DataFrame:
        """Renvoie une copie des donnees pour proteger l'etat interne."""
        return self._tableau.copy()

    def obtenir_resume(self) -> dict[str, object]:
        """Renvoie les statistiques descriptives de base du tableau charge."""
        return resume_donnees(self._tableau)

    def __str__(self) -> str:
        """Renvoie une courte description de ce jeu de donnees."""
        return f"JeuDeDonnees({self._chemin.name}, {len(self._tableau)} lignes)"
