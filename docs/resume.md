# Résumé complet du projet **MyMoney** (version mise à jour)

## 1. Vue d'ensemble

| Élément                | Détail                                                                                                                                   |
| ---------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| **Nom**                | **MyMoney**                                                                                                                              |
| **Objectif**           | Application web qui génère et consulte des bulletins de paie à partir de données JSON                                                    |
| **Entrée**             | Fichier JSON (schéma conçu par l'IA : simple, précis, organisé)                                                                          |
| **Règles de paie**     | Taux les plus récents connus de l'IA, **sans recherche** (pas le temps), à reconfigurer facilement. Date de référence : 16 décembre 2026 |
| **Livrable**           | L'application MyMoney                                                                                                                    |
| **Durée**              | 1 h 30, périmètre **MVP** validé                                                                                                         |
| **Méthode**            | SDLC                                                                                                                                     |
| **Rôle de l'IA**       | Dev sénior + product manager + assistante chef de projet                                                                                 |
| **Principe directeur** | Éco-intelligent, sain, pérenne, durable ; **le plus simple possible, avec le moins de code possible**                                    |

Les trois articles (Pivot to AI, Codemanship, The Register) restent des références optionnelles. Leurs titres portent sur l'impact de l'IA dans l'apprentissage et le développement ; je ne les ai pas lus.

## 2. Décisions validées

| Sujet                       | Décision                                                                                                                   |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| **Stack**                   | La plus simple et efficace pour 1 h 30. **Zéro dépendance, rien de payant** (bibliothèque standard uniquement)             |
| **Taux 2026**               | Ceux que l'IA connaît au plus récent. Stockés dans **un fichier de configuration unique**, modifiable en quelques secondes |
| **Format JSON**             | Conçu par l'IA : simple, précis, organisé                                                                                  |
| **Rendu**                   | **Web + PDF + export Excel**, avec un **aperçu avant export/impression** propre et simple                                  |
| **Stockage**                | Base de données légère (sans serveur à installer)                                                                          |
| **Pipeline de déploiement** | **Trois barrières** : script local, hook Git, CI. Si l'une est contournée, les deux autres bloquent encore                 |
| **Périmètre**               | **MVP**                                                                                                                    |

**Point d'attention :** les taux sont à vérifier avant tout usage réel, car l'IA ne garantit pas qu'ils soient à jour en décembre 2026. La configuration unique sert justement à cela.

## 3. Règles permanentes (à relire et appliquer à chaque prompt)

**Qualités :** scalable · maintenable · robuste · performante · éco-intelligente.

**Code :**

- 1 fichier = 1 fonctionnalité, 1 fichier = 1 style.
- 1 `main` qui appelle les fonctionnalités, 1 `main` qui appelle les styles.
- **100 lignes maximum par fichier**, sinon découpage.
- Code minimal et le plus simple possible.
- 1 fichier par seed de bulletin, dans son propre dossier de seeders.

**Sécurité :** authentification, CSRF, XSS, force brute, injections et autres attaques ; routes protégées ; **ré-authentification toutes les heures**.

**Tests :**

- TDD pour chaque fichier, avec **une commande unique** pour tout lancer.
- Erreurs localisées : **fichier, ligne, extrait de la ligne, type d'erreur**.
- **Tests de déploiement bloquants** avec explication claire et détaillée de la correction.

**UX/UI :**

- Mobile first, user-friendly.
- Feedback sur toute action ou erreur.
- **Confirmation** pour toute édition, ajout ou suppression.
- Slugs propres dans les URL.

**Méthode :** précision sur le où, le pourquoi et le comment ; avancement étape par étape avec feuille de route (fait / en cours / à faire).

## 4. Fonctionnalités du MVP

### A. Authentification et sécurité

- Inscription, connexion, déconnexion.
- Anti-force brute, protection CSRF et XSS.
- Routes protégées, ré-authentification toutes les heures.

### B. Compte utilisateur

- Préférences, changement de mot de passe et d'email, suppression du compte (avec confirmation).

### C. Tableau de bord

- Les **3 derniers bulletins consultés**.
- Lien vers la **liste complète**.
- Lien vers les **archives** (bulletins de plus de 5 ans).

### D. Liste et archives

- Actifs (moins de 5 ans) et archivés (plus de 5 ans), séparés.

### E. Détail d'un bulletin

- Affichage complet, avec **annotation simple et concise** pour chaque terme et chaque colonne.

### F. Génération depuis JSON

- Validation du JSON avec erreurs localisées.
- Calculs (brut, cotisations, net) à partir de la configuration des taux.

### G. Exports

- **Aperçu** propre avant export ou impression.
- **PDF** (via impression navigateur, sans dépendance).
- **Excel** (génération d'un format compatible sans bibliothèque, par exemple CSV ouvrable dans Excel).

### H. Transversal

- Slugs clairs, feedback partout, confirmations.

## 5. Architecture cible

```
/mymoney
  /app
    main                    (appelle toutes les fonctionnalités)
    /features
      auth/  account/  dashboard/  payslip-list/
      payslip-detail/  payslip-generator/  json-validator/
      export/               (aperçu, PDF, Excel)
  /config
    rates                   (taux de cotisations, plafonds : fichier unique modifiable)
  /styles
    main                    (appelle tous les styles)
    (1 fichier par style)
  /seeders
    payslip-01/ ... payslip-N/
  /tests
    (1 fichier de test par fichier source)
  /deploy
    check-local             (barrière 1 : script local)
    git-hook                (barrière 2 : hook Git, ex. pre-push)
    ci-workflow             (barrière 3 : CI gratuite)
```

## 6. Feuille de route

**Légende : ✅ fait | 🔄 en cours | ⬜ à faire**

| #   | Étape                                                          | Statut |
| --- | -------------------------------------------------------------- | ------ |
| 1   | Analyse, **schéma JSON** et fichier de **taux configurables**  | ⬜     |
| 2   | Choix de la stack sans dépendance et structure de dossiers     | ⬜     |
| 3   | Socle : mains, commande unique de tests                        | ⬜     |
| 4   | Validation JSON et moteur de calcul (TDD)                      | ⬜     |
| 5   | Seeders (1 fichier par seed)                                   | ⬜     |
| 6   | Authentification et sécurité                                   | ⬜     |
| 7   | Détail annoté du bulletin                                      | ⬜     |
| 8   | Tableau de bord, liste, archives                               | ⬜     |
| 9   | Compte utilisateur                                             | ⬜     |
| 10  | Aperçu, impression/PDF, export Excel                           | ⬜     |
| 11  | Feedbacks, confirmations, erreurs localisées                   | ⬜     |
| 12  | **Trois barrières de déploiement** avec messages de correction | ⬜     |
| 13  | Revue finale selon la checklist                                | ⬜     |

## 7. Checklist à relire à chaque étape

`scalable · maintenable · robuste · performant · éco-intelligent · 1 fichier = 1 fonctionnalité/style · main fonctionnel · main de styles · ≤ 100 lignes · sécurité · mobile first · UX/UI · précision (où/pourquoi/comment) · feuille de route · TDD + commande unique · 3 barrières de déploiement · erreurs localisées · compte · tableau de bord · détail annoté · exports (aperçu, PDF, Excel) · slugs · feedback + confirmation · routes protégées + ré-auth 1 h · code minimal · zéro dépendance, zéro coût · taux configurables · seeders séparés`

## 8. Prochaine action

Je propose de lancer l'**étape 1** : le schéma JSON d'un bulletin et le fichier de taux configurables, puis de choisir la stack sans dépendance à l'étape 2. Voulez-vous que je commence ?
