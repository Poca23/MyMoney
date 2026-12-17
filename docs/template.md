# Template : trois barrières de déploiement

Un dossier `deploy/` à copier dans n'importe quel projet. Il bloque le déploiement si une règle n'est pas respectée, et explique comment corriger.

## Ce que le template vérifie

| Barrière        | Fichier                    | Quand                         | Effet                   |
| --------------- | -------------------------- | ----------------------------- | ----------------------- |
| 1. Script local | `deploy/check.py`          | À la demande                  | Affiche OK ou ÉCHEC     |
| 2. Hook Git     | `deploy/pre-push`          | À chaque `git push`           | Refuse le push si ÉCHEC |
| 3. CI GitHub    | `.github/workflows/ci.yml` | À chaque push et pull request | Run rouge si ÉCHEC      |

Si vous contournez la barrière 2 (`git push --no-verify`), la barrière 3 bloque quand même.

Le script lance trois vérifications :

| Vérification              | Règle                                           |
| ------------------------- | ----------------------------------------------- |
| `verifier_longueur`       | Aucun fichier ne dépasse la limite de lignes    |
| `verifier_tests_presents` | Chaque fichier de `dossier_features` a son test |
| `verifier_tests`          | La commande de tests réussit                    |

## Convention de nommage (obligatoire, fixe)

Pour chaque fichier `<dossier_features>/<dossier>/<fichier>.<ext>`, le test est :

`<dossier_tests>/test_<dossier>_<fichier>.<ext>`

Exemple : `app/features/auth/guard.py` exige `tests/test_auth_guard.py`.

Exceptions : les fichiers `__init__` et `index` n'exigent pas de test.

## Installation dans un projet

**Prérequis** : Python 3 (le script n'a aucune dépendance), Git, un dépôt GitHub.

1. **Copiez** `deploy/` et `.github/workflows/ci.yml` à la racine du projet.
2. **Éditez** `deploy/config.json` : extensions, dossiers, commande de tests (voir tableaux ci-dessous).
3. **Installez le hook** : `sh deploy/install-hook.sh`
4. **Vérifiez** : `python3 deploy/check.py` doit afficher trois `OK`.
5. **Commitez et poussez** : la CI s'exécute (onglet Actions du dépôt).

## Configuration

| Clé                | Rôle                                      |
| ------------------ | ----------------------------------------- |
| `limite`           | Lignes maximum par fichier                |
| `extensions`       | Extensions contrôlées                     |
| `sources`          | Dossiers scannés pour la longueur         |
| `dossier_features` | Dossier dont chaque fichier exige un test |
| `dossier_tests`    | Dossier des tests                         |
| `commande_tests`   | Commande qui lance tous les tests         |

| Langage    | `extensions` | `dossier_features` | `commande_tests`       |
| ---------- | ------------ | ------------------ | ---------------------- |
| Python     | `[".py"]`    | `app/features`     | `python3 tests/run.py` |
| JavaScript | `[".js"]`    | `src/features`     | `npm test`             |
| PHP        | `[".php"]`   | `src/features`     | `vendor/bin/phpunit`   |

La CI fournie installe Python 3.14. Pour un projet Node, Java ou Go, ajoutez dans `ci.yml` l'étape d'installation du langage (`actions/setup-node`, etc.) et celle des dépendances (`npm ci`, etc.) **avant** `python3 deploy/check.py`.

## Lire un échec

Chaque message donne le fichier, le pourquoi et la correction.

| Message                     | Cause             | Correction                                              |
| --------------------------- | ----------------- | ------------------------------------------------------- |
| `… fait N lignes (max 100)` | Fichier trop long | Découpez-le                                             |
| `… n'a pas de test`         | Test manquant     | Créez le fichier indiqué                                |
| `Les tests échouent`        | Un test échoue    | Lancez la commande indiquée, corrigez la ligne signalée |

## Limites

- Le hook n'est pas versionné par Git : relancez `sh deploy/install-hook.sh` après chaque `git clone`.
- Le contrôle de longueur compte des lignes, pas la complexité.
- La convention fixe peut ne pas convenir à un outil de test qui impose ses propres noms (non vérifié pour chaque outil).

## Licence

MIT (voir `LICENSE`).
