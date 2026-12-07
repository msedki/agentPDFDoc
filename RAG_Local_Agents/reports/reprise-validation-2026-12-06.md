# Reprise du 6 décembre 2026 — validation et limites

**Rôle :** bilan d’intégration et de validation de la reprise · **Propriétaire :** intégration et qualification · **Statut :** intégration en cours, qualification globale non acquise · **Référence :** `enhanced_version`, base `9930d5b434ad23c9f6b2b3e16ce36fda7f0c417c` · **Mis à jour :** 2026-12-06 (UTC) · **Source de vérité :** exécutions et preuves liées ; actions dans [PLAN.md](../PLAN.md)

## Résultats et portée

La reprise poursuit I7 sur la branche qui contient le dernier plan publié.
Elle conserve le générateur Qwen3-4B Q4_K_M, les verrous, les budgets et les
résultats I6. Le README devient un point d’entrée pérenne ; les procédures,
références et historiques sont séparés sans suppression des observations
antérieures. Des démonstrations réelles documentent l’import et la lecture
des originaux ainsi que les refus d’une instance dont le moteur est absent.

Le correctif contractuel I7 applique la propriété demandée à sa grandeur et
conserve le nom entier des conditions numériques. Une autre variable ne prouve
plus qu’une exception est inapplicable. Les extraits cités restent intégraux.
La [preuve DEV](trust-i7-development-2026-12-06.md) et la
[revue indépendante](trust-i7-independent-review-2026-12-06.md) exposent les
contre-exemples et reprises ; elles ne constituent pas un score FINAL.

| Contrôle | Résultat observé | Limite |
|---|---|---|
| Développement I7 et régressions ciblées | 592 tests réussis après la reprise d’ablation | Ensemble contractuel ; comprend des doubles explicitement déclarés |
| Matrice DEV appariée | 11/26 → 26/26 ; positifs 8/14 → 14/14, limites 3/12 → 12/12 | Cas connus ayant guidé les corrections |
| Revue indépendante | Première revue : 30 sondes et 256 tests ; reprise : 15 sondes et 45 tests réussis | Ensembles recouvrants, non additionnés ; aucun FINAL consulté |
| Suite portable de reprise | 5 653 réussis, aucun échec, 25 sautés, 48 désélectionnés ; 319,65 s | 20 tests CI collectés avant son dernier ajustement ; reprise ciblée ci-dessous |
| Reprise du contrôleur et du comparateur | 41 réussis ; 3,14 s | 21 tests CI et 20 du comparateur ; recouvrement avec la suite globale |
| Contrôles statiques | Ruff conforme ; Mypy conforme sur 157 fichiers | Quatre racines de code actif ; pas de lint des scripts de capture archivés |
| Frontend | 487 tests réussis, TypeScript et ESLint conformes ; build statique réussi | Environnement de développement décrit ci-dessous |
| Firefox enregistré | 2 vidéos, 14 contrôles dans leur portée | Moteur absent ; aucune génération/citation qualifiée |
| Firefox après correction CSS | Message entier à cinq largeurs, zoom/rotation réellement assertés | 320 à 1 920 pixels ; pas une qualification complète d’accessibilité |
| Recette native I7 locale | Non exécutée | Prérequis matériels et moteurs non réunis |
| FINAL I7 | Non ouvert | La barrière native du protocole reste applicable |

Les jeux de tests se recouvrent ; les nombres de cette table ne sont pas
additionnés. Les assertions sur le contrat ne qualifient pas l’extraction,
le retrieval ou le modèle. La suite portable et sa reprise ciblée sont terminées. La recette distante
reste distincte et ses résultats ne seront consignés qu’après examen des reçus.

## Environnement et incidents conservés

Le poste d’essai est Linux x86-64, avec environ 9 967 Mio de RAM totale et
sans swap. Python 3.12.16 est utilisé dans un environnement de développement
avec accès aux bibliothèques du runtime. Les dépendances directes du projet
ont été installées aux versions déclarées, dont Docling 2.131.0 et PyTorch
2.14.0+cpu ; il ne s’agit pas d’une installation neuve par `uv sync --locked`.
Le premier essai d’installation Docling a été interrompu (137), puis repris
séquentiellement sans cache. La version pypdfium2 tirée par la dépendance a
été réalignée sur le verrou 5.13.0.

Le frontend utilise Node 24.22.3 et pnpm 11.25.0, alors que le dépôt déclare
pnpm 10.34.1. L’installation conserve le fichier de verrouillage. Deux builds
ont été interrompus faute de mémoire avant la réussite avec
`NODE_OPTIONS=--max-old-space-size=384 MALLOC_ARENA_MAX=2`. Cette option concerne
le processus de compilation ; les budgets de l’application sont inchangés.
Les 242 fichiers de l’export sont contrôlés pour les chemins absolus, avec
les trois constantes amont PDF.js déjà admises par le contrôleur du dépôt.
Le fichier `build-provenance.json` est écrit ensuite : les manifestes relevés
après le build inventorient donc 243 fichiers.

La première suite globale révèle qu’une seconde décision d’exclusion dans le
nouveau parseur court-circuite le point d’ablation historique. La correction
garde `point_is_excluded` comme autorité directe unique. Le test historique et
l’oracle `support_benchmark.py` sont inchangés ; les états et citations des
26 cas DEV restent identiques. L’échec initial n’est ni retiré du journal ni
remplacé par le résultat ultérieur.

La seconde suite globale donne 5 623 réussites et huit échecs dus à la réserve
disque des fixtures de kit/sauvegarde : 1,2 Gio de fichiers temporaires du
premier passage étaient encore présents. Les journaux/JUnit sont conservés,
puis seuls ces répertoires de tests terminés sont supprimés. Les seuils ne
changent pas. Le troisième passage répare ces huit contrôles et donne
5 628 réussites avec trois échecs de télémétrie mémoire dans une fixture à
moteurs et vecteurs doubles.

Cette fixture contrôle désormais explicitement la disponibilité mémoire du
seul module testé. Le vrai `ResourceSamples`, ses assertions et ses seuils
restent actifs ; deux cas nouveaux imposent une baisse de réserve avant et
pendant la recherche et vérifient le refus ainsi que la fermeture du store.
Les 20 tests du module passent, avec revue indépendante. Le quatrième passage
global termine avec 5 653 réussites et aucun échec ; les 41 contrôles ciblés
suivants couvrent la dernière version du nouveau contrôleur CI et le comparateur.
Ruff et Mypy (157 fichiers) sont conformes. Les
[preuves du dernier gate](artifacts/i7-ci-local-gates-2026-12-06/gate-receipt.json)
identifient séparément ces états et leurs empreintes. Aucun code produit
ni aucune mesure native n’est remplacé par ce double. Les trois passages antérieurs
et leurs dénominateurs restent conservés dans les
[preuves portables](artifacts/reprise-2026-12-06/).

Les premiers essais Firefox ont aussi rencontré une configuration de module
incorrecte et une séparation des espaces réseau entre cellules de commande.
Le navigateur a ensuite été exécuté comme enfant du même lanceur que l’API.
Ces incidents de préparation ne sont pas comptés comme des résultats du
produit. Les journaux privés contenant une session ne sont pas diffusés.

## Firefox et démonstrations

La [page des démonstrations](../../docs/demonstrations/README.md) publie deux
MP4 sous-titrés en français (35,92 s et 41,88 s), les SRT, les captures et les
deux originaux W3C avec leurs licences, URLs et SHA-256. Les images viennent
du navigateur réel, sans injection de DOM ni interception de réponses.

La séance de 22:48 vérifie l’import de PDF/DOCX, l’affichage du PDF contenant
un tableau, le périmètre explicite, l’aide clavier et quatre refus HTTP 409
sur des documents non indexés. La simple visibilité du tableau ne prouve pas
son extraction. Ces refus ne sont pas des abstentions documentaires et ne
prouvent pas l’absence de l’information dans la source.

La revue visuelle constate un avertissement tronqué à 390 pixels. Le CSS
supprime ensuite la hauteur maximale des consignes d’état. À 23:07, une
seconde instance réelle vérifie que le texte tient entièrement à 320, 390,
940, 1 366 et 1 920 pixels. Elle ajoute des assertions sur le zoom affiché,
les dimensions du canvas, la rotation et le retour à l’état initial. Les
anciennes images restent conservées et identifiées comme antérieures.

Les [preuves de capture](artifacts/firefox-reprise-2026-12-06/README.md)
identifient séparément les deux états de sources et les exports. Les deux
services sortent avec code 0 après chaque séance, sans arrêt forcé ; leurs
ports sont ensuite fermés. Les vidéos ne prétendent pas montrer une ingestion
réussie, de l’OCR, une analyse de figures, une réponse sourcée ni une reprise
d’indexation aboutie.

## Ressources et barrière native

Le [précontrôle local](artifacts/reprise-2026-12-06/native-preflight.json)
observe 2 593,76 Mio disponibles et 660,50 Mio de disque libre, pendant la
suite portable. Le chargement à froid exige 5 888 Mio disponibles, dont
1 536 Mio de réserve. Le GGUF verrouillé absent mesure 2 497 280 256 octets ;
le téléchargement réclame au minimum 4 644 763 904 octets en comptant la
réserve disque, avant les autres actifs et l’import. Le répertoire de runtime
sur tmpfs consomme de la mémoire : il ne constitue pas un second disque.

Les actifs E5 INT8, son tokenizer, le tokenizer Qwen3-4B et Qdrant sont vérifiés
par empreinte. Le moteur Ollama et le manifeste du modèle Qwen importé sont
absents. Aucun poids substitutif, fournisseur distant ni réduction de budget
n’a été utilisé pour transformer ce blocage en réussite.

Le [contrôleur CI apparié](trust-i7-native-ci-2026-12-06.md), sa revue et les
gates locaux sont publiés à `efdfea2903587011672513f3e553e45d77768bc5`.
Le workflow a été accepté et le [run 47718013328](https://github.com/msedki/agentPDFDoc/actions/runs/47718013328)
a démarré. Le bootstrap verrouillé, Ruff et Mypy ont réussi. La suite portable est
ensuite arrêtée par la garde du compte réel : le chemin temporaire du runner
est sous `/home/runner`. Les preuves sont conservées et le placement est
corrigé vers un répertoire privé de `/tmp`, sans changer la garde. Les huit
positions natives restent non exécutées dans cette première tentative.
La correction publiée `e43fd33` déclenche ensuite le run 47718994573 :
5 654 PASS, 2 FAIL, 24 SKIP et 48 désélections. Les échecs concernent le
contrôle des imports du kit et la récolte des enfants zombies par le contrôleur ;
ils sont reproduits et corrigés avant reprise, avec leurs
[preuves conservées](artifacts/i7-ci-attempt2-2026-12-07/receipt.json).
Aucune position native n’a été exécutée dans ce deuxième essai. La troisième
tentative confirme ces deux corrections avec 5 663 PASS et un échec
documentaire dû au checkout Git de profondeur un. La [cause reproduite](trust-i7-ci-history-2026-12-07.md)
et la [correction revue](trust-i7-ci-history-review-2026-12-07.md) rétablissent
l’historique complet, sans modifier la date du document ni son assertion.
Les huit positions natives restent non exécutées à ce stade. Le FINAL16,
préparé et gelé par un évaluateur distinct, reste
fermé tant que ses préconditions ne sont pas satisfaites. Son
[paquet scellé](artifacts/i7-evaluation-2026-12-06/README.md) est conservé.

## Qualification restant à établir

La recette native appariée, le FINAL I7, le corpus métier, l’OCR et la fidélité
structurelle, les plateformes Windows/aarch64, l’installation neuve hors ligne,
les kits/migrations et les performances sur poste physique de 16 Go conservent
leurs portes propres. Les historiques I6 ne sont pas réattribués au candidat
I7. L’ancien FINAL48 manquant reste manquant ; le nouveau final I6 à 47/48 est
un autre résultat, conservé avec son identité.

Le [plan unique](../PLAN.md), la [DoD](../DEFINITION_OF_DONE.md) et le
[journal](../journal/2026-12-06.md) distinguent les travaux implémentés, les
validations observées, les publications et les critères encore ouverts.
