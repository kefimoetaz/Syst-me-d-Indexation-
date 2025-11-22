# -*- coding: utf-8 -*-
"""
Module pour indexer tous les fichiers du corpus
"""

import os
from preprocess import nettoyer_texte
from inverted_index import IndexInverse


def indexer_corpus(dossier_corpus):
    """
    Lit tous les fichiers texte du dossier corpus et crée l'index
    
    Args:
        dossier_corpus (str): Chemin vers le dossier contenant les fichiers
    
    Returns:
        IndexInverse: L'index inversé construit
    """
    # Créer un nouvel index
    index = IndexInverse()
    
    # Vérifier que le dossier existe
    if not os.path.exists(dossier_corpus):
        print(f"Erreur : Le dossier '{dossier_corpus}' n'existe pas.")
        return index
    
    # Lire tous les fichiers du dossier
    fichiers = [f for f in os.listdir(dossier_corpus) if f.endswith('.txt')]
    
    if not fichiers:
        print(f"Aucun fichier .txt trouvé dans '{dossier_corpus}'")
        return index
    
    print(f"Indexation de {len(fichiers)} fichier(s)...")
    
    # Pour chaque fichier texte
    for nom_fichier in fichiers:
        chemin_complet = os.path.join(dossier_corpus, nom_fichier)
        
        try:
            # Lire le contenu du fichier
            with open(chemin_complet, 'r', encoding='utf-8') as f:
                contenu = f.read()
            
            # Nettoyer le texte
            mots_nettoyes = nettoyer_texte(contenu)
            
            # Ajouter à l'index
            index.ajouter_document(nom_fichier, mots_nettoyes)
            
            print(f"  ✓ {nom_fichier} indexé ({len(mots_nettoyes)} mots)")
        
        except Exception as e:
            print(f"  ✗ Erreur avec {nom_fichier}: {e}")
    
    return index
