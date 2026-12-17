import os
import subprocess
import sys
from pathlib import Path

os.chdir(Path(__file__).resolve().parent.parent)
SOURCES = ["app", "styles", "tests", "deploy"]
EXTENSIONS = {".py", ".css"}
LIMITE = 100


def fichiers():
    for dossier in SOURCES:
        for p in sorted(Path(dossier).rglob("*")):
            if p.suffix in EXTENSIONS and "__pycache__" not in p.parts:
                yield p


def verifier_longueur():
    for p in fichiers():
        n = len(p.read_text(encoding="utf-8").splitlines())
        if n > LIMITE:
            return (
                f"{p} fait {n} lignes (max {LIMITE}). Pourquoi : règle "
                f"« 100 lignes max par fichier ». Correction : découpez "
                f"ce fichier en deux (1 fichier = 1 fonctionnalité)."
            )


def verifier_tests_presents():
    tests = [t.name for t in Path("tests").glob("test_*.py")]
    for p in sorted(Path("app/features").rglob("*.py")):
        if p.name == "__init__.py" or "__pycache__" in p.parts:
            continue
        mots = (p.stem, p.parent.name)
        if not any(m in t for m in mots for t in tests):
            return (
                f"{p} n'a pas de test. Pourquoi : règle TDD. Correction : "
                f"créez tests/test_{p.parent.name}_{p.stem}.py (le nom "
                f"doit contenir « {p.stem} » ou « {p.parent.name} ») avec "
                f"au moins un test pour ce fichier."
            )


def verifier_tests():
    r = subprocess.run([sys.executable, "tests/run.py"], capture_output=True, text=True)
    if r.returncode != 0:
        return (
            f"Les tests échouent :\n{r.stdout}{r.stderr}\n"
            f"Pourquoi : on ne déploie pas du code cassé (cela inclut "
            f"la validité des seeders, testée par test_seeders.py). "
            f"Correction : lancez « python3 tests/run.py », corrigez le "
            f"fichier et la ligne indiqués ci-dessus."
        )


def main():
    ok = True
    for etape in (verifier_longueur, verifier_tests_presents, verifier_tests):
        erreur = etape()
        print(("OK     " if not erreur else "ÉCHEC  ") + etape.__name__)
        if erreur:
            print(f"\n{erreur}\n")
            ok = False
    print("\nDéploiement autorisé." if ok else "\nDéploiement BLOQUÉ.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
