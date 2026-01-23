"""
Module permettant de manipuler des mots français
"""
#### Imports et définition des variables globales

import random

FILENAME = "corpus.txt"
ALPHABET = list("abcdefghijklmnopqrstuvwxyz")
VOYELLES = list("aeiouy")
CONSONNES = list("bcdfghjklmnpqrstvwxz")

#### Fonctions secondaires

def read_data(filename):
    """
    >>> mots = read_data(FILENAME)
    >>> isinstance(mots, list)
    True
    >>> len(mots)
    336531
    >>> mots[1]
    'à'
    >>> mots[328570]
    'vaincre'
    >>> mots[290761]
    'sans'
    >>> mots[233574]
    'péril'
    >>> mots[221712]
    'on'
    >>> mots[324539]
    'triomphe'
    >>> mots[290761]
    'sans'
    >>> mots[166128]
    'gloire'
    """
    with open(filename, 'r', encoding='utf8') as f:
        # On utilise .strip() pour retirer le '\n' à la fin de chaque ligne
        return [line.strip() for line in f.readlines()]


def ensemble_mots(filename):
    """
    Retourne les mots contenus dans filename

    >>> mots = ensemble_mots(FILENAME)
    >>> isinstance(mots, set)
    True
    >>> len(mots)
    336531
    >>> "glomérules" in mots
    True
    >>> "glycosudrique" in mots
    False
    """
    # On réutilise read_data pour éviter la duplication de code
    # La conversion en set supprime les doublons et optimise la recherche
    return set(read_data(filename))


def mots_de_n_lettres(mots, n):
    """
    Retourne le sous ensemble des mots de n lettres

    >>> mots = ensemble_mots(FILENAME)
    >>> m15 = mots_de_n_lettres(mots, 15)
    >>> isinstance(m15, set)
    True
    >>> len(m15)
    8730
    >>> list({ len(mots_de_n_lettres(mots,i)) for i in range(15,26)})
    [4418, 2, 4, 2120, 42, 11, 205, 977, 437, 8730, 94]
    >>> sorted(list(mots_de_n_lettres(mots,23)))[0]
    'constitutionnalisassent'
    >>> sorted(list(mots_de_n_lettres(mots,24)))
    ['constitutionnalisassions', 'constitutionnaliseraient', 'hospitalo-universitaires',
     'oto-rhino-laryngologiste']
    >>> sorted(list(mots_de_n_lettres(mots,25)))
    ['anticonstitutionnellement', 'oto-rhino-laryngologistes']
    """

    return {mot for mot in mots if len(mot) == n}


def mots_avec(mots, s):
    """
    Retourne le sous ensemble des mots incluant la lettre l

    >>> mots = ensemble_mots(FILENAME)
    >>> mk = mots_avec(mots, 'k')
    >>> isinstance(mk, set)
    True
    >>> len(mk)
    1621
    >>> sorted(list(mk))[35:74:7]
    ['ankyloseraient', 'ankyloserons', 'ankylostome', 'ankylosée', 'ashkénaze', 'bachi-bouzouks']
    >>> sorted(list(mk))[147:359:38]
    ['black', 'blackboulèrent', 'cheikhs', 'cokéfierais', 'dock', 'dénickeliez']
    >>> sorted(list(mk))[999::122]
    ['képi', 'nickela', 'parkérisiez', 'semi-coke', 'stockais', 'week-end']
    """

    return {mot for mot in mots if s in mot}


def cherche1(mots, start, stop, n):
    """
    Retourne le sous ensemble des mots de n lettres commençant par start et finissant par stop

    >>> mots = ensemble_mots(FILENAME)
    >>> m_z = cherche1(mots, 'z', 'z', 7)
    >>> isinstance(m_z, set)
    True
    >>> len(m_z)
    10
    >>> sorted(list(m_z))[4:7]
    ['zinguez', 'zippiez', 'zonerez']
    """

    return {mot for mot in mots
            if len(mot) == n
            and mot.startswith(start)
            and mot.endswith(stop)}


def cherche2(mots, lstart, lmid, lstop, nmin, nmax):
    """
    Effectue une recherche complexe dans un ensemble de mots

    >>> mots = ensemble_mots(FILENAME)
    >>> mab17ez = cherche2(mots, 'a', 'b', 'z', 16, 16)
    >>> isinstance(mab17ez, set)
    True
    >>> len(mab17ez)
    1
    >>> mab17ez
    {'alphabétisassiez'}
    """

    resultats = set()

    # Conversion en tuples car startswith/endswith acceptent des tuples, pas des listes
    t_start = tuple(lstart)
    t_stop = tuple(lstop)

    for mot in mots:
        # Vérification de la longueur (le plus rapide à vérifier)
        if not nmin <= len(mot) <= nmax:
            continue

        # Vérification début et fin
        if not mot.startswith(t_start):
            continue
        if not mot.endswith(t_stop):
            continue

        # Vérification de la partie médiane
        # La chaine doit être présente mais ni au début ni à la fin absolue.
        # Slicing mot[1:-1] retire la première et la dernière lettre
        for mid in lmid:
            if len(mot) > 2 and mid in mot[1:-1]:
                resultats.add(mot)
                break # On a trouvé une correspondance valide pour ce mot, on passe au suivant

    return resultats


def main():
    """
    Fonction main du module
    """
    mots = read_data(FILENAME)
    ens = ensemble_mots(FILENAME)
    print( [ mot for mot in ["chronophage", "procrastinateur", "dangerosité", "gratifiant"]
            if mot in ens ] )
    m17 = mots_de_n_lettres(ens, 17)
    print(len(m17))
    print( random.sample(list(m17), 10) )
    mk = mots_avec(ens, 'k')
    print(len(mk))
    print( random.sample(list(mk), 5) )
    moo = mots_avec(ens, 'oo')
    print(len(moo))
    print( random.sample(list(moo), 5) )
    mz14 = cherche1(ens, 'z', '', 14)
    print(mz14)
    m21z = cherche1(ens, '', 'z', 18)
    print(m21z)
    m_z = cherche1(mots, 'z', 'z', 7)
    print(m_z)
    mab17ez = mots_avec(cherche1(ens, 'sur', 'ons', 17), 'x')
    print(mab17ez)
    mab17ez = cherche2(mots, 'a', 'b', 'z', 16, 16)
    print(mab17ez)



if __name__ == "__main__":
    main()
