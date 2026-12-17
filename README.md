# MyMoney

Application web qui génère et consulte des bulletins de paie à partir d'un fichier JSON.
Python 3, bibliothèque standard uniquement, base SQLite : aucune installation de dépendance.

## Démarrage

```bash
python3 -m app.main
```

Puis ouvrez l'adresse affichée dans le terminal. Créez un compte via la page d'inscription.

## Tests

```bash
python3 tests/run.py
```

Une seule commande. En cas d'échec, chaque erreur indique le fichier, la ligne, l'extrait et le type.

## Déploiement : trois barrières

```bash
python3 deploy/check.py     # barrière 1 : script local
sh deploy/install-hook.sh   # barrière 2 : installe le hook pre-push (une seule fois)
```

La barrière 3 est la CI GitHub (`.github/workflows/ci.yml`), qui relance `deploy/check.py` à chaque push.

## Configuration

| Fichier                      | Rôle                                                                   |
| ---------------------------- | ---------------------------------------------------------------------- |
| `config/rates.json`          | Taux de cotisations et plafonds (**à vérifier avant tout usage réel**) |
| `config/payslip.schema.json` | Schéma du JSON d'un bulletin                                           |
| `config/annotations.json`    | Textes d'annotation du détail                                          |

## Structure

| Dossier    | Contenu                                                   |
| ---------- | --------------------------------------------------------- |
| `app/`     | `main.py` + `features/` (1 dossier = 1 fonctionnalité)    |
| `styles/`  | `main.css` + 1 fichier CSS par style                      |
| `seeders/` | 1 fichier JSON par bulletin de démonstration              |
| `tests/`   | 1 test par fichier source : `test_<dossier>_<fichier>.py` |
| `deploy/`  | Les trois barrières                                       |
| `docs/`    | `resume.md` : résumé et feuille de route                  |

## Template réutilisable

Le dossier `deploy/` de ce projet est la source d'un **template pur** (Python, JavaScript, PHP...) : il bloque le déploiement si la longueur des fichiers, la présence des tests ou les tests eux-mêmes échouent, avec un message de correction détaillé.

- Template prêt à l'emploi : https://github.com/Poca23/deploy-template
- Guide complet : [docs/template.md](docs/template.md)

## Règles

- 100 lignes maximum par fichier.
- Sécurité : CSRF, XSS, anti-force brute, routes protégées, ré-authentification toutes les heures.
- Mobile first, confirmation avant toute modification ou suppression.
