# I7 — recette native appariée sur runner GitHub

**Rôle :** protocole d’exécution et suivi de la recette native connue · **Propriétaire :** intégration et qualification · **Statut :** premier essai arrêté au gate portable ; emplacement corrigé avant reprise · **Référence :** `enhanced_version`, baseline `9930d5b434ad23c9f6b2b3e16ce36fda7f0c417c` · **Mis à jour :** 2026-12-06 (UTC) · **Source de vérité :** reçus de chaque exécution ; critères du [protocole I7](trust-i7-property-protocol-2026-11-10.md)

## Objet et limites

Le poste local ne dispose pas des ressources et moteurs permettant la recette
appariée. Le [workflow](../../.github/workflows/i7-native.yml) prépare cette
exécution sur un runner Linux hébergé standard du dépôt public. Il conserve
Qwen3-4B Q4_K_M, E5 INT8, Qdrant et les verrous existants. Aucun document
interne n’est transféré : seules les quatre questions connues et leurs trois
DOCX synthétiques sont utilisés. Le jeu FINAL reste fermé.

Une exécution sur machine virtuelle hébergée peut établir les comportements
effectivement observés dans cet environnement. Elle ne qualifie ni le poste
physique de 16 Go, ni D07, Windows, aarch64, l’OCR, les figures, un corpus métier
ou les parcours graphiques. Le contrat et la chaîne native conservent leurs
résultats distincts.

## Exécution contrôlée

Le job est déclenché par un changement de son propre fichier sur
`enhanced_version`. Le commit exact de l’événement est le candidat ; la
référence est un checkout séparé de `9930d5b`. Le job possède seulement la
permission `contents: read`, une durée maximale de 210 minutes et un groupe
de concurrence dédié, sans annulation automatique d’un essai précédent.
Les deux actions officielles sont épinglées par SHA complet.

L’[orchestrateur](../../tools/qualification/i7_native_ci.py) procède dans cet ordre :

1. Vérifier les sources contre les blobs Git, les profils et les verrous
   communs, puis extraire uniquement les quatre membres natifs autorisés de
   l’archive. Aucun membre réservé ni générateur de FINAL n’est ouvert.
2. Exécuter le bootstrap verrouillé, puis Ruff sur les quatre racines de
   code actif, Mypy et la suite portable applicable avec JUnit. Un échec,
   timeout, interruption ou exception interdit le provisionnement.
3. Provisionner uniquement E5, le tokenizer Qwen, le GGUF, Qdrant et Ollama
   aux empreintes existantes. Réutiliser le blob GGUF par lien ; conserver
   la réserve disque de 2 Gio et l’admission mémoire à 5 888 Mio au minimum.
4. Exécuter successivement les quatre positions de chaque bras par le pilote
   natif existant, avec bases, ports et sorties séparés. Les budgets de
   mesure et les paramètres du modèle restent identiques.
5. Confronter les résultats, extractions, UUID, scopes, profils, traces,
   registres et citations ; vérifier les processus, les sources et les arrêts.

La possession POSIX et l’adoption limitée des descendants orphelins couvrent
les interruptions du contrôleur. Aucun processus étranger n’est arrêté.
La destruction de la VM ou un `SIGKILL` empêchant un reçu reste une preuve
incomplète. Un code de retour nul accompagné d’une exception n’est jamais
accepté comme une réussite.

## Preuves et publication

Le collecteur utilise une liste explicite, limitée à 8 Mio par fichier et
96 Mio au total. Il recherche les secrets Qdrant de l’instance dans les
octets avant copie. Les bases, configurations privées, poids, caches et
données FINAL sont exclus. L’artefact Actions a une rétention d’un jour ;
les résultats utiles devront être récupérés et conservés après examen.

Le statut `READY_FOR_INTEGRATOR_REVIEW` exige notamment les huit positions
complètes, les identités et profils conformes, les arrêts et les quatre
verdicts documentaires du candidat. Le modèle de reçu conserve néanmoins
`independent_evaluator_authorized: false`,
`development_gates_completed: false` et FINAL `NOT_RUN`. L’intégrateur doit
examiner les preuves avant toute décision d’ouverture.

Le [diagnostic préparatoire N04](trust-i7-n04-unit-diagnostic-2026-12-06.md)
reste un résultat avec doubles. Il observe une conservation incomplète du
littéral dans les deux bras et une relation non demandée corrigée côté
candidat. L’annotation et le verdict strict sont conservés ; ce diagnostic
ne prédit pas une réussite native et ne justifie aucune modification de l’oracle.

## Validation locale avant publication

La [revue indépendante](trust-i7-native-ci-review-2026-12-06.md) a fait
corriger les comparaisons de profils, les preuves de fin et de provenance,
les interruptions et le cas d’une exception avec retour zéro. Son avis est
favorable sur les empreintes finales, sans attestation native.

| Contrôle | Résultat | Portée |
|---|---|---|
| Suite portable complète | 5 653 PASS, 25 SKIP, 48 désélectionnés ; 319,65 s | Inclut 20 tests du contrôleur collectés avant son dernier ajustement |
| Reprise après le dernier ajustement | 41 PASS ; 3,14 s | 21 tests du contrôleur et 20 du comparateur, ensembles déjà partiellement couverts |
| Ruff | PASS | `services tools tests RAG_Local_Agents/tools` ; scripts de capture archivés inchangés |
| Mypy global | PASS, 157 fichiers sources | Contrôle statique ; aucune qualification native |
| Contrôle documentaire | 7 portes PASS, 2 971 liens locaux, 5 SVG | Les URLs externes ne sont pas comptées comme testées par ce contrôle |

Les [journaux, JUnit et empreintes](artifacts/i7-ci-local-gates-2026-12-06/gate-receipt.json)
conservent la portée exacte. Les anciens échecs globaux sont maintenus dans
le [journal de reprise](../journal/2026-12-06.md). Les tests qui se
recouvrent ne sont pas additionnés. Le workflow relancera le gate portable
sur son commit exact, dans l’environnement installé par le bootstrap.

## État au commit de préparation

La capacité à publier ce workflow avec le connecteur, son déclenchement,
l’installation neuve, les téléchargements et les huit positions natives
restent à constater. Aucun résultat Actions ni score natif n’est attribué
à cette préparation. Les exécutions et éventuels blocages seront ajoutés
avec leurs identifiants et preuves, sans remplacer les tentatives initiales.

## Sources primaires

Consultées le 6 décembre 2026 :

- [Ressources des runners hébergés GitHub](https://docs.github.com/en/actions/how-tos/write-workflows/choose-where-workflows-run/choose-the-runner-for-a-job), capacités annoncées à vérifier dans l’exécution.
- [Facturation Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions), distinction entre calcul standard d’un dépôt public et stockage des artefacts.
- [Permissions d’écriture des workflows](https://docs.github.com/en/rest/repos/contents#create-or-update-file-contents), capacité distincte du simple droit d’écriture du code.
- [Annulation des workflows](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-cancellation), signaux et limites de fermeture.

## Premier essai distant — arrêt avant le natif

Le [run 47718013328, tentative 1](https://github.com/msedki/agentPDFDoc/actions/runs/47718013328)
exécute le commit `efdfea2903587011672513f3e553e45d77768bc5`.
La publication du workflow et son déclenchement sont acquis. Les checkouts,
le gel, le bootstrap verrouillé, Ruff et Mypy (157 fichiers) réussissent.

Pytest rencontre ensuite des erreurs d’initialisation, puis ne peut pas écrire
son JUnit. La [garde du compte réel](../../tests/unit/conftest.py) refuse les
chemins sous `/home/runner/work/_temp`, car `RUNNER_TEMP` est sous le compte
réel `/home/runner`. Ses seules zones autorisées sont le checkout et le dossier
temporaire système. Aucun bilan final de pytest ni JUnit n’est donc disponible ;
les marqueurs `E` ne sont pas présentés comme des assertions produit évaluées.

Les [preuves originales de cet essai](artifacts/i7-ci-attempt1-2026-12-06/receipt.json)
incluent l’archive GitHub vérifiée, ses membres publics, les retours des trois
travailleurs et le journal du job. Les processus de contrôle sont fermés et
leurs retours conservés. Aucun téléchargement de moteur, aucune position
native et aucune ouverture FINAL n’ont eu lieu. Les huit positions prévues
restent au dénominateur, toutes non exécutées.

La correction utilise un répertoire privé et exclusif
`/tmp/agentpdfdoc-i7-<run_id>-<run_attempt>` pour les preuves et fixtures.
La préparation refuse désormais, avant gel ou écriture, une sortie résolue
sous le compte réel, y compris par un lien symbolique. La base des comptes
est interrogée directement ; modifier `HOME` ne contourne pas ce contrôle.
La garde de la suite, ses zones autorisées, ses assertions et les tests produit
restent inchangés.

Après correction : **22 tests du contrôleur PASS en 2,74 s**, Ruff et Mypy
ciblés conformes. Ces tests vérifient le refus préalable et le placement du
workflow ; la nouvelle exécution distante doit encore confirmer la reprise
effective de la suite puis des huit positions natives.
