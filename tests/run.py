"""Commande unique : python3 tests/run.py"""

import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)


def localiser(trace):
    """Dernière ligne 'File ...' du projet dans la trace -> (fichier, ligne, extrait)."""
    trouves = re.findall(r'File "([^"]+)", line (\d+)', trace)
    chemin, ligne = [t for t in trouves if t[0].startswith(ROOT)][-1]
    extrait = open(chemin, encoding="utf-8").read().splitlines()[int(ligne) - 1].strip()
    return os.path.relpath(chemin, ROOT), ligne, extrait


def main():
    suite = unittest.defaultTestLoader.discover(
        os.path.join(ROOT, "tests"), top_level_dir=ROOT
    )
    res = unittest.TestResult()
    suite.run(res)
    echecs = res.failures + res.errors
    for test, trace in echecs:
        fichier, ligne, extrait = localiser(trace)
        print(
            f"\n[ECHEC] {test.id()}\n  fichier : {fichier}\n  ligne   : {ligne}\n  extrait : {extrait}\n  type    : {trace.strip().splitlines()[-1]}"
        )
    print(f"\n{res.testsRun} tests, {len(echecs)} échec(s)")
    sys.exit(1 if echecs else 0)


if __name__ == "__main__":
    main()
