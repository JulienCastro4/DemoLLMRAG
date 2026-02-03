# 📚 Récapitulatif Complet Python

## Table des matières
1. [Types & Variables](#types--variables)
2. [Opérateurs](#opérateurs)
3. [Structures de contrôle](#structures-de-contrôle)
4. [Fonctions](#fonctions)
5. [Collections (List, Dict, Set, Tuple)](#collections)
6. [Programmation Orientée Objet (POO)](#programmation-orientée-objet)
7. [Gestion d'erreurs](#gestion-derreurs)
8. [Particularités Python](#particularités-python)
9. [Bonnes pratiques](#bonnes-pratiques)

---

## Types & Variables

### Types de base
```python
# Entier (int)
x = 42
print(type(x))  # <class 'int'>

# Flottant (float)
y = 3.14
print(type(y))  # <class 'float'>

# Chaîne de caractères (str)
nom = "Alice"
nom = 'Bob'  # simple ou double guillemets
nom = """texte
sur plusieurs
lignes"""

# Booléen (bool)
actif = True
inactif = False

# Aucune valeur (NoneType)
valeur = None
```

### Conversion de types
```python
x = "42"
y = int(x)          # 42 (entier)
z = float(x)        # 42.0 (flottant)
s = str(123)        # "123" (chaîne)
b = bool(1)         # True
```

### Dynamique (duck typing)
```python
x = 5           # x est un entier
x = "bonjour"   # x devient une chaîne (pas d'erreur)
```

---

## Opérateurs

### Arithmétiques
```python
a = 10
b = 3

print(a + b)    # 13 (addition)
print(a - b)    # 7 (soustraction)
print(a * b)    # 30 (multiplication)
print(a / b)    # 3.333... (division flottante)
print(a // b)   # 3 (division entière)
print(a % b)    # 1 (modulo - reste)
print(a ** b)   # 1000 (puissance)
```

### Comparaison
```python
x = 5
y = 10

print(x == y)   # False (égalité)
print(x != y)   # True (inégalité)
print(x < y)    # True (inférieur)
print(x <= y)   # True (inférieur ou égal)
print(x > y)    # False (supérieur)
print(x >= y)   # False (supérieur ou égal)
```

### Logiques
```python
a = True
b = False

print(a and b)  # False (ET)
print(a or b)   # True (OU)
print(not a)    # False (NON)
```

### Appartenance & Identité
```python
x = [1, 2, 3]
print(2 in x)       # True (appartenance)
print(4 not in x)   # True

a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(a == b)       # True (même valeur)
print(a is b)       # False (références différentes)
print(a is c)       # True (même objet)
```

---

## Structures de contrôle

### if/elif/else
```python
age = 18

if age < 13:
    print("Enfant")
elif age < 18:
    print("Adolescent")
else:
    print("Adulte")

# Ternaire (one-liner)
status = "Majeur" if age >= 18 else "Mineur"
```

### Boucles (for)
```python
# Boucle simple
for i in range(5):
    print(i)  # 0, 1, 2, 3, 4

# Boucle sur une liste
fruits = ["pomme", "banane", "cerise"]
for fruit in fruits:
    print(fruit)

# Avec index (enumerate)
for idx, fruit in enumerate(fruits):
    print(f"{idx}: {fruit}")

# Boucle sur dictionnaire
personne = {"nom": "Alice", "age": 30}
for cle, valeur in personne.items():
    print(f"{cle}: {valeur}")

# Compréhension de liste
carre = [x**2 for x in range(5)]  # [0, 1, 4, 9, 16]

# Avec condition
pairs = [x for x in range(10) if x % 2 == 0]  # [0, 2, 4, 6, 8]
```

### Boucles (while)
```python
compteur = 0
while compteur < 5:
    print(compteur)
    compteur += 1

# break et continue
while True:
    commande = input("Commande (exit pour quitter): ")
    if commande == "exit":
        break
    if commande == "skip":
        continue
    print(f"Vous avez dit: {commande}")
```

---

## Fonctions

### Définition basique
```python
def bonjour():
    print("Bonjour!")

bonjour()  # Appel
```

### Avec paramètres
```python
def ajouter(a, b):
    return a + b

resultat = ajouter(3, 5)  # 8
```

### Paramètres par défaut
```python
def saluer(nom="Monde"):
    print(f"Bonjour {nom}")

saluer()              # Bonjour Monde
saluer("Alice")       # Bonjour Alice
```

### Arguments variables (*args, **kwargs)
```python
# *args = tuple de arguments positionnels
def somme(*args):
    total = 0
    for num in args:
        total += num
    return total

print(somme(1, 2, 3, 4))  # 10

# **kwargs = dictionnaire de arguments nommés
def afficher_info(**kwargs):
    for cle, valeur in kwargs.items():
        print(f"{cle}: {valeur}")

afficher_info(nom="Alice", age=30, ville="Paris")
# nom: Alice
# age: 30
# ville: Paris

# Combinaison
def fonction(a, b, *args, **kwargs):
    print(f"a={a}, b={b}")
    print(f"args={args}")
    print(f"kwargs={kwargs}")

fonction(1, 2, 3, 4, nom="Alice", ville="Paris")
```

### Type hints (annotations)
```python
def ajouter(a: int, b: int) -> int:
    return a + b

def saluer(nom: str) -> None:
    print(f"Bonjour {nom}")

def traiter(items: list[str]) -> dict[str, int]:
    return {item: len(item) for item in items}
```

### Fonctions lambda (anonymes)
```python
ajouter = lambda x, y: x + y
print(ajouter(3, 5))  # 8

# Utile avec map, filter, sorted
nombres = [1, 2, 3, 4, 5]
pairs = list(filter(lambda x: x % 2 == 0, nombres))  # [2, 4]
carres = list(map(lambda x: x**2, nombres))          # [1, 4, 9, 16, 25]
```

### Décorateurs
```python
# Fonction qui modifie une autre fonction
def decorator(func):
    def wrapper():
        print("Avant")
        func()
        print("Après")
    return wrapper

@decorator
def saluer():
    print("Bonjour!")

saluer()
# Avant
# Bonjour!
# Après

# Avec paramètres
def decorator_param(func):
    def wrapper(*args, **kwargs):
        print(f"Appel: {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@decorator_param
def ajouter(a, b):
    return a + b

ajouter(3, 5)  # Appel: ajouter
```

---

## Collections

### Listes (List)
```python
fruits = ["pomme", "banane", "cerise"]

# Accès
print(fruits[0])      # pomme
print(fruits[-1])     # cerise (dernier)

# Slicing
print(fruits[0:2])    # ['pomme', 'banane']
print(fruits[::2])    # ['pomme', 'cerise'] (tous les 2)

# Modification
fruits.append("orange")
fruits.insert(1, "raisin")
fruits.remove("banane")
fruits.pop()          # Enlève le dernier
fruits[0] = "fraise"

# Itération
for fruit in fruits:
    print(fruit)

# Méthodes
print(len(fruits))    # Longueur
print("pomme" in fruits)  # Chercher
print(fruits.index("pomme"))  # Index
fruits.sort()         # Trier
fruits.reverse()      # Inverser
```

### Tuples (immuables)
```python
coordonnees = (10, 20)
x, y = coordonnees    # Unpacking

# Pas de modification (immuable)
# coordonnees[0] = 15  # Erreur!

# Utile comme clés de dictionnaire
positions = {(0, 0): "départ", (10, 10): "fin"}
```

### Dictionnaires (Dict)
```python
personne = {
    "nom": "Alice",
    "age": 30,
    "ville": "Paris"
}

# Accès
print(personne["nom"])      # Alice
print(personne.get("age"))  # 30
print(personne.get("pays", "France"))  # France (défaut)

# Modification
personne["age"] = 31
personne["job"] = "Développeuse"

# Suppression
del personne["job"]
personne.pop("age")

# Itération
for cle in personne:
    print(cle, personne[cle])

for cle, valeur in personne.items():
    print(f"{cle}: {valeur}")

# Méthodes
print(personne.keys())      # dict_keys(['nom', 'age', 'ville'])
print(personne.values())    # dict_values(['Alice', 30, 'Paris'])
print(personne.items())     # dict_items([...])
```

### Ensembles (Set)
```python
tags = {"python", "coding", "ai"}

# Pas d'ordre, pas de doublons
tags.add("machine-learning")
tags.remove("coding")

# Opérations ensemblistes
a = {1, 2, 3}
b = {2, 3, 4}

print(a & b)    # {2, 3} (intersection)
print(a | b)    # {1, 2, 3, 4} (union)
print(a - b)    # {1} (différence)
print(a ^ b)    # {1, 4} (différence symétrique)
```

---

## Programmation Orientée Objet

### Classes basiques
```python
class Personne:
    def __init__(self, nom, age):
        self.nom = nom      # Attribut d'instance
        self.age = age
    
    def saluer(self):
        return f"Bonjour, je m'appelle {self.nom}"
    
    def avoir_age(self):
        return f"J'ai {self.age} ans"

# Création d'une instance
alice = Personne("Alice", 30)
print(alice.saluer())      # Bonjour, je m'appelle Alice
print(alice.avoir_age())   # J'ai 30 ans
```

### Attributs de classe vs d'instance
```python
class Compte:
    taux_interet = 0.02  # Attribut de classe (partagé)
    
    def __init__(self, solde):
        self.solde = solde  # Attribut d'instance
    
    @classmethod
    def creer_compte_vip(cls):
        return cls(1000)  # Crée un compte avec 1000

compte1 = Compte(500)
compte2 = Compte(700)

print(compte1.solde)        # 500
print(compte2.solde)        # 700
print(Compte.taux_interet)  # 0.02 (même pour tous)
```

### Héritage
```python
class Animal:
    def __init__(self, nom):
        self.nom = nom
    
    def faire_bruit(self):
        return "..."

class Chien(Animal):
    def faire_bruit(self):
        return f"{self.nom} aboie: Ouaf!"

class Chat(Animal):
    def faire_bruit(self):
        return f"{self.nom} miaule: Miaou!"

chien = Chien("Rex")
chat = Chat("Minou")

print(chien.faire_bruit())  # Rex aboie: Ouaf!
print(chat.faire_bruit())   # Minou miaule: Miaou!
```

### Méthodes spéciales (magic methods)
```python
class Livre:
    def __init__(self, titre, auteur):
        self.titre = titre
        self.auteur = auteur
    
    def __str__(self):
        return f"{self.titre} par {self.auteur}"
    
    def __repr__(self):
        return f"Livre('{self.titre}', '{self.auteur}')"
    
    def __len__(self):
        return len(self.titre)
    
    def __eq__(self, autre):
        return self.titre == autre.titre and self.auteur == autre.auteur

livre1 = Livre("Python 101", "Alice")
print(str(livre1))          # Python 101 par Alice
print(repr(livre1))         # Livre('Python 101', 'Alice')
print(len(livre1))          # 10 (longueur du titre)

livre2 = Livre("Python 101", "Alice")
print(livre1 == livre2)     # True
```

### Encapsulation (private/protected)
```python
class Compte:
    def __init__(self, solde):
        self.__solde = solde  # Private (__)
    
    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
    
    def obtenir_solde(self):
        return self.__solde

compte = Compte(1000)
compte.deposer(500)
print(compte.obtenir_solde())  # 1500

# Accès direct au private = mauvaise pratique
# print(compte.__solde)  # AttributeError
print(compte._Compte__solde)  # Hack: 1500 (name mangling)
```

### Properties (@property)
```python
class Cercle:
    def __init__(self, rayon):
        self._rayon = rayon
    
    @property
    def rayon(self):
        return self._rayon
    
    @rayon.setter
    def rayon(self, valeur):
        if valeur <= 0:
            raise ValueError("Rayon doit être positif")
        self._rayon = valeur
    
    @property
    def area(self):
        return 3.14159 * self._rayon ** 2

cercle = Cercle(5)
print(cercle.rayon)      # 5
print(cercle.area)       # 78.53975

cercle.rayon = 10
print(cercle.area)       # 314.159
```

### Méthodes statiques et de classe
```python
class Mathops:
    PI = 3.14159
    
    @staticmethod
    def ajouter(a, b):
        return a + b  # Pas de self, pas accès aux attributs
    
    @classmethod
    def afficher_pi(cls):
        return f"PI = {cls.PI}"  # Accès via cls

print(Mathops.ajouter(3, 5))     # 8
print(Mathops.afficher_pi())     # PI = 3.14159
```

### Polymorphisme
```python
class Forme:
    def area(self):
        pass

class Rectangle(Forme):
    def __init__(self, l, h):
        self.l = l
        self.h = h
    
    def area(self):
        return self.l * self.h

class Cercle(Forme):
    def __init__(self, r):
        self.r = r
    
    def area(self):
        return 3.14 * self.r ** 2

formes = [Rectangle(5, 10), Cercle(3)]
for forme in formes:
    print(forme.area())  # Appelle la bonne méthode
```

---

## Gestion d'erreurs

### try/except/else/finally
```python
try:
    x = int("abc")  # Erreur!
except ValueError:
    print("Valeur invalide")
except ZeroDivisionError:
    print("Division par zéro")
except Exception as e:  # Catch-all
    print(f"Erreur: {e}")
else:
    print("Pas d'erreur")  # Exécuté si try réussit
finally:
    print("Nettoyage...")  # Toujours exécuté

# Résultat:
# Valeur invalide
# Nettoyage...
```

### Lever des exceptions
```python
def valider_age(age):
    if age < 0:
        raise ValueError("L'âge ne peut pas être négatif")
    if age < 18:
        raise Exception("Doit être majeur")
    return "Valide"

try:
    valider_age(-5)
except ValueError as e:
    print(f"Erreur de valeur: {e}")
except Exception as e:
    print(f"Erreur générale: {e}")
```

### Exceptions personnalisées
```python
class AgeInvalideError(Exception):
    pass

def verifier_age(age):
    if age < 0:
        raise AgeInvalideError("L'âge ne peut pas être négatif")

try:
    verifier_age(-5)
except AgeInvalideError as e:
    print(f"Erreur: {e}")
```

---

## Particularités Python

### List comprehension vs Generator
```python
# List comprehension (liste complète en mémoire)
carres = [x**2 for x in range(1000000)]

# Generator (évaluation lazy - plus efficace)
carres_gen = (x**2 for x in range(1000000))

# Itération
for carre in carres_gen:
    if carre > 100:
        break

# Fonction générateur
def compter(n):
    i = 0
    while i < n:
        yield i
        i += 1

for num in compter(5):
    print(num)  # 0, 1, 2, 3, 4
```

### Context managers (with)
```python
# Ferme automatiquement le fichier
with open("fichier.txt", "r") as f:
    contenu = f.read()
# f est fermé automatiquement

# Utile pour les ressources
import json
with open("data.json") as f:
    data = json.load(f)
```

### String formatting
```python
nom = "Alice"
age = 30

# Old style (dépassé)
print("Nom: %s, Age: %d" % (nom, age))

# .format()
print("Nom: {}, Age: {}".format(nom, age))
print("Nom: {name}, Age: {age}".format(name=nom, age=age))

# f-strings (moderne et recommandé)
print(f"Nom: {nom}, Age: {age}")
print(f"Calcul: {2 + 3}")
print(f"Âge dans 10 ans: {age + 10}")
```

### Importations
```python
# Import direct
import os
print(os.getcwd())

# Import spécifique
from os.path import join
path = join("/tmp", "file.txt")

# Import avec alias
import json as j
data = j.load(f)

from datetime import datetime as dt
now = dt.now()

# Import tout (déconseillé)
from math import *
print(pi)
```

### Slicing avancé
```python
liste = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(liste[2:5])       # [2, 3, 4] (indices 2 à 4)
print(liste[:5])        # [0, 1, 2, 3, 4] (du début à 5)
print(liste[5:])        # [5, 6, 7, 8, 9] (de 5 à la fin)
print(liste[::2])       # [0, 2, 4, 6, 8] (tous les 2)
print(liste[::-1])      # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0] (inverse)
print(liste[-3:])       # [7, 8, 9] (derniers 3)
```

### Unpacking
```python
# Unpacking simple
a, b, c = [1, 2, 3]
print(a, b, c)  # 1 2 3

# Unpacking avec *
x, *rest, y = [1, 2, 3, 4, 5]
print(x)        # 1
print(rest)     # [2, 3, 4]
print(y)        # 5

# Unpacking de dicts
person = {"nom": "Alice", "age": 30}
nom, age = person.values()
```

### Global vs Local
```python
x = 10  # Global

def fonction():
    x = 5  # Local (différent du global)
    print(x)

fonction()  # 5
print(x)    # 10

# Modifier le global
y = 10

def modifier():
    global y
    y = 20

modifier()
print(y)    # 20
```

### Mutable vs Immutable
```python
# Immutable (int, str, tuple, float, bool)
a = 5
b = a
b = 10
print(a)  # 5 (pas modifié)

# Mutable (list, dict, set)
liste1 = [1, 2, 3]
liste2 = liste1
liste2.append(4)
print(liste1)  # [1, 2, 3, 4] (modifié!)

# Copie pour éviter
liste3 = liste1.copy()
liste3.append(5)
print(liste1)  # [1, 2, 3, 4] (pas modifié)
```

---

## Bonnes pratiques

### PEP 8 (Style guide)
```python
# Noms de variables: snake_case
user_name = "Alice"
user_age = 30

# Noms de classes: PascalCase
class UserProfile:
    pass

# Noms de constantes: UPPER_CASE
MAX_USERS = 100
PI = 3.14159

# Indentation: 4 espaces
if True:
    x = 1
    if True:
        y = 2

# Longueur des lignes: max 79 caractères
message = (
    "Ceci est un long message "
    "qui s'étend sur plusieurs lignes"
)

# Deux lignes vides entre les fonctions/classes
def fonction1():
    pass


def fonction2():
    pass


class MaClasse:
    pass
```

### Docstrings
```python
def calculer_imc(poids, taille):
    """
    Calcule l'Indice de Masse Corporelle.
    
    Args:
        poids (float): Poids en kg
        taille (float): Taille en mètres
    
    Returns:
        float: L'IMC calculé
    
    Example:
        >>> calculer_imc(70, 1.75)
        22.857142857142858
    """
    return poids / (taille ** 2)
```

### Assertions
```python
def diviser(a, b):
    assert b != 0, "Le diviseur ne peut pas être zéro"
    return a / b

diviser(10, 2)   # OK
diviser(10, 0)   # AssertionError: Le diviseur ne peut pas être zéro
```

### Logging
```python
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

logger.debug("Message de debug")
logger.info("Info")
logger.warning("Attention")
logger.error("Erreur")
logger.critical("Critique")
```

### Type checking avec mypy
```python
from typing import List, Dict, Optional, Union

def traiter_donnees(
    noms: List[str],
    config: Dict[str, int],
    email: Optional[str] = None
) -> Union[str, int]:
    """Traite les données avec types vérifiés."""
    return len(noms)

# mypy vérifie les types au développement
```

---

## Résumé rapide (pour l'entrevue!)

| Concept | Exemple |
|---------|---------|
| Variables | `x = 5`, `nom = "Alice"` |
| Types | `int`, `str`, `float`, `bool`, `list`, `dict`, `tuple`, `set` |
| Fonctions | `def ma_fonction(a, b): return a + b` |
| Lambda | `lambda x: x**2` |
| POO | Classes, héritage, polymorphisme |
| Listes | `[1, 2, 3]`, compréhension `[x**2 for x in range(5)]` |
| Dicts | `{"nom": "Alice", "age": 30}` |
| Boucles | `for x in range(10):`, `while True:` |
| Erreurs | `try/except/finally`, `raise` |
| Imports | `import os`, `from datetime import datetime` |
| F-strings | `f"Nom: {nom}, Age: {age}"` |

---

**Bonne chance à ton entrevue! 🚀**
