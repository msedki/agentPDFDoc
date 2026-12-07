# I7 — troisième tentative CI et historique Git incomplet

**Rôle :** conserver le résultat distant et établir la cause du contrôle documentaire en échec · **Propriétaire :** intégration et conservation des preuves ; vérification documentaire distincte · **Statut :** tentative portable en échec, cause d’historique reproduite ; aucune recette native acquise · **Référence :** candidat `b8c3d03ef2e58ea899a01c4bab18dc554e8e263f`, run `47721933829`, tentative GitHub `1` · **Date :** 2026-12-07 (UTC) · **Source de vérité :** archive GitHub exacte, JUnit, journaux, reçu et reproduction Git liés ci-dessous

## Résultat de la troisième tentative

Le gate portable se termine avec **5 663 tests réussis, un échec, 24 ignorés et
48 désélectionnés**, en **335,44 secondes** selon le résumé pytest. Ruff réussit ;
Mypy ne relève aucune erreur dans ses 157 fichiers source. Le bootstrap verrouillé
installe CPython 3.12.14 et termine avant les contrôles. Ces observations sont
conservées dans le [journal du job](artifacts/i7-ci-attempt3-2026-12-07/github-job.log),
le [journal pytest](artifacts/i7-ci-attempt3-2026-12-07/portable-pytest.log) et le
[reçu portable](artifacts/i7-ci-attempt3-2026-12-07/portable-gates.json).

L’unique échec est
`tests/unit/test_docs_linux_kit.py::test_no_document_denies_the_linux_kit`.
Il concerne la comparaison entre la date documentaire et la date de dernière
modification des sources obtenue depuis le checkout Git de CI. Le verdict
global du gate reste **FAIL** ; aucune réussite globale n’est reconstruite
en retirant ce test du dénominateur.

Le provisionnement des dépendances natives et les deux bras sont arrêtés par
ce prérequis en échec. **Zéro position native est exécutée sur les huit prévues.**
Le collecteur conserve le roster avec `ERROR_OR_NOT_RUN` ; ces entrées ne sont
pas huit réponses documentaires erronées mesurées. Les vérifications d’identité
du modèle et d’arrêt des services natifs ne sont pas acquises. Le
[gabarit de libération](artifacts/i7-ci-attempt3-2026-12-07/release-template.json)
conserve `independent_evaluator_authorized=false` et `final_evaluation=NOT_RUN`.
Le FINAL demeure fermé.

## Identité et intégrité des preuves

| Élément | Identité vérifiée |
|---|---|
| Run | [47721933829](https://github.com/msedki/agentPDFDoc/actions/runs/47721933829), tentative GitHub 1 |
| Job | [146311329934](https://github.com/msedki/agentPDFDoc/actions/runs/47721933829/job/146311329934) |
| Artefact | [16018133168](https://github.com/msedki/agentPDFDoc/actions/runs/47721933829/artifacts/16018133168) |
| Candidat | `b8c3d03ef2e58ea899a01c4bab18dc554e8e263f` |
| Référence native préparée | `9930d5b434ad23c9f6b2b3e16ce36fda7f0c417c` ; aucun bras exécuté |
| Archive exacte | [github-artifact.zip](artifacts/i7-ci-attempt3-2026-12-07/github-artifact.zip), 234 783 octets |
| SHA-256 du ZIP | `4810d5d4ecffeb386258ce2b9e2a2f4839473eaa03997e13d4b1ec1d23b7f80b` |
| Contrôles | CRC des 13 membres ; taille et SHA-256 des 11 membres du manifeste ; concordance avec la copie privée extraite et lien d’empreinte du gabarit vers `native-proof.json` |

Le SHA du ZIP est également celui annoncé à la fin du téléversement dans le
journal GitHub. Le [reçu de conservation](artifacts/i7-ci-attempt3-2026-12-07/receipt.json)
détaille les originaux, les dérivés et leurs empreintes. Le
[JUnit compressé](artifacts/i7-ci-attempt3-2026-12-07/portable-junit.xml.gz)
redonne exactement les 942 569 octets originaux après décompression. Ses
5 688 cas correspondent à 5 663 réussites, une failure et 24 skips ; les 48
désélections ne sont pas des cas exécutés dans ce JUnit. La durée interne de
335,367 s et le résumé pytest de 335,44 s sont conservés comme deux mesures
distinctes du même passage.

## Cause du contrôle documentaire en échec

Le [test documentaire](../../tests/unit/test_docs_linux_kit.py) compare
`Mis à jour` dans [DEPLOIEMENT.md](../../docs/deploiement/DEPLOIEMENT.md) à la
dernière date de commit trouvée pour quatre sources :

- `tools/dist/linux_kit.py` ;
- `tools/dist/linux_install.py` ;
- `tools/dist/install.sh` ;
- `tools/dist/linux_profiles.py`.

La requête utilisée est `git log -1 --format=%cI --` suivie de ces chemins.
Le journal distant montre que le checkout candidat a été récupéré avec
`fetch-depth: 1`. Dans cet historique limité, la recherche atteint le commit
de frontière `b8c3d03`, daté du 7 décembre, au lieu du dernier changement
visible dans l’historique complet. La comparaison effectuée dans le test est
donc `2026-12-06 >= 2026-12-07` et échoue.

L’intégrateur a reproduit la différence avec Git réel, sans exécuter le produit :

| Lecture | Commit et date renvoyés pour les quatre sources |
|---|---|
| Historique complet | `7cd398399c98701309ace0498be3f149ae4e276d` — `2026-11-09T05:06:26Z` |
| Clone de profondeur un | `b8c3d03ef2e58ea899a01c4bab18dc554e8e263f` — `2026-12-07T00:22:08Z` |
| Date du document | `2026-12-06` |

Le [relevé de reproduction](artifacts/i7-ci-attempt3-2026-12-07/history-reproduction.json)
est conservé à l’identique. La revue documentaire a revérifié séparément la
lecture avec historique complet au commit `b8c3d03`. Le checkout tronqué ne
prouve pas que ces quatre sources ont réellement changé le 7 décembre ; la
date du document n’est pas antérieure à leur dernière modification dans
l’historique complet.

La correction de préparation retenue est de fournir l’historique complet au
checkout **candidat** (`fetch-depth: 0`). La référence peut conserver sa
profondeur un pour les contrôles qui reposent sur ses blobs exacts. Un contrôle
de configuration doit protéger cette exigence du candidat. La date du document
et l’assertion de fraîcheur restent inchangées ; leur modification masquerait
la cause au lieu de rétablir l’entrée attendue par le test. La validation de ce
correctif et une nouvelle tentative possèdent leurs propres preuves ; elles
ne reclassent pas ce troisième run en réussite.

## Régressions précédentes et récolte des processus

Les deux tests qui échouaient lors de la deuxième tentative sont effectivement
présents et réussis dans le JUnit de cette troisième tentative :

| Test | Observation CI3 |
|---|---|
| `test_the_files_verified_before_the_copy_cover_what_the_derivation_loads` | PASS ; 0,475 s dans le JUnit |
| `test_kill_tree_stops_the_whole_tree_without_a_clean_exit_and_spares_other_processes` | PASS ; 0,202 s dans le JUnit |

Ces deux observations appartiennent déjà aux 5 663 réussites. Elles ne sont
pas ajoutées une seconde fois. Les échecs de la
[tentative précédente](artifacts/i7-ci-attempt2-2026-12-07/README.md) et leurs
reproductions restent inchangés.

Pendant l’attente de pytest, le contrôleur récolte **531 enfants adoptés
terminés**, identifiés par 531 PID distincts. Leurs codes enregistrés sont 528
retours à zéro et trois retours `-9`. Les causes individuelles de ces trois
codes ne sont pas déduites de ce seul inventaire. Les trois étapes portables
déclarent `driver_forced_stop=false`, `owned_cleanup_verified=true`, aucun
processus restant et aucun processus ciblé par le nettoyage de secours.
Les temporaires de tests possédés sont retirés.

Il s’agit d’une preuve de récolte et de fermeture du **contrôleur portable**.
Elle ne prouve pas un arrêt de Qdrant/Ollama natifs, qui n’ont pas été
provisionnés ni lancés par cette recette. Elle ne signifie pas non plus
qu’aucun processus créé par les tests n’a été terminé par un signal.

## Conservation, transformations et limites

Le [dossier de preuves](artifacts/i7-ci-attempt3-2026-12-07/README.md) conserve
le ZIP exact et ses onze membres manifestés, y compris les originaux DOCX
synthétiques et leurs annotations natives. Le JUnit est compressé sans perte.
Seuls les deux journaux lisibles GitHub et pytest retirent la décoration ANSI
et les blancs ou retours chariot de fin de ligne ; aucune assertion, ligne ou
trace d’échec n’est retranchée. Le reçu indique les tailles et SHA avant/après.
Les JSON et les journaux Ruff/Mypy sont copiés à l’identique.

Cette conservation documentaire n’a exécuté aucun nouveau test pytest,
aucune génération ni aucun moteur natif. Les 24 skips, les 48 désélections,
l’unique échec et l’avertissement de dépréciation présent dans pytest restent
visibles. Le résultat ne qualifie ni l’installation utilisateur, ni le
modèle, l’OCR, les PDF, l’interface Firefox, une plateforme supplémentaire,
le corpus métier ou la cible physique D07. Les vidéos nominales et le FINAL
I7 gardent leurs protocoles et résultats séparés.
