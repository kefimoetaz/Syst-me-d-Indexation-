# -*- coding: utf-8 -*-
"""
Module pour créer et gérer l'index inversé
Un index inversé associe chaque mot aux documents qui le contiennent
"""

from collections import defaultdict


class IndexInverse:
    """
    Classe pour gérer l'index inversé
    """
    
    def __init__(self):
        """
        Initialise un index vide
        L'index est un dictionnaire : {mot: [doc1, doc2, ...]}
        """
        self.index = defaultdict(list)
    
    def ajouter_document(self, nom_document, mots):
        """
        Ajoute un document à l'index
        
        Args:
            nom_document (str): Le nom du fichier
            mots (list): Liste de mots nettoyés du document
        """
        # Pour chaque mot unique du document
        for mot in set(mots):
            # Ajouter le document à la liste de ce mot
            if nom_document not in self.index[mot]:
                self.index[mot].append(nom_document)
    
    def rechercher(self, mot):
        """
        Recherche un mot dans l'index
        
        Args:
            mot (str): Le mot à rechercher
        
        Returns:
            list: Liste des documents contenant ce mot
        """
        mot = mot.lower()
        return self.index.get(mot, [])
    
    def afficher_stats(self):
        """
        Affiche des statistiques sur l'index
        """
        print(f"Nombre de mots indexés : {len(self.index)}")
        print(f"Nombre total de documents : {len(set(doc for docs in self.index.values() for doc in docs))}")
