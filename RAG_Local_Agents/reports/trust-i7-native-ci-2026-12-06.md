# I7 — recette native appariée sur runner GitHub

**Rôle :** protocole d’exécution et suivi de la recette native connue · **Propriétaire :** intégration et qualification · **Statut :** deux essais arrêtés avant le natif ; corrections du contrôleur et de la frontière des imports · **Référence :** `enhanced_version`, baseline `9930d5b434ad23c9f6b2b3e16ce36fda7f0c417c` · **Mis à jour :** 2026-12-07 (UTC) · **Source de vérité :** reçus de chaque exécution ; critères du [protocole I7](trust-i7-property-protocol-2026-11-10.md)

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
de concurrence partagé avec la recette Firefox native, sans annulation
automatique d’un essai précédent. Une seule recette lourde peut s’exécuter.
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

## Deuxième essai distant — deux défauts portables observés

Le [run 47718994573](https://github.com/msedki/agentPDFDoc/actions/runs/47718994573),
sur `e43fd33a1486a1944cab4c3a9c94f883ee17b2e0`, termine le 7 décembre à
00:04 UTC. Le placement privé sous `/tmp` fonctionne et le bootstrap
verrouillé, Ruff et Mypy réussissent. Le bilan pytest est **5 654 PASS,
2 FAIL, 24 SKIP et 48 désélectionnés**, en 485,77 secondes. Le JUnit complet,
les échecs et l’archive d’origine sont [conservés avec leurs empreintes](artifacts/i7-ci-attempt2-2026-12-07/receipt.json).

Le premier défaut concerne le test d’inventaire du code chargé pendant la
dérivation d’un kit : l’interpréteur du bootstrap étant sous le checkout,
sa bibliothèque standard est comptée à tort comme source du nouveau kit.
La frontière doit suivre l’environnement de l’interpréteur, tout en conservant
la détection des imports applicatifs nouveaux. La [revue du contrôle de kit](trust-i7-ci-portable-review-2026-12-07.md)
consigne la correction et ses vérifications séparées.

Le second défaut est dans le contrôleur CI : son rôle de sous-reaper lui
confie des descendants orphelins, mais il attend la fin de pytest pour les
récolter. Un test existant attend précisément la disparition d’un descendant
déjà tué ; cette attente échoue. Le même test, inchangé, reproduit l’échec
localement en 10,62 secondes sous l’ancien contrôleur.

Le contrôleur récolte désormais pendant l’attente les seuls enfants adoptés
directs déjà zombies. Il ne récolte jamais le leader `PosixJob`, dont le PID
doit réserver le groupe jusqu’à sa fermeture, et n’envoie aucun signal aux
enfants vivants dans cette boucle. Les enfants morts récoltés sont consignés
séparément ; un descendant vivant nécessitant un arrêt forcé fait toujours
échouer la porte. Le test inchangé passe alors en 0,44 seconde ; **27 tests
ciblés passent en 3,51 secondes**, avec Ruff et Mypy ciblés conformes.

La revue détecte aussi un statut erroné si seul le second bras nécessite un
arrêt forcé : le collecteur refusait déjà la qualification, mais `run()` pouvait
retourner zéro. Le prédicat final exige désormais l’absence d’arrêt forcé
pour chaque bras. Les deux cas forcés et le cas normal sont vérifiés ; la suite
ciblée finale atteint **30 PASS en 3,76 secondes**. Ces contrôles se recouvrent
avec les 27 précédents ; ils ne s’additionnent pas.

Ce comportement suit le contrat Linux du
[sous-reaper](https://man7.org/linux/man-pages/man2/PR_SET_CHILD_SUBREAPER.2const.html)
et la récolte ciblée par
[`waitpid`](https://docs.python.org/3.12/library/os.html#os.waitpid), consultés
le 7 décembre. La [revue indépendante](trust-i7-native-ci-review-2026-12-06.md)
reste distincte de ces essais de développement.

Après intégration des deux corrections : **42 tests ciblés PASS, 293
désélectionnés, 6,62 secondes** ; Ruff, Mypy ciblé, synchronisation du brief
et onze contrôles du pack conformes. Cette sélection inclut les contrôles
adjacents du kit et recouvre les suites précédentes. Elle ne remplace pas
le passage portable complet sur le bootstrap exact du runner.

Aucun modèle n’a été provisionné et aucune des huit positions natives n’a
été exécutée dans ce deuxième run. La nouvelle CI devra reprendre toute la
suite portable sur son commit exact avant le natif. FINAL demeure `NOT_RUN`.

## Troisième essai distant — historique documentaire

Le [run 47721933829](https://github.com/msedki/agentPDFDoc/actions/runs/47721933829)
confirme les deux corrections précédentes, avec **5 663 PASS, 1 FAIL,
24 SKIP et 48 désélections** en 335,44 s. Le contrôleur récolte 531 enfants
adoptés terminés, sans arrêt forcé ni processus restant. L’échec unique
est la fraîcheur documentaire : le checkout de profondeur un attribue
aux sources la date du commit de frontière du 7 décembre. L’historique
complet retrouve leur dernier changement réel du 9 novembre.

Les [preuves exactes et la reproduction](trust-i7-ci-history-2026-12-07.md)
restent conservées. Le candidat utilise désormais `fetch-depth: 0` ;
la référence reste figée avec profondeur un. Date documentaire et assertion
sont inchangées. La [revue indépendante](trust-i7-ci-history-review-2026-12-07.md)
est favorable ; le test documentaire et le contrat workflow donnent
2 PASS en 1,17 s à l’intégration, puis 2 PASS en 0,61 s en revue. Ces
contrôles recouvrants ne sont pas additionnés. Aucune position native
n’a été exécutée dans cette troisième tentative ; FINAL reste fermé.
