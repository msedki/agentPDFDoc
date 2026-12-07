# Revue indépendante du correctif d'historique CI — 7 décembre 2026

## Avis

**Avis favorable au correctif limité à l'historique du checkout candidat.**
Il rétablit les données Git nécessaires au contrôle documentaire existant.
Le test documentaire et la date du document sont conservés à l'identique.
Aucun défaut bloquant supplémentaire n'a été identifié dans ce diff.

La revue porte sur le [workflow I7](../../.github/workflows/i7-native.yml),
son [test de contrat](../../tests/unit/test_i7_native_ci.py), le
[test documentaire existant](../../tests/unit/test_docs_linux_kit.py) et les
[preuves publiques de CI3](artifacts/i7-ci-attempt3-2026-12-07/receipt.json).

## Cause vérifiée

Le reçu public de [CI3, run 47721933829](https://github.com/msedki/agentPDFDoc/actions/runs/47721933829)
conserve **5 663 PASS, 1 FAIL, 24 SKIP et 48 deselected en 335,44 s**.
Le seul échec compare la date documentaire du 6 décembre à une date Git
du 7 décembre. La même exécution consigne 531 zombies adoptés récoltés,
aucun arrêt forcé et aucun processus possédé restant ; ces mesures concernent
le contrôleur portable, pas l'arrêt de services natifs.

La [reproduction Git réelle de l'intégrateur](artifacts/i7-ci-attempt3-2026-12-07/history-reproduction.json)
compare l'historique complet au clone de profondeur un, sans checkout :

| Historique consulté au commit de CI3 | Dernier commit rendu pour les quatre sources du kit |
| --- | --- |
| Complet | `7cd398399c98701309ace0498be3f149ae4e276d`, 9 novembre 2026 à 05:06:26 UTC |
| Profondeur un | `b8c3d03ef2e58ea899a01c4bab18dc554e8e263f`, 7 décembre 2026 à 00:22:08 UTC |

Le réviseur a relancé indépendamment la recherche dans l'historique complet :

```sh
git log b8c3d03ef2e58ea899a01c4bab18dc554e8e263f -1 --format='%H %cI' -- tools/dist/linux_kit.py tools/dist/linux_install.py tools/dist/install.sh tools/dist/linux_profiles.py
```

Elle retrouve exactement le commit du **9 novembre**, compatible avec la date
documentaire du **6 décembre**. Le résultat du clone superficiel provient de
la reproduction publique de l'intégrateur ; aucun nouveau clone n'a été créé
par le réviseur.

La [documentation primaire Git sur les dépôts superficiels](https://git-scm.com/docs/shallow)
explique que la frontière est traitée comme une racine et interrompt la
traversée de l'historique. Le [README officiel de checkout v7.0.1](https://raw.githubusercontent.com/actions/checkout/v7.0.1/README.md)
documente `fetch-depth: 0` pour obtenir l'historique complet. Ces contrats
expliquent le résultat observé sans attribuer une modification récente aux
sources du kit.

## Correction examinée

Le diff change uniquement `fetch-depth: 1` en `fetch-depth: 0` pour le
checkout **candidat**, avec un commentaire explicatif, et ajoute l'assertion
correspondante au test du workflow. Le candidat reste lié à `${{ github.sha }}`.
Le checkout de référence conserve son SHA figé `9930d5b434ad23c9f6b2b3e16ce36fda7f0c417c`
et sa profondeur un. Les actions épinglées, permissions, critères de succès,
budgets du produit et mécanismes de collecte restent inchangés dans ce diff.

La comparaison suivante au commit de CI3 est vide et retourne zéro :

```sh
git diff --exit-code b8c3d03ef2e58ea899a01c4bab18dc554e8e263f -- tests/unit/test_docs_linux_kit.py docs/deploiement/DEPLOIEMENT.md
```

Elle confirme la conservation du test, de son assertion de fraîcheur et du
[document de déploiement](../../docs/deploiement/DEPLOIEMENT.md).

## Validation ciblée et empreintes

```sh
.venv/bin/python -m pytest -q tests/unit/test_docs_linux_kit.py::test_no_document_denies_the_linux_kit tests/unit/test_i7_native_ci.py::test_workflow_is_minimal_scoped_immutable_and_public_artifact_only
```

**Résultat indépendant : 2 PASS en 0,61 s.** Il valide le contrôle documentaire
inchangé avec l'historique disponible et le nouveau contrat de profondeur du
workflow. Le passage et son résultat ont été observés dans le retour d'exécution.

| Fichier relu | SHA-256 |
| --- | --- |
| `.github/workflows/i7-native.yml` | `84b1a73c9afd4645bd4e7468f9e3836700010e097f3f286abbf6a43f45e8ac83` |
| `tests/unit/test_i7_native_ci.py` | `7230457e03be12e2763e09e6e2157af453b3a4ec69402ba5520b550ff838a8a6` |
| `tests/unit/test_docs_linux_kit.py`, inchangé | `d98875a6bf154a80e56e7ec6ddcce10ddd1ccfce842caf9ecc4a910c1b91034a` |

## Limites

La revue n'a relancé ni suite globale, ni traitement DOCX, ni modèle, ni mesure
native. Aucun oracle ou corpus FINAL n'a été ouvert. CI3 reste un échec conservé
avant provisionnement natif, avec **0 position exécutée sur 8 prévues** et
FINAL `NOT_RUN`. La conformité locale du correctif ne remplace pas la prochaine
preuve CI. Le réviseur n'a modifié que ce rapport.
