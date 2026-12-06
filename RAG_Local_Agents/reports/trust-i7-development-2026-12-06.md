# I7 — développement du contrat de propriété et des conditions

**Date :** 6 décembre 2026, UTC.
**Périmètre :** développement et régressions contractuelles, avant qualification native et jeu réservé.
**Référence produit :** `9930d5b434ad23c9f6b2b3e16ce36fda7f0c417c`.
**Candidat :** fichiers de travail identifiés par les quatre SHA-256 ci-dessous ; aucun commit créé par l’auteur de ce lot.

## Résultat local

Après la reprise d’intégration décrite ci-dessous, la suite ciblée passe **592/592 tests**, dont **126 cas I7 de développement** et le test historique d’ablation. La première exécution ciblée de **585/585 tests** reste conservée. La matrice supplémentaire appariée passe de **11/26** cas conformes à l’annotation sur la référence à **26/26** sur le candidat : **8/14 → 14/14 positifs** et **3/12 → 12/12 limites**. Toutes les citations complètes demandées dans cette matrice sont présentes dans le rendu candidat, et ses 26 validations d’appui sont `passed`. Les 26 observations sont strictement identiques avant et après cette reprise d’intégration.

La revue indépendante rapporte **30/30 sondes**, puis **256 tests ciblés réussis** au premier gel. Sa reprise sur le candidat courant passe **15/15 sondes** et **45 tests sélectionnés**. Voir le [rapport de revue indépendante](trust-i7-independent-review-2026-12-06.md). Ces ensembles se recouvrent partiellement : leurs dénominateurs ne sont pas additionnés.

Ces résultats ne constituent ni un score du jeu réservé, ni une qualification de l’extraction, du retrieval ou du modèle. Le catalogue, le contrat, le rendu et la vérification d’appui sont réels ; les tests utilisent le compteur de caractères existant et des plans de références explicites. Aucune exécution native n’est attribuée à ce rapport. Les gates portables globaux, la recette native et l’intégration sont rapportés séparément.

## Correction et invariants

L’admission des faits numériques vérifie désormais la propriété demandée par le composant de question et par sa grandeur. Une demande générique conserve les propriétés disponibles ; les demandes multiples ou inversées conservent leurs obligations. La citation reste intégrale même quand une seule de ses relations répond à la demande.

Une projection lexicale de la question sépare les conditions explicites du descripteur de la grandeur demandée. Cette projection sert à la propriété, au rôle, à la borne et à la garantie demandés. Elle conserve un ancrage écrit de la grandeur en dehors de la condition et ne réécrit ni la question publique, ni la source, ni les offsets. Les introducteurs d’exception ne contaminent plus le descripteur local de la valeur source.

Le parseur commun des points numériques conserve le **nom complet** de la condition. Un syntagme opaque est comparé littéralement, avec sa casse technique ; seuls les nominaux de la grammaire connue bénéficient de la normalisation nominale. Ainsi, `peak Iout` reste distinct de `peak iout`, de `average Iout` et de `Iout`. Les alias techniques explicites et la conversion Decimal des unités conservent leur fonctionnement. Les séparateurs, dont la virgule, peuvent borner un nom ; aucun seuil arbitraire en nombre de mots ne le réduit à son suffixe. La recherche des bornes parcourt des segments successifs entre points, sans repartir du début du document pour chaque point.

Les formulations comportant un opérateur logique, une phrase verbale ou une syntaxe non reconnue restent des limites explicites `point_condition_name_not_supported`. Elles ne deviennent ni des points affirmés ni une preuve permettant d’écarter une négation ultérieure. Les offsets rejetés restent disponibles pour conserver le contexte et expliquer la limite.

Enfin, une exception sur une autre variable n’est plus réputée disjointe. Une valeur différente de la **même variable explicitement établie** doit prouver que l’exception ne s’applique pas. Une égalité au point exclu continue à opposer son veto. Les contrôles couvrent également les conditions générales, leurs remplacements locaux et l’enveloppe littérale d’une négation répétée.

## Contre-exemples réparés

| Défaut constaté | Exemple de développement | Comportement candidat |
|---|---|---|
| Relation non demandée admise | Demande de tension d’entrée ; source donnant entrée 4,1 V et sortie 8,3 V | Seule la relation d’entrée est admise ; les deux valeurs restent dans la citation |
| Descripteur de condition confondu avec propriété demandée | Tension d’entrée demandée à `output current = 17 mA` | La demande porte sur l’entrée ; la condition garde son identité complète |
| Deux variables réduites au mot `current` | Question à `output current = 17 mA`, source à `input current = 17 mA` | Limite ; aucune relation admise à ce point |
| Préfixe nominal inconnu perdu | Question à `peak output current`, source à `average output current` | Limite ; les noms complets diffèrent |
| Casse technique perdue dans un nom opaque | Question à `peak Iout`, source à `peak iout` | Limite ; la casse n’est pas effacée |
| Exception d’une autre variable supposée sans effet | Source à `output current = 17 mA`, sauf `input current = 17 mA` ou `19 mA` | Limite tant que la disjonction n’est pas établie |
| Borne de la condition transférée à la valeur | Tension d’entrée demandée à `maximum current = 17 mA` | La condition ne demande pas une tension maximale |

## Matrice appariée de 26 cas

Le [script reproductible](artifacts/i7-development-2026-12-06/condition-matrix.py), la [référence](artifacts/i7-development-2026-12-06/condition-matrix-baseline.json), le [candidat courant](artifacts/i7-development-2026-12-06/condition-matrix-after-ablation.json) et la [comparaison structurée courante](artifacts/i7-development-2026-12-06/comparison-after-ablation.json) contiennent toutes les questions, sources, annotations et observations. La [matrice du premier gel](artifacts/i7-development-2026-12-06/condition-matrix-candidate.json) et sa [comparaison](artifacts/i7-development-2026-12-06/comparison.json) restent disponibles. Les chemins absolus d’environnement ont été remplacés par des étiquettes ; les cas et leurs résultats sont conservés. Dans les journaux publics, les espaces de fin de ligne du rendu pytest ont été retirés ; le contenu des assertions et les verdicts restent inchangés. Les journaux de travail sont conservés séparément.

| Catégorie | Positifs / limites | Référence conforme | Candidat conforme |
|---|---:|---:|---:|
| Noms nominaux connus | 3 / 2 | 2/5 | 5/5 |
| Noms littéraux opaques | 6 / 6 | 5/12 | 12/12 |
| Virgule et nom long | 2 / 1 | 2/3 | 3/3 |
| Rôle de la condition | 1 / 0 | 0/1 | 1/1 |
| Exceptions et disjonction | 2 / 3 | 2/5 | 5/5 |
| **Total** | **14 / 12** | **11/26** | **26/26** |

`covered` est attendu pour un positif ; `partial` pour les limites de cette matrice.

| Cas DEV | Attendu | Référence | Candidat |
|---|---|---|---|
| known_input_exact | positif | covered | covered |
| known_output_exact | positif | partial | covered |
| known_input_vs_output | limite | covered | partial |
| known_output_vs_input | limite | partial | partial |
| literal_peak_input_exact | positif | covered | covered |
| literal_peak_output_exact | positif | partial | covered |
| literal_peak_symbol_exact | positif | covered | covered |
| literal_under_load_exact | positif | partial | covered |
| literal_peak_vs_average_input | limite | covered | partial |
| literal_peak_vs_average_output | limite | partial | partial |
| literal_positive_vs_negative_input | limite | covered | partial |
| literal_source_modifier_only | limite | covered | partial |
| literal_source_suffix_only | limite | partial | partial |
| literal_oversized_exact | positif | covered | covered |
| known_leading_exact | positif | partial | covered |
| literal_leading_exact | positif | covered | covered |
| literal_leading_mismatch | limite | covered | partial |
| bound_condition_maximum_exact | positif | partial | covered |
| literal_bare_exact | positif | covered | covered |
| literal_bare_mismatch | limite | covered | partial |
| literal_french_exact | positif | partial | covered |
| exception_other_variable_equal | limite | covered | partial |
| exception_other_variable_different | limite | covered | partial |
| exception_same_variable_equal | limite | covered | partial |
| exception_same_variable_different | positif | covered | covered |
| exception_other_variable_disjoint_established | positif | covered | covered |

Une version intermédiaire a refusé deux positifs auparavant admis : un nom après virgule et un nom de dix mots. Ces faux rejets ont été **mesurés et conservés**, sans être comptés comme améliorations. L’[ancienne matrice candidate](artifacts/i7-development-2026-12-06/intermediate-condition-matrix-candidate.json) conserve son résultat de 23/26. Le candidat ci-dessus les admet, et corrige également le faux rejet préexistant relatif à `maximum current`.

## Deux attentes historiques corrigées

Deux attentes de développement I5 affirmaient une couverture que leur source ne prouvait pas. Leur correction a été expressément autorisée avant l’édition des tests ; aucune annotation du jeu réservé n’a été consultée ou modifiée.

- `TA = 25 °C`, sauf `TJ = 25 °C` : TA et TJ peuvent simultanément valoir 25 °C. L’attente devient une limite sans relation admise. Le contrôle `TA = 25 °C`, sauf `TA = 85 °C`, reste positif.
- `TA = 25 °C`, sauf `VDD = 0 V` : TA n’établit pas que VDD diffère de zéro. L’attente devient une limite. Un nouveau contrôle positif demande et établit aussi `VDD = 3.3 V`, ce qui prouve la disjonction avec `VDD = 0 V`.

Dans le premier test, le plan de références du rendu est maintenant explicitement `R001` afin de vérifier la conservation de la citation sur la route partielle. Cela ne revendique pas une sélection native automatique de cette référence. Les anciennes attentes et leurs échecs figurent dans `literal-name-candidate.txt` ; l’échec intermédiaire lié au plan vide figure dans `literal-name-candidate3.txt`.

## Reproduction

Depuis la racine du dépôt, avec l’environnement de qualification provisionné :

```bash
.venv/bin/python -m pytest tests/unit/test_i7_property_relations.py tests/unit/test_enhanced_answers.py tests/unit/test_i5_pj_numeric_semantics.py tests/unit/test_i5_obligation_publication.py tests/unit/test_i5_repeated_subject_limits.py tests/unit/test_i6_relations_scope.py tests/unit/test_i6_recovered_boundaries.py tests/unit/test_i6_local_qualifiers.py tests/unit/test_i6_subject_comparisons.py tests/unit/test_i6_development_scope.py tests/unit/test_i6_diagnostic_scope.py tests/unit/test_i6_diagnostic_rendering.py tests/unit/test_i6_partial_route.py tests/unit/test_support_benchmark.py::test_exception_ablation_really_restores_the_excluded_point_acceptance -q
.venv/bin/python -m ruff check services/api/answer_contract.py services/api/point_conditions.py tests/unit/test_i7_property_relations.py tests/unit/test_i5_pj_numeric_semantics.py
.venv/bin/python -m mypy --follow-imports=skip services/api/answer_contract.py services/api/point_conditions.py
git diff --check
```

Résultats après reprise : **592 passed in 10.15s**, Ruff conforme, Mypy conforme sur les deux modules, absence d’erreur d’espacement. La première exécution ciblée passait **585 tests en 10,31 s**. Ces durées sont des observations locales, pas une qualification de performance. Python 3.12.16, pytest 9.1.1, Ruff 0.16.9 et Mypy 2.3.1 ont été utilisés.

Pour rejouer la matrice, passer au script le chemin d’un checkout propre à la révision de référence, puis celui du candidat. Le même interpréteur et le même script sont utilisés ; le script insère explicitement le checkout demandé dans le chemin d’import :

```bash
.venv/bin/python RAG_Local_Agents/reports/artifacts/i7-development-2026-12-06/condition-matrix.py ../agentPDFDoc-baseline > /tmp/i7-development-reference.json
.venv/bin/python RAG_Local_Agents/reports/artifacts/i7-development-2026-12-06/condition-matrix.py . > /tmp/i7-development-candidate.json
```

Les journaux originaux de développement et de reprise sont joints dans le [répertoire d’artefacts](artifacts/i7-development-2026-12-06/). Ils conservent notamment les 28 échecs initiaux sur 34 cas, les 22 échecs sur 72 cas après ajout des identités de condition, les reprises de la grammaire, les 585 tests du premier gel et les 592 tests de la reprise. Un résultat ultérieur favorable ne remplace aucun échec antérieur. Le manifeste [SHA256SUMS](artifacts/i7-development-2026-12-06/SHA256SUMS) couvre les artefacts publics.

## Reprise après le gate portable global

Le gate global initial a conservé **5624 PASS / 1 FAIL / 25 skipped / 48 deselected**, en **316,69 s**. Son seul échec concernait `test_exception_ablation_really_restores_the_excluded_point_acceptance`. Le [journal global initial](artifacts/i7-development-2026-12-06/portable-gate-before-ablation.log) et la [reproduction ciblée en échec](artifacts/i7-development-2026-12-06/ablation-integration-baseline.txt) restent joints ; ce résultat n’est pas reclassé en réussite.

La cause était un second chemin de classification : le booléen `named_exclusion`, renvoyé lors de la délimitation du nom, court-circuitait `point_is_excluded`. Désactiver volontairement ce prédicat pour une ablation ne désactivait donc plus la garde effective. Le nom complet et son début exact étant désormais disponibles, ce second booléen était redondant.

La reprise supprime ce booléen et utilise **`point_is_excluded(text, start)` comme unique décision d’exclusion directe**. La propagation d’une exclusion à des points explicitement coordonnés est conservée. Les six nouveaux cas DEV contrôlent trois introducteurs, un nom nominal et un nom opaque, en vérifiant que l’ablation change seulement la classification et conserve identité, valeur et offsets. En fonctionnement normal, l’exclusion reste bloquante ; sous ablation seulement, le contre-exemple historique redevient volontairement accepté.

Ni `tools/qualification/support_benchmark.py` ni `tests/unit/test_support_benchmark.py` n’ont été modifiés : leur identité à la référence `9930d5b` a été vérifiée par `git diff --quiet`. Aucun oracle ni critère d’évaluation n’a été ajusté. La reprise ciblée passe **314 tests**, puis la suite étendue **592 tests**. La revue indépendante passe **15 sondes** et **45 tests sélectionnés**, avec contrôle des empreintes. Un nouveau résultat du gate portable global reste à établir séparément par l’intégration.

```bash
git diff --quiet 9930d5b434ad23c9f6b2b3e16ce36fda7f0c417c -- tools/qualification/support_benchmark.py tests/unit/test_support_benchmark.py
.venv/bin/python -m pytest tests/unit/test_support_benchmark.py::test_exception_ablation_really_restores_the_excluded_point_acceptance tests/unit/test_i7_property_relations.py tests/unit/test_i5_pj_numeric_semantics.py tests/unit/test_i6_relations_scope.py tests/unit/test_i6_recovered_boundaries.py tests/unit/test_i6_local_qualifiers.py -q
```

## Empreintes du candidat testé

| Fichier | SHA-256 |
|---|---|
| `services/api/answer_contract.py` | `f3965a1456706a2a8d42b184d5cf28908462d1cc7feb305dcdf84ffba5a0fd93` |
| `services/api/point_conditions.py` | `789549178d03e1032ecc8e85ae8a92880d6bc71a32fd12669556ecc02bac9443` |
| `tests/unit/test_i7_property_relations.py` | `b75e85cc16668acad3da70efd64fe02a32926318cf8c48dd84fbd83b030ef024` |
| `tests/unit/test_i5_pj_numeric_semantics.py` | `55bf43d99c0656a9436ab227c99e6dd6dac5a5368343995c8bf3a10bf9c875ab` |

## Limites et sources de méthode

Ces cas DEV ont guidé le correctif ; ils ne sont pas une mesure indépendante de généralisation. Les noms opaques n’acquièrent ni synonymie ni interprétation sémantique. La grammaire numérique et ses unités restent bornées ; les formulations non reconnues doivent conserver leur limite. Les protections de ressources, dépendances, modèles, extraction et retrieval n’ont pas été modifiés dans ce lot. `literal_evidence.py` n’a pas été édité : ses décisions utilisent le parseur partagé corrigé et sont vérifiées par les tests et la revue.

Les publications primaires [ConjNLI](https://aclanthology.org/2020.emnlp-main.661/) et [FActScore](https://aclanthology.org/2023.emnlp-main.741/), consultées pour ce travail, motivent la séparation entre portée de la demande et appui des faits. Elles ne prouvent pas la correction de cette implémentation. Le protocole [I7](trust-i7-property-protocol-2026-11-10.md) et ses critères restent inchangés. La qualification native, le jeu réservé, les gates globaux et la publication doivent encore être constatés séparément ; ce rapport ne clôt pas la mission.
