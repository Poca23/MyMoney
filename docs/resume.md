# MyMoney : résumé du projet

## 1. Vue d'ensemble

| Élément      | Détail                                                                                                  |
| ------------ | ------------------------------------------------------------------------------------------------------- |
| Nom          | MyMoney                                                                                                 |
| Objectif     | Application web qui génère et consulte des bulletins de paie à partir d'un JSON                         |
| Entrée       | Fichier JSON (schéma dans `config/payslip.schema.json`)                                                 |
| Taux         | Les plus récents connus, sans recherche, dans `config/rates.json`. Date de référence : 16 décembre 2026 |
| Durée        | 1 h 30, périmètre MVP                                                                                   |
| Méthode      | SDLC, TDD                                                                                               |
| Rôle de l'IA | Dev sénior, product manager, assistante chef de projet                                                  |
| Principe     | Le plus simple possible, avec le moins de code possible, éco-intelligent                                |

**Point d'attention** : les taux de cotisations sont à vérifier avant tout usage réel. Ils sont dans un fichier unique (`config/rates.json`) pour être corrigés en quelques secondes.

## 2. Décisions validées

| Sujet           | Décision                                                                           |
| --------------- | ---------------------------------------------------------------------------------- |
| Stack           | Python 3, bibliothèque standard uniquement : zéro dépendance, rien de payant       |
| Base de données | SQLite (fichier `data/mymoney.db`, sans serveur, non versionné)                    |
| Rendu           | Web, PDF (impression navigateur), Excel (CSV compatible), avec aperçu avant export |
| Déploiement     | Trois barrières bloquantes : script local, hook Git, CI GitHub                     |
| Dépôt           | GitHub, privé                                                                      |

## 3. Règles permanentes

- **Code** : 1 fichier = 1 fonctionnalité ou 1 style ; un main pour les fonctionnalités, un main pour les styles ; 100 lignes maximum par fichier ; 1 fichier par seed.
- **Sécurité** : authentification, CSRF, XSS, anti-force brute, injections, routes protégées, ré-authentification toutes les heures.
- **Tests** : TDD, commande unique, erreurs localisées (fichier, ligne, extrait, type).
- **Nomenclature des tests** : `app/features/<dossier>/<fichier>.py` exige `tests/test_<dossier>_<fichier>.py`.
- **UX** : mobile first, feedback sur chaque action, confirmation pour toute édition, ajout ou suppression, slugs propres.

## 4. Fonctionnalités du MVP

| Fonctionnalité                                                                                   | Dossier                          |
| ------------------------------------------------------------------------------------------------ | -------------------------------- |
| Authentification (inscription, connexion, déconnexion, anti-force brute, CSRF, XSS, ré-auth 1 h) | `app/features/auth`              |
| Compte utilisateur (email, mot de passe, suppression avec confirmation)                          | `app/features/account`           |
| Tableau de bord (3 derniers bulletins consultés), liste, archives (plus de 5 ans)                | `app/features/payslip_list`      |
| Détail annoté d'un bulletin                                                                      | `app/features/payslip_detail`    |
| Validation du JSON avec erreurs localisées                                                       | `app/features/json_validator`    |
| Calculs (brut, cotisations, net)                                                                 | `app/features/payslip_generator` |
| Exports : aperçu, PDF, Excel (CSV)                                                               | `app/features/export`            |
| Mise en page commune                                                                             | `app/features/layout`            |
| Service des feuilles de style                                                                    | `app/features/styles`            |

## 5. Architecture réelle

```
MyMoney/
├── app/
│   ├── main.py            main des fonctionnalités (serveur HTTP, base, routes)
│   ├── seed.py            charge les seeders en base
│   └── features/          1 dossier = 1 fonctionnalité
├── config/                rates.json, payslip.schema.json, annotations.json
├── styles/                main.css + 1 fichier CSS par style
├── seeders/               payslip-01.json ... payslip-04.json
├── tests/                 run.py (commande unique) + 1 test par fichier source
├── deploy/                check.py, pre-push, install-hook.sh
├── .github/workflows/     ci.yml
└── docs/                  resume.md
```

## 6. Feuille de route

| #   | Étape                                        | Statut |
| --- | -------------------------------------------- | ------ |
| 1   | Schéma JSON et taux configurables            | ✅     |
| 2   | Stack sans dépendance et structure           | ✅     |
| 3   | Socle : mains, commande unique de tests      | ✅     |
| 4   | Validation JSON et moteur de calcul (TDD)    | ✅     |
| 5   | Seeders (1 fichier par seed)                 | ✅     |
| 6   | Authentification et sécurité                 | ✅     |
| 7   | Détail annoté du bulletin                    | ✅     |
| 8   | Tableau de bord, liste, archives             | ✅     |
| 9   | Compte utilisateur                           | ✅     |
| 10  | Aperçu, impression/PDF, export Excel         | ✅     |
| 11  | Feedbacks, confirmations, erreurs localisées | ✅     |
| 12  | Trois barrières de déploiement               | ✅     |
| 13  | Revue finale                                 | ✅     |

## 7. Les trois barrières de déploiement (toutes prouvées)

| Barrière        | Fichier                    | Rôle                                                           | Preuve                         |
| --------------- | -------------------------- | -------------------------------------------------------------- | ------------------------------ |
| 1. Script local | `deploy/check.py`          | Longueur ≤ 100 lignes, un test par fichier source, tests verts | Trois `OK` en local            |
| 2. Hook Git     | `deploy/pre-push`          | Lance `check.py` avant chaque push                             | Push refusé avec `orphelin.py` |
| 3. CI GitHub    | `.github/workflows/ci.yml` | Relance `check.py` sur chaque push                             | Run rouge puis vert            |

Si le hook est contourné (`--no-verify`), la CI bloque quand même.

## 8. Revue finale

- Aucun fichier `.db`, secret ou `.env` suivi par Git.
- Imports : uniquement la bibliothèque standard.
- Dossier `dashboard` vide supprimé (le tableau de bord vit dans `payslip_list`).
- Commande unique de tests : `python3 tests/run.py`.

## 9. Dette connue et suites possibles

- Les tests de `account` sont dupliqués sous deux noms (`test_account_actions.py`, `test_account_routes.py`) : à élaguer plus tard.
- Taux de cotisations à vérifier avant tout usage réel.
- Avertissement CI « Node.js 20 déprécié » : sans effet, à traiter si GitHub force la mise à jour des actions.
