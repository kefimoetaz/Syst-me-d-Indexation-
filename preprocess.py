# -*- coding: utf-8 -*-
"""
Module de prétraitement de texte
Nettoie et prépare les textes pour l'indexation
"""

import string
import nltk
from nltk.corpus import stopwords

# Télécharger les stopwords français (à faire une seule fois)
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    print("Téléchargement des stopwords français...")
    nltk.download('stopwords', quiet=True)

# Liste des mots vides en français
try:
    STOPWORDS_FR = set(stopwords.words('french'))
except:
    print("Erreur : Impossible de charger les stopwords. Utilisation d'une liste vide.")
    STOPWORDS_FR = set()


def nettoyer_texte(texte):
    """
    Nettoie un texte : minuscules, sans ponctuation, sans stopwords
    
    Args:
        texte (str): Le texte brut à nettoyer
    
    Returns:
        list: Liste de mots nettoyés
    """
    # 1. Mettre en minuscules
    texte = texte.lower()
    
    # 2. Enlever la ponctuation
    texte = texte.translate(str.maketrans('', '', string.punctuation))
    
    # 3. Découper en mots
    mots = texte.split()
    
    # 4. Enlever les stopwords (mots vides)
    mots_nettoyes = [mot for mot in mots if mot not in STOPWORDS_FR and len(mot) > 1]
    
    return mots_nettoyes
