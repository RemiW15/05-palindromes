"""
Module principal pour vérifier les palindromes.
Ce module contient une fonction de vérification et un appel principal.
"""

#### Fonction secondaire
def ispalindrome(s):
    """
    Vérifie si la chaîne s est un palindrome.
    Retourne True si c'est le cas, False sinon.
    """
    # 1. Définir les transformations
    accents = "àâäéèêëîïôöùûüç"
    sans_accents = "aaaeeeeiioouuuc"
    # Caractères à supprimer (ponctuation + espace)
    ponctuation = " .,;:-?!'()"

    # Création de la table de traduction
    table = str.maketrans(accents, sans_accents, ponctuation)

    # 2. Nettoyage
    s_propre = s.lower().translate(table)

    # 3. Vérification par Slicing (l'endroit est égal à l'envers)
    return s_propre == s_propre[::-1]

#### Fonction principale
def main():
    """
    Fonction principale qui teste la fonction ispalindrome
    avec une liste de mots prédéfinis.
    """
    # vos appels à la fonction secondaire ici
    for s in ["radar", "kayak", "level", "rotor", "civique", "deifie"]:
        print(s, ispalindrome(s))


if __name__ == "__main__":
    main()
