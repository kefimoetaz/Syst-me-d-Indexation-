# -*- coding: utf-8 -*-
"""
Interface en ligne de commande pour le système de recherche
"""

from search import indexer_corpus


def main():
    """
    Fonction principale de l'interface utilisateur
    """
    print("=" * 50)
    print("  SYSTÈME DE RECHERCHE DE DOCUMENTS")
    print("=" * 50)
    print()
    
    # Indexer tous les documents du dossier corpus
    index = indexer_corpus('corpus')
    print()
    
    # Afficher les statistiques
    index.afficher_stats()
    print()
    print("-" * 50)
    print()
    
    # Boucle de recherche
    while True:
        # Demander un mot à l'utilisateur
        mot = input("Tape un mot (ou 'quit' pour quitter) : ").strip()
        
        # Quitter si l'utilisateur tape 'quit'
        if mot.lower() == 'quit':
            print("Au revoir !")
            break
        
        # Si l'utilisateur n'a rien tapé
        if not mot:
            continue
        
        # Rechercher le mot dans l'index
        resultats = index.rechercher(mot)
        
        # Afficher les résultats
        print()
        if resultats:
            print(f"✓ Le mot '{mot}' a été trouvé dans {len(resultats)} document(s) :")
            for doc in resultats:
                print(f"  - {doc}")
        else:
            print(f"✗ Le mot '{mot}' n'a pas été trouvé dans les documents.")
        
        print()


if __name__ == "__main__":
    main()
