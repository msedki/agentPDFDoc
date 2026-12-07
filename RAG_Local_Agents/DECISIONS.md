# Registre des décisions — V2.1

**Rôle :** registre des décisions acquises et propositions · **Propriétaire :** intégration du chantier · **Statut :** Vivant · **Référence :** base historique `75df760` ; décisions W050–W054 du 9 octobre, W055 Office et W056 références ; source publiée `18dc8f8` et modifications locales R28-RAG-01, historique conservé ; historique des questions C05 sur base `16690eb` et sources locales gelées, API/lecteurs natifs Linux aarch64 et conservation vérifiés le 10 octobre, revue indépendante finale acquise `520fe2a4` · **Mis à jour :** 2026-12-06 (UTC) · **Source de vérité :** ce registre pour les choix ; PLAN pour les actions et rapports pour les exécutions

**Statut :** registre vivant. Le tableau D-01 et suivants reprend les décisions de conception et les règles de qualification du pack V2.1 (29/09/2026), sans mesure ; les décisions W001 et suivantes, datées, ajoutent les choix du chantier et les mesures qui les fondent (par exemple W007, W015, W016). Une mesure citée ici ne coche à elle seule aucun critère de [DEFINITION_OF_DONE.md](DEFINITION_OF_DONE.md).

| ID | Décision | Statut et condition de révision |
|---|---|---|
| D-01 | Local, CPU, hôte 16 Go maximum, mono-utilisateur | Invariant du produit ; ne pas contourner par GPU/cloud/swap soutenu — révisée le 01/10/2026 par W024 et W025 : GPU automatique pour la génération sur les couples qualifiés, CPU socle, référence D07 et repli |
| D-02 | Next.js statique + React/PDF.js, FastAPI, SQLite/FTS5, Qdrant | Socle retenu ; changement uniquement sur défaut démontré |
| D-03 | E5-small ONNX CPU INT8 est la baseline | Qualifier qualité, quantification et coût avant gel |
| D-04 | Un seul candidat comparatif : Granite 97M Multilingual R2 issu de l'audit | Essai conditionné à source/artefact officiel vérifiable ; sa non-vérification ne bloque pas E5 |
| D-05 | Docling routé natif / structuré / OCR régional | Couverture régionale, structure et provenance contrôlées ; pas de parsing lourd systématique |
| D-06 | Qwen3.5 4B Q4_K_M Ollama non-thinking | Candidat nominal ; CPU, template, mémoire et qualité à qualifier |
| D-07 | RRF + sélection finale sous contraintes | Invariant : identifiants explicitement visés et scope contrôlés après toutes les coupes |
| D-08 | Budgets de preuves 1 536 / 2 560 / 5 120 selon mode | Paramètres initiaux ; couverture nécessaire et plafond global respectés |
| D-09 | Pause coopérative ; reprise manuelle initiale | Aucun kill nominal de cinq secondes ; auto-reprise uniquement après qualification anti-ping-pong |
| D-10 | Vecteurs mappés, graphe Qdrant RAM/cache au départ | Placement à mesurer ; API et options relues dans le runtime verrouillé |
| D-11 | Texte source immuable, offsets Unicode et révision d'extraction | Invariant de sélection/citation ; fallback de granularité visible |
| D-12 | 200 questions annotées, 100 tenues à l'écart | Périmètre de qualification V2.1 ; dénominateurs/incertitude publiés |
| D-13 | Documents séparés canoniques, brief généré | Aucune édition manuelle divergente de la copie consolidée |

## Décisions de méthode ajoutées en V2.1

| ID | Décision | Statut et vérification |
|---|---|---|
| D-14 | Sources officielles obligatoires avant étude, décision significative, contrat nouveau ou mise à jour | Règle utilisateur ; réutilisation des preuves versionnées valides, revalidation des informations actuelles et des dérives |
| D-15 | Sélection des skills selon tâche, lecture préalable du vrai `SKILL.md`, provenance et permissions contrôlées | Cinq skills du pack et sept skills projet (`.agents/skills/`), recensés avec leur empreinte dans SKILLS.md ; comportement non testé (`NOT_RUN`) ; installation native et comportement client non déclarés validés |
| D-16 | Étude SOTA limitée à un enjeu et à un test discriminant | Pas de benchmark brute-force ; pas de remplacement de stack motivé seulement par la nouveauté |

## Arbitrage d'une modification

Identifier le défaut et sa preuve ; définir une hypothèse ; tester un seul changement ciblé ; comparer avant/après à corpus, mode et matériel constants ; vérifier les non-régressions ; enregistrer la décision ; mettre à jour les contrats, paramètres, manifests et tests concernés. Une incompatibilité réelle de version est une raison de modifier un mapping, pas de réécrire le système.

La modification d'un choix qualifiable ne permet pas d'affaiblir un invariant ni de modifier discrètement un seuil de recette. Si le matériel ne passe pas un objectif, conserver le résultat et l'écart. Une donnée manquante n'est ni une mesure nulle ni une réussite par défaut.

Les paramètres initiaux ont un statut `BASELINE_TO_QUALIFY`. Le choix final devient `LOCKED_AFTER_EVIDENCE` uniquement avec référence à un rapport réel. Les caractéristiques du candidat non reconfirmées dans les sources restent `NOT_REVERIFIED`, sans déduction sur son existence.


Pour toute nouvelle entrée, ajouter source officielle/section, version documentée/installée, date de consultation, fait/hypothèse, résultat observé et fichiers affectés selon `RECHERCHE_ET_SKILLS.md`. Les décisions de conception préexistantes ne deviennent pas des résultats techniques validés du seul fait de leur présence dans ce registre.


## W001 Plateforme Windows native

**Date :** 30 septembre 2026, UTC. **Statut :** décision acquise de l'utilisateur ; réalisation native livrée par étapes, qualification complète encore ouverte. La description initiale ci-dessous est conservée ; PLAN et journal portent les exécutions ultérieures.

**Contexte :** le brief livré le 29 septembre visait Ubuntu natif ou Windows avec WSL2. L'inspection constate un poste Windows 11 et l'utilisateur impose explicitement une application fonctionnant ici sans WSL ni Docker, avec une mise en route comparable à Docker Compose.

**Choix retenu :** Windows 11 x86-64 natif est la cible de ce chantier. Aucun prérequis WSL, distribution Linux, moteur Docker ou conteneur. Conserver les composants applicatifs du brief et superviser leurs processus Windows depuis une entrée locale unique. Le contrat de cette entrée est décrit dans [EXPLOITATION_WINDOWS.md](EXPLOITATION_WINDOWS.md) ; ce lanceur reste à réaliser.

**Justification :** exigence utilisateur prioritaire. Les sources officielles proposent un CLI autonome Ollama Windows, un artefact Qdrant serveur Windows x86-64 et une installation Docling Windows. Cela établit une voie documentaire native sans remplacer silencieusement Qdrant serveur par son client embarqué ; cela ne prouve pas encore leur fonctionnement ensemble sur ce poste.

**Conséquences :** provisionnement isolé, versions et hashes verrouillés, chemins NTFS explicites, environnements limités aux processus, supervision et arrêt ciblés, readiness réelle et sauvegardes cohérentes. D01/D07/D09 seront exécutés sous Windows natif. L'absence WSL/Docker est une conformité à la cible demandée, pas un prérequis manquant. Les marges de RAM restent applicables à Windows, aux processus natifs et au navigateur.

**Décision remplacée :** référence Ubuntu 24.04 et profil Windows WSL2 de la baseline documentaire v1.0. Les observations et copies canoniques initiales sont conservées comme état historique dans .runtime/reference-baseline-v1 ; les anciennes archives ont disparu lors de changements concurrents observés ; les documents séparés et cette décision portent la cible active. Aucune version exacte de runtime, aucune installation ni aucun résultat de recette n'est acquis par W001.

## W002 Adoption du brief V2.1

Date : 30/09/2026 UTC. Statut : acquise pour le chantier autorisé. L’archive V2.1 apparue dans le dossier remplace la référence v1.0 selon son propre cadrage. Le plan actif et le journal sont conservés. W001 garde priorité pour la plateforme. Aucun critère de recette n’est acquis par la seule synchronisation documentaire.

## W003 Admission mémoire mesurée et cache CPU borné

**Date :** 30 septembre 2026, 02:00 UTC. **Statut :** implémentation fondée sur pilote court, qualification complète pendante.

**Contexte :** l'estimation initiale de chargement Qwen 6144 Mio empêchait toute admission sur le poste occupé ; le pilote froid de 2970 tokens a échoué par latence de préfill, sans série mémoire persistée. Un second pilote contrôlé a réellement exécuté 279 tokens d'entrée et deux sorties de 64 tokens, CPU seul, contexte 8192. [Preuve complète](reports/cpu-pilot-short-4threads.json) : somme RSS des processus du pilote, borne supérieure incluant les pages potentiellement partagées, pic3883,39 Mio ; hôte minimum2325,80 Mio. Ce n'est pas une preuve à3000/400tokens ni de résidence totale de l'application.

**Choix :** estimation froide4352 Mio (pic mesuré + environ469 Mio de marge), réserve hôte1536 Mio inchangée et surveillance active. Admission chaude distincte selon /api/ps, contexte/quantification/CPU vérifiés, estimation additionnelle512 Mio encore provisoire. Le cache de prompts llama-server est borné à256 Mio et deux checkpoints, au lieu du défaut observé8192 Mio/32 checkpoints. Les paramètres sont confirmés dans `--help` du binaire livré et dans le log du pilote réel. Première parité tokenizerHF/Ollama :279/279 ; autres formes de conversations restent à qualifier.

**Conséquences :** aucun changement de modèle, GPU ou seuil de performance. L'E5 résident est conservé tant que l'admission froide le permet ; si la marge manque après construction du contexte, seule sa session ORT peut être libérée, avec mesure du gain et du coût de rechargement. Pas de réextraction ni d'alternance LLM automatique. Toute chute de réserve annule la requête possédée ; aucun processus utilisateur arrêté. Revoir l'estimation selon les essais complets et retenir leur FAIL éventuel.

**Complément ingestion, 02:13 UTC :** première importation native via navigateur suspendue à5630 Mio disponibles contre5632 requis par estimation initiale4096+réserve1536. Nouvelle estimation parser2304 Mio fondée sur le pic réel de la suite mixte/scans1477,55 Mio RSS/1669,73 Mio private, avec environ635 Mio au-dessus du commit privé observé. Cette suite contient deux échecs OCR : la mesure de capacité ne les transforme pas en PASS de qualité. La réserve1536 reste inchangée, le worker atteint un checkpoint si elle est menacée ; borne de rendu raster et essai5pages à compléter. Reprise utilisateur explicite du même job après application du profil.

**Complément mémoire, 03:35 UTC :** la première question navigateur est refusée avant modèle,5095<5888Mio. La session E5 seule libère environ122Mio RSS/99Mio hôte ; résultat insuffisant. Étendre la même éviction conditionnelle aux caches Rust E5 et Qwen, sous leurs verrous, en conservant identités, template, configuration et contexte déjà compté.14 tests PASS ; gains/réinitialisations/parité réels encore à qualifier. Aucun changement de réserve ni arrêt de processus étranger.

## W004 Stockage Qdrant natif et chemins de restauration

**Date :** 30 septembre 2026,03:55 UTC. **Statut :** implémenté, restauration de stockage vérifiée ; parcours applicatif restant.

**Contexte :** snapshot peuplé identique restauré correctement sous racines courtes ASCII/Unicode, mais erreurs500/os3 ou os145 sur racine longue et sur essai de chemins étendus. L'inspection du snapshot trouve des suffixes jusqu'à175 caractères dans les index finaux et202 lors de la récupération temporaire. [Microsoft MAX_PATH](https://learn.microsoft.com/en-us/windows/win32/fileio/maximum-file-path-limitation) explique le mécanisme ; ces observations ne prouvent pas que toute erreur os145 a cette unique cause. Le registre LongPathsEnabled vaut0 ; aucune modification système autorisée ni effectuée.

**Choix retenu :** `qdrant.storage_dir` désigne un stockage serveur court distinct. Une restauration neuve dont la racine dépasse le budget natif du schéma verrouillé alloue `.runtime/q/<identifiant8>`, refuse un emplacement déjà existant et inscrit le chemin absolu dans le profil/rapport. SQLite, originaux et extractions restent dans la destination Unicode longue. Le chemin storage est borné à57 caractères sur ce binaire/schéma ; la collection de diagnostic conserve un nom court. Préserver le défaut et les essais échoués, sans patch de binaire, registre ou migration de stockage actif.

**Justification et conséquences :** configuration officielle Qdrant1.19.1 `storage_path`/`snapshots_path` indépendante de la racine applicative, snapshot restauré dans un serveur neuf. [Essai réel](reports/restore-first-published-long-root-short-store-rerun.json) :21 fichiers source vérifiés,10copies de données hashées avant rebasing, comptes SQL inchangés,11points et arrêt Qdrant exit0. La destination restaurée dépend désormais aussi du stockage court indiqué ; ne la déplacer/copier ni purger seule. Utiliser backup/restore pour relocaliser l'ensemble. Un verrou Windows séparé protège ce stockage même entre profils avec racines/ports différents ;2 tests réels PASS après correction de la fixture trop longue. Les générations/réponses/anciennes citations restaurées restent à vérifier.

## W005 Dépôt Git et publication vers le remote privé

**Date :** 30 septembre 2026, 08:50 UTC. **Statut :** acquise, demande explicite de l'utilisateur.

**Contexte :** aucun dépôt Git n'existait (constat I01) ; les preuves ne pouvaient donc pas être associées à un commit comme l'exige la règle de clôture de DEFINITION_OF_DONE. L'utilisateur demande l'initialisation de Git, des fichiers d'exclusion et un commit/push de chaque travail substantiel vers `https://github.com/msedki/agentPDFDoc.git`. L'API GitHub publique répond 404 pour ce dépôt alors qu'un `git ls-remote` authentifié réussit : dépôt privé et vide au moment de l'initialisation.

**Choix retenu :** dépôt à la racine du projet, branche `main`, remote `origin`. `.gitignore` exclut `.runtime/` (binaires, modèles, données, QA, jetons d'administration), `.venv/`, `node_modules/`, builds, caches, corpus `PDF/`, bases SQLite, snapshots, secrets et sorties brutes Playwright ; les assets PDF.js régénérés au build sont exclus. `.gitattributes` désactive toute conversion de fin de ligne (`* -text`) pour que les manifestes SHA-256 restent vérifiables après clone, `core.autocrlf=true` étant configuré sur ce poste. `.dockerignore` protège un éventuel contexte de build, sans faire de Docker une cible (W001). Règle ajoutée à `CLAUDE.md` et `AGENTS.md` racine.

**Conséquences :** l'identité de révision des preuves ultérieures est le commit Git ; les preuves antérieures restent liées aux manifestes de fichiers observés (`source_identity_kind: working_files_sha256_manifest`). Les rapports versionnés contiennent le nom d'hôte, le nom d'utilisateur Windows et les chemins/hashes des documents du corpus, jamais leur texte ni les originaux. Pas de force-push, de réécriture d'historique ni d'autre remote sans nouvelle demande. **Complément 09:20 UTC :** identité unique `MOHAMED SEDKI <mohamed.sedki@live.fr>` en configuration locale, aucun trailer `Co-Authored-By` ni préfixe ; sur demande explicite, le seul commit publié `d349fa2` a été réécrit (arbre identique) et poussé avec `--force-with-lease` : `2d735f2`.

## W006 Modèle Qwen texte seul dérivé localement (sans encodeur vision)

**Date :** 30 septembre 2026, 09:20 UTC. **Statut :** implémenté et vérifié (dérivation, import, chargement, pilote mémoire) ; qualification applicative en cours.

**Contexte :** deux questions réelles refusées avant modèle par l'admission (5095 puis 5222 Mio disponibles contre 5888 requis). Le journal natif du pilote (reports/cpu-pilot-short-4threads.service.log) montre que llama-server charge le GGUF Qwen3.5 une seconde fois comme projecteur multimodal (`handle_qwen35_like_clip`, « estimated worst-case memory usage of mmproj is 961.74 MiB », tampon CLIP 223,30 Mio). Le code officiel d'Ollama v0.35.0 ([llm/llama_server.go](https://github.com/ollama/ollama/blob/v0.35.0/llm/llama_server.go), NewLlamaServerRunner, l. 867-895, consulté le 30/09/2026) active `--mmproj` dès que le GGUF d'architecture `qwen35` contient des tenseurs `v.*` ; aucune option ne le désactive. Le RAG n'envoie jamais d'image. Le blob verrouillé contient 393 tenseurs `v.*` (667 686 912 octets).

**Choix retenu :** `services/runtime/text_model.py` dérive un GGUF texte seul en retirant uniquement les tenseurs `v.*`/`mm.*` ; métadonnées KV et 441 tenseurs texte (dont la tête MTP, conservée pour garder le décodage spéculatif d'Ollama) sont recopiés octet pour octet et vérifiés tenseur par tenseur (SHA-256) avant publication. L'import passe par la voie officielle `ollama create` avec un Modelfile reprenant `RENDERER`/`PARSER`/`REQUIRES`, paramètres et licence de la source ([parser/parser.go](https://github.com/ollama/ollama/blob/v0.35.0/parser/parser.go)). Profil : `llm.model: qwen3.5:4b-text`, `llm.source_model: qwen3.5:4b`, manifeste d'identité séparé `.runtime/manifests/ollama-model-text.json`. `rag.ps1 pull-model [-Offline]` rejoue source puis dérivation, de façon idempotente.

**Preuves :** dérivation [text-model-derivation-20260930T0906.json](reports/text-model-derivation-20260930T0906.json) et manifeste complet [text-model-manifest-20260930T0906.json](reports/text-model-manifest-20260930T0906.json) : couche modèle `sha256:79b59ad9…` identique sur deux dérivations successives (déterminisme), licence `sha256:7339fa41…` et paramètres identiques à la source, manifeste `de8024db…`. Premier import conservé : licence altérée en CRLF par l'écriture Windows du Modelfile ([rapport](reports/text-model-derivation-first-crlf-license-20260930T0902.json)), corrigé (écriture LF + contrôle des couches licence/params) puis réimporté. Pilote [cpu-pilot-text-900-4threads-20260930T0911.json](reports/cpu-pilot-text-900-4threads-20260930T0911.json) : aucun projecteur chargé, 919 tokens, chute maximale de mémoire disponible 3327 Mio (contre ≈ 3810 avec vision au pilote de 279 tokens), RSS max 3329 Mio, privé max 4196 Mio.

**Conséquences :** même modèle texte (poids identiques), capacité image retirée ; `ollama show` liste encore `vision` car les clés KV sont conservées volontairement (aucune métadonnée modifiée). L'estimation d'admission doit être recalibrée sur ce modèle (décision suivante). Coût disque : +2,72 Go ; la source reste conservée pour la reproductibilité hors ligne.

## W007 Estimations d'admission recalibrées sur le modèle texte

**Date :** 30 septembre 2026, 09:25 UTC. **Statut :** acquise pour le profil `local16` ; réserve et seuils de recette inchangés.

**Contexte :** W003 fixait `initial_llm_load_peak_estimate_mib: 4352` (pic RSS 3883 Mio au pilote de 279 tokens avec projecteur vision + ≈ 469 Mio de marge non mesurée). W006 retire le projecteur. L'admission compare la mémoire disponible de l'hôte à « estimation + réserve 1536 Mio » ; la grandeur à prévoir est donc la baisse de mémoire disponible provoquée par le chargement et la génération.

**Mesures (modèle `qwen3.5:4b-text`, contexte 8192, 4 threads, CPU seul) :** [pilote 900 tokens](reports/cpu-pilot-text-900-4threads-20260930T0911.json) : baisse max 3327 Mio (minimum disponible 1954 Mio ; froid 3155, même préfixe 3193, contenu nouveau 3327) ; [pilote use_mmap](reports/cpu-pilot-text-900-4threads-mmap-20260930T0918.json) : baisse max 3298 Mio (départ 4945 Mio, minimum 1647 Mio). Chargements E5 relevés à l'E2E de 04:40 : tokenizer −266 Mio, session −146 Mio (≈ 412 Mio).

**Choix retenu :** `initial_llm_load_peak_estimate_mib: 3456` (baisse max mesurée 3327 + 129 Mio, ≈ 3,9 %) ; `embedding_load_peak_estimate_mib: 512` (412 mesurés + ≈ 24 %) lu par l'API au lieu du défaut codé 768 ; `warm_llm_additional_peak_estimate_mib` reste 512 (surcoût chaud observé ≈ 150 Mio, marge conservée faute de série). La marge réduite s'appuie sur la surveillance active du gouverneur, qui annule la requête possédée si la réserve est menacée ; la réserve `host_available_min_mib: 1536` n'est pas modifiée.

**Optimisation testée et rejetée :** `use_mmap: true` explicite, respecté par Ollama 0.35.0 ([server/sched.go](https://github.com/ollama/ollama/blob/v0.35.0/server/sched.go), `disableMmapDefaultReason`), est neutralisé pour ce GGUF par le correctif de compatibilité (« compat patch disabled mmap for transformed text tensors » ; tampon modèle `CPU` 812,70 Mio, non `CPU_Mapped`) : aucun gain, profil inchangé.

**Conséquences :** admission froide possible à partir de 4992 Mio disponibles (contre 5888). Sur ce poste partagé, la mémoire disponible observée varie entre ≈ 4,9 et 6,1 Gio selon la charge étrangère : une question peut encore être refusée ou attendre, ce qui est le comportement voulu. Le préfill (≈ 8,6 tokens/s, sans réutilisation de préfixe pour un contenu nouveau) reste la phase dominante des latences D07.

## W008 Attente bornée à l'admission de génération

**Date :** 30 septembre 2026, 14:05 UTC. **Statut :** implémenté, tests unitaires PASS ; effet réel mesuré au prochain essai.

**Contexte :** avec le modèle texte (W007), l'admission froide exige 4992 Mio disponibles. Sur ce poste partagé, la mémoire disponible fluctue entre environ 4,4 et 6,1 Gio selon des processus étrangers (navigateur, antivirus, autres outils) que le projet n'arrête pas. Question du 13:58 UTC sur l'instance restaurée : 5050 Mio avant la question, 4413 après chargement d'E5 pour la recherche, 4722 après libération des caches (+308 Mio), refus immédiat à 4723 < 4992 ([preuve](reports/backend/2026-09-30-restored-question-newcode-20260930T1358.json)). L'interface prévoyait déjà l'état « En attente de mémoire disponible » (`waiting_for_resources`) sans que l'API l'émette.

**Choix retenu :** `resources.generation_admission_wait_seconds: 120`. Le gouverneur remesure toutes les 2 s jusqu'à cette limite ; la première insuffisance émet un événement SSE `waiting_for_resources` (mémoire disponible et requise), puis la question est admise dès que le seuil est atteint ou refusée à l'échéance. La réserve de 1536 Mio, les estimations et la surveillance pendant la génération sont inchangées ; l'annulation reste possible pendant l'attente. 0 rétablit le refus immédiat.

**Conséquences :** une fluctuation de courte durée ne fait plus échouer une question ; une pénurie durable reste refusée avec son motif. Pendant l'attente, le verrou lourd du poste est tenu : aucun import ne démarre.

## W009 Backend PDF nominal pypdfium2 avec repère CropBox corrigé

**Date :** 30 septembre 2026, 16:15 UTC. **Statut :** acquise ; validée sur les fixtures synthétiques, corpus métier non traité.

**Contexte :** avec `docling_parse` (défaut de Docling 2.131), le rendu des pages scannées déclenchait une violation d'accès native intermittente quand Torch est chargé (W-PDF01, `pdf_parsers.cp312-win_amd64.pyd+0x7e4a57`), et le garde-fou mettait l'extraction en quarantaine. Le backend officiel `PyPdfiumDocumentBackend` ne produisait aucune faute mais échouait en fidélité (orientation, unités de tableau) avant les corrections du lot R4 (aspect intrinsèque, recadrage des cellules sur l'encre, seuil de confiance 0,8).

**Mesures :** avec `pypdfium2` et ces options, les quatre essais OCR réels passent (scan 90°, scan 0°, page mixte, cinq pages en fenêtres 4+1 ; tableau 4×3 et unités V/°C/A exacts, géométrie des cellules à 3 pt) : [essais E2](reports/ingestion/e2-pdfium-20260930/), journaux de faute vides. La voie native sous `pypdfium2` a révélé un défaut de repère : Docling 2.131 (et sa branche principale à la date de consultation) tourne les rectangles de texte PDFium dans l'espace utilisateur sans retirer l'origine de la CropBox, alors que le rendu, le layout et l'OCR utilisent la CropBox d'origine zéro ; sur une CropBox décalée, les boîtes étaient décalées de son origine ([échec conservé](reports/ingestion/w009-pdfium-20260930/native-pdfium-nominal-20260930T142447Z/), 4/8).

**Choix retenu :** profil `pdf.pdf_backend: pypdfium2`, `ocr_intrinsic_aspect: true`, `ocr_cell_ink_crop: true`, `ocr_min_word_confidence: 0.8`. La page PDFium utilisée par notre backend (`services/ingestion/lifecycle.py`, `crop_consistent_pdfium_page_class`) translate cellules de texte et boîtes d'objets vers la CropBox d'origine zéro selon la rotation, et applique l'inverse aux requêtes texte-dans-rectangle ; le parseur officiel n'est pas modifié. `docling_parse` reste sélectionnable par profil.

**Preuves :** test unitaire sur vrai PDFium (`tests/unit/test_ingestion_pdfium_crop.py`, 5/5, échoue 4/4 sur la page Docling non corrigée) ; voie native `pypdfium2` 8/8 ([rapport](reports/ingestion/w009-pdfium-20260930/native-pdfium-cropfix-20260930T155705Z/)) ; quatre essais OCR sur le profil nominal sans variable de test 4/4 en 602 s, pic privé 1556 Mio, minimum disponible 3695 Mio ([rapport](reports/ingestion/w009-pdfium-20260930/ocr-nominal-w009-cropfix-20260930T155843Z/)).

**Conséquences :** empreinte d'extraction modifiée : le prochain réindex relance le worker. La correction du repère est à revérifier à chaque mise à jour de Docling (le défaut amont peut être corrigé, la translation deviendrait alors double). Aucune validation sur les PDF métier à ce stade.

## W010 Clé d'API Qdrant propre à chaque vie du serveur

**Date :** 30 septembre 2026, 16:40 UTC. **Statut :** acquise ; implémentée et vérifiée sur le binaire officiel et sur l'instance principale.

**Contexte :** défaut D08.3 observé le 30/09 à 09:30 UTC : Qdrant 1.19.1 acceptait `GET /collections` avec un Host étranger ([preuve](reports/host-origin-live-20260930T0930.json)). Qdrant n'écoute que sur 127.0.0.1, mais une page web servie par un domaine étranger peut atteindre ce port après rebinding DNS et lire ou modifier la collection, puisque ce serveur ne vérifie ni Host ni Origin. L'API et Ollama refusaient déjà ces requêtes.

**Choix retenu :** le superviseur tire une clé aléatoire de 43 caractères (`secrets.token_urlsafe(32)`) à chaque démarrage et la transmet au seul enfant Qdrant par la variable de surcharge officielle `QDRANT__SERVICE__API_KEY` ([QDR04](SOURCES.md)) : elle n'est écrite ni dans `qdrant.yaml` ni dans `runtime.json` (qui ne porte que `qdrant_auth: api_key`). L'API la reçoit par `RAG_QDRANT_API_KEY` et l'envoie dans l'en-tête `api-key`. Les outils locaux de l'instance (sauvegarde, comparatif, contrôles) la lisent dans `control/qdrant-api-key`, supprimé à l'arrêt comme `admin-token`. La restauration donne sa propre clé au serveur Qdrant temporaire. TLS n'est pas activé : la clé circule uniquement sur loopback.

**Écarté :** clé fixe dans le profil (versionnée, partagée entre instances) ; clé écrite dans `qdrant.yaml` (persistante après l'arrêt) ; vérification de Host par un proxy supplémentaire (composant de plus, sans source officielle pour ce montage).

**Preuves :** [contrôle réel des gardes](reports/http-guards-live-20260930T1636.json) 15/15 (`tools/qualification/http_guards.py`) : `/collections` sans clé 401, avec Host et Origin étrangers 401, `/telemetry` 401, avec clé 200 ; API et Ollama inchangés (400/403) ; readiness `qdrant: true` et recherche dense réelle `points/query` 200 via l'API. Test d'intégration sur le binaire verrouillé (`tests/integration/test_runtime_qdrant_auth.py`). Sauvegarde puis [restauration](reports/restore-qdrant-key-20260930T163652Z.json) avec clé : 11 points restaurés.

**Conséquences :** `/`, `/healthz`, `/readyz` et `/livez` restent lisibles sans clé (liste blanche de Qdrant 1.19.1 : version et sondes, aucune donnée). Tout appel direct à Qdrant hors de l'API doit lire la clé de l'instance ; une instance démarrée avant ce changement n'a pas de clé et reste exposée jusqu'à son redémarrage. Ce contrôle applicatif ne remplace pas le blocage réseau du système (D08.1).

## W011 Session locale du poste, ouverte par un lien à usage unique

**Date :** 30 septembre 2026, 17:33 UTC. **Statut :** acquise ; implémentée (API, interface, lanceur `open`, outils, E2E) et déployée sur l'instance principale à 18:28 UTC (contrôles dans le journal du 30/09, 18:17–18:31).

**Contexte :** demande utilisateur (vers 16:45 UTC) d'aligner sessions, cookies, expiration, révocation, déconnexion, autorisations et protections de l'API sur `D:\enhacements\decodair`, en retenant seulement ce qui convient à l'architecture ; en développement ni `Secure` ni TLS imposés, en production des réglages adaptés. Avant ce changement, toute route `/api/v1` répondait à une requête loopback portant un Host et une Origin légitimes, sans autre condition. Analyse détaillée : [security-reference-decodair-2026-09-30.md](reports/security-reference-decodair-2026-09-30.md).

**Choix retenu :** refus par défaut des routes `/api/v1` hors sondes de disponibilité, échange du lien et déconnexion ; accès par session de navigateur ou par le jeton de contrôle de l'instance (outils locaux). La session s'ouvre par un lien à usage unique (256 bits, 5 min) que le lanceur obtient avec le jeton de contrôle ; cookies `HttpOnly` (session) et lisible (CSRF), `SameSite=Strict`, `Path=/`, `Max-Age` = durée absolue ; registre en mémoire du processus API, seules les empreintes SHA-256 conservées ; inactivité 120 min et durée absolue 12 h (profil `security`) ; rotation à l'ouverture ; jeton CSRF synchroniseur exigé sur les mutations de session ; déconnexion qui efface toujours les cookies et ne révoque qu'avec le CSRF ; révocation globale par l'administration locale ou au redémarrage ; journal `logs/security-audit.jsonl` sans secret. En-têtes ajoutés : `X-Frame-Options`, `Permissions-Policy`, `Cross-Origin-Opener-Policy`, `Cache-Control: no-store` et `Vary: Cookie` sur l'API ; HSTS en production. `security.environment: production` exige certificat et clé TLS lisibles, préfixe `__Host-` et `Secure`, désactive `/api/docs`.

**Écarté :** comptes et mots de passe (mono-utilisateur, D-01), rôles, limitation de débit par adresse (toujours 127.0.0.1), `X-XSS-Protection` (obsolète selon l'OWASP), identifiant de session stocké en clair.

**Preuves :** `tests/integration/test_api_session.py` (9 tests : refus par défaut vérifié sur chaque route montée, cookies, usage unique, expiration du lien, inactivité et durée absolue, CSRF, déconnexion, fixation, révocation globale, en-têtes, audit sans secret, production) et `tests/integration/test_api_http.py` (28 tests rejoués avec une vraie session).

**Conséquences :** l'atelier s'ouvre par `.\rag.ps1 open` ; un signet vers `/workspace/` affiche une invitation à rouvrir la session. Les outils locaux (sauvegarde, qualification, import) présentent le jeton de contrôle. Un redémarrage de l'API ferme toutes les sessions.

## W012 Figures non interprétées : limite déclarée, publication automatique

**Date :** 30 septembre 2026, 19:47 UTC. **Statut :** acquise (arbitrage de l'utilisateur reçu avant 19:40 UTC, heure exacte non relevée) ; implémentée et testée, appliquée aux extractions produites après ce changement.

**Contexte :** sur le corpus réel, les 4 documents extraits sont tous « extraction partielle » et restent non interrogeables jusqu'à une publication manuelle. Une partie de cette classification vient de zones graphiques (`GRAPHIC_INTERPRETATION_UNAVAILABLE`, pas de voie vision par conception) et de pages sans rien à lire (logo seul, préflight `graphic_uncertain`), qui ne perdent aucun texte. La spécification se contredit : `SPEC_ARCHITECTURE.md` range le contenu graphique dans `unresolved` (tableau des états) mais demande des métriques distinctes « non résolue » et « graphique ». Question posée à l'utilisateur : publier automatiquement ces documents (recommandé) ou garder la publication manuelle ; réponse : publier automatiquement.

**Choix retenu :** la publication reste explicite seulement en cas de perte de texte réelle ou non prouvée. `services/api/indexing.py`, `text_loss()` : partiel si des pages manquent, si une zone non résolue a un autre motif qu'une figure non interprétée, si une page en erreur avait du texte à lire, ou si l'extraction ne déclare pas un parseur complet (`parser_complete`, ajouté par `services/ingestion/pipeline.py` ; une extraction antérieure sans cet indicateur reste partielle par prudence). Les avertissements restent attachés à la génération et s'affichent regroupés (« Schémas ou images non interprétés, pages … »). Une conversion Docling en échec conserve désormais un résumé de ses erreurs (composant, module, début du message) pour le diagnostic.

**Preuves :** `tests/unit/test_api_publication_policy.py` (règle, 9 cas), `tests/unit/test_api_jobs.py::test_api_graphic_only_partial_extraction_is_published_automatically`, `tests/unit/test_ingestion_pipeline.py` (indicateur du parseur, erreurs Docling conservées).

**Conséquences :** sur les 4 documents actuels, seul « Evaluation module4 » remplit la règle (figures et une page réduite à un logo) ; il doit être réextrait pour porter l'indicateur. Les trois autres gardent une perte de texte réelle (pages non converties, orientation OCR non déterminée) et restent à publier explicitement ou à corriger. L'empreinte d'extraction change (sources d'ingestion modifiées).

## W013 Protocole d'évaluation sur le corpus réel, sans juge et sans fuite du corpus

**Date :** 30 septembre 2026, 20:36 UTC. **Statut :** acquise (demande utilisateur de 17:37 UTC : méthode fondée sur des sources officielles, appliquée puis critiquée) ; séries 1 et 2 de recherche et de contexte exécutées vers 21:18 et 21:23 UTC ([rapport](reports/evaluation/corpus-reel-2026-09-30.md)) ; génération non mesurée.

**Contexte :** l'utilisateur demande que tests et évaluation portent sur son corpus `PDF/`, sans questions annotées par un expert. Le dossier de sources ([evaluation-methodology-sources-2026-09-30.md](reports/evaluation-methodology-sources-2026-09-30.md), 31 sources primaires lues, EVA01–EVA31) propose un protocole ; les seuils et la répartition de `QUALIFICATION.md` §6-7 restent la référence.

**Choix retenu :** (1) découpler recherche/contexte (sans modèle, sur tout le jeu) et génération (échantillon, créneaux sans utilisateur) ; (2) métriques déterministes par identité de bloc : Success@10, MRR@10, présence dans la liste finale et dans le contexte réellement sérialisé (`POST /api/v1/admin/evaluation/context`), abstention de recherche (`identifier_not_found_in_scope`) et fuite de périmètre ; (3) questions générées localement par gabarits à partir des blocs publiés : valeur avec unité, identifiant discriminant, hors périmètre, sans réponse par identifiant voisin absent du corpus ; alternatives déclarées ; recouvrement lexical mesuré sur les mots porteurs et ventilé par tranche fixe (faible < 0,5 ≤ partiel < 1 = complet ; les terciles se confondaient en série 2) ; (4) séparation développement / tenu à l'écart par document ; (5) intervalles de Wilson à 95 % et dénominateurs publiés ; (6) juge local exclu des décisions (tri seulement, accord à mesurer d'abord) ; (7) le jeu de questions contient du texte du corpus : il reste sous `.runtime/evals/`, hors Git et hors de toute sortie ; seuls les agrégats et identifiants sont versionnés ; l'analyse des échecs se fait sur des traits structurels (catégorie, voie d'extraction, recouvrement, rang), sauf autorisation explicite de l'utilisateur de lire des extraits.

**Écarté :** métriques RAGAS dépendantes d'un LLM (juges validés sur des modèles bien plus grands, EVA09, EVA11, EVA16) ; génération de questions par le modèle local pour la première série (coût CPU et concurrence avec l'usage) ; publication de chiffres sans intervalle.

**Conséquences :** la première série mesure la capacité à retrouver le bloc d'origine d'une question tirée du texte extrait, pas l'utilité métier (limites §4 du dossier : validité externe, circularité de l'extraction, petits effectifs). Les extractions partielles de CPR-07A et MR2_30A ont été publiées explicitement par l'intégrateur à 20:35 UTC, celle d'« essais MIGBT » à 21:16 UTC, pour que l'évaluation porte sur plus d'un document ; action réversible par réindexation, visible dans le Suivi.
## W014 Jeu de questions de référence établi par lecture intégrale des documents

**Date :** 30 septembre 2026, vers 22:48 UTC. **Statut :** acquise (demande utilisateur reçue vers 22:44 UTC). À 22:48 : lecture en cours, jeu non encore exécuté. Depuis : jeu établi (85 questions, dont 72 avec réponse) et exécuté pour la recherche, mesure A le 30/09 à 23:09, mesures B et C le 01/10 à 00:41 et 00:49 (W015) ; génération sur ce jeu (EV-3) interrompue faute de mémoire le 01/10 à 01:24 ; validation par un expert toujours attendue (point à trancher n° 2).

**Contexte :** la qualification métier était bloquée faute de questions annotées par un expert (point à trancher n° 2). L'utilisateur demande que l'assistant produise lui-même ce jeu « en lisant profondément les documents ». La règle du dossier interdisait jusqu'ici d'envoyer le texte du corpus à un service externe et W013 réservait la lecture d'extraits à une autorisation explicite.

**Choix retenu :** (1) autorisation explicite de l'utilisateur, limitée à ce jeu : les documents publiés pour l'évaluation (CPR-07A, MR2_30A, essais MIGBT, Evaluation module4) sont lus en entier par l'assistant et par des agents de lecture du même service, sur les PDF originaux ; (2) questions rédigées comme les poserait un technicien du métier, au schéma V2.1 du jeu synthétique (`expected_answer`, `important_values`, `expected_units` avec page et extraits exacts), catégories de `QUALIFICATION.md`, questions sans réponse vérifiées sur tout le document ; (3) le jeu contient du texte du corpus : il reste sous `.runtime/evals/annotated-v1/`, hors Git ; seuls des agrégats et des identifiants de questions sont versionnés ; (4) chaque question porte `annotation_state: ASSISTANT_READ_NOT_EXPERT_VALIDATED` : l'assistant n'est pas un expert métier, le jeu est une référence de lecture à faire relire par un expert ; (5) les extraits exacts sont rattachés automatiquement aux blocs de la génération active ; un extrait non rattaché fait évaluer la question au niveau de la page.

**Écarté :** génération des questions par le modèle local (circularité avec le système évalué) ; affichage ou versionnement du texte des questions.

**Conséquences :** premier jeu de questions non dérivées du texte extrait par le système lui-même, donc sans le biais de construction des séries W013 ; validité métier toujours limitée tant qu'un expert n'a pas relu le jeu. Le point à trancher n° 2 reste ouvert pour cette validation.
## W015 Découpage section-pack-v1 : blocs courts d'une même section regroupés jusqu'à la cible

**Date :** 1er octobre 2026, 00:57 UTC. **Statut :** acquise (choix technique dans le périmètre de R21 et de la spécification) ; déployée sur l'instance principale à 00:47.

**Contexte :** la spécification demande de découper aux frontières structurelles avec une cible de 320 tokens E5 ([SPEC_ARCHITECTURE.md](SPEC_ARCHITECTURE.md), découpage). Le découpage `codepoint-block-v1` faisait un chunk par bloc (13 à 41 tokens en moyenne selon le document) ; le diagnostic de la série 2 attribuait 9 pertes sur 10 à la branche lexicale, pénalisée par ces chunks minuscules.

**Choix retenu :** blocs consécutifs de texte et de titres d'une même section connue, sur une même page, joints par « \n » tant que le texte tient dans la cible ; tableaux, figures, légendes, blocs sans section et blocs plus longs que la cible restent seuls et se découpent comme avant ; une ligne `chunk_sources` par bloc, citations et coupe au périmètre inchangées ; révision `section-pack-v1` dans l'empreinte de génération.

**Mesure (jeu W014, même extraction, apparié) :** bloc attendu dans le contexte 46 → 53 sur 68 sur le document de la question (+11 / −4, McNemar exact p = 0,12), 37 → 41 sur toute la bibliothèque (+10 / −6) ; page attendue dans le contexte 60 → 61 et 51 → 48 sur 72. Taille moyenne des chunks : MR2_30A 31 → 125 tokens, CPR-07A 41 → 113, MIGBT 13 → 52.

**Conséquence acceptée et à suivre :** sur toute la bibliothèque, les questions en français sur le document italien (MIGBT) perdent leur page dans le contexte (9 → 4 sur 16) ; hypothèse : ses chunks minuscules étaient favorisés par la normalisation de longueur de BM25. Aucun gain ni perte n'est significatif à ces effectifs ; à remesurer sur le corpus complet et avec la génération (EV-3).
## W016 Plafond de rendu d'une région OCR porté à 13 millions de pixels

**Date :** 1er octobre 2026, 06:44 UTC. **Statut :** acquise (correction d'un défaut dans le périmètre de R6 et R7) ; profil livré et copie documentaire mis à jour, appliquée à l'instance principale à son prochain redémarrage.

**Contexte :** essai DEV du 01/10 sur instance isolée : la fixture scannée DA-P02 (A4, une image par page) ne produisait aucun texte, chaque page étant refusée en `OCR_RENDER_LIMIT` avant OCR. La région OCR est rendue à l'échelle 3 (216 ppp) avec le suréchantillonnage de PDFium (1,5 fois puis réduction) : une page A4 entière demande 10,1 millions de pixels, une page Lettre 9,8, une page Legal 12,5, pour un plafond de 8 millions fixé dès l'import initial sans justification consignée. Le test qui prétendait couvrir « les scans A4 à 216 ppp » ne contrôlait que la page, sans région bitmap.

**Choix retenu :** `pdf.max_ocr_region_pixels` = 13 000 000 (profil livré, copie documentaire, valeur par défaut du code). La résolution OCR n'est pas réduite : la documentation officielle de Tesseract recommande au moins 300 ppp ([ImproveQuality](https://tesseract-ocr.github.io/tessdoc/ImproveQuality.html), consultée le 01/10/2026) et l'OCR du projet travaille déjà à 216 ppp ; une hausse de résolution serait une décision séparée, à mesurer. Le plafond de page (`max_page_render_pixels`, 8 millions) est inchangé : un A3 ou plus grand reste refusé et déclaré.

**Mesure :** test paramétré A4, Lettre et Legal en pleine page (rouge avant, vert après) ; DA-P02 réimporté sur instance isolée : les deux pages passent à l'OCR, toutes les valeurs de la page 1 et le tableau de la page 2 sont lus ; 7 mots de faible confiance restent signalés comme régions non résolues, si bien que la génération est partielle et attend une publication explicite (W012).

**Conséquences :** allocation transitoire de rendu d'une région au plus 13 millions de pixels (environ 52 Mo en 4 octets par pixel), sans effet mesuré sur l'estimation d'admission d'extraction ; les extractions déjà faites ne sont pas refaites ; une page scannée de format courant devient exploitable au lieu d'être déclarée sans texte.
## W017 Placement mémoire Qdrant exprimé par `memory`, forme dépréciée `on_disk` retirée

**Date :** 1er octobre 2026, 10:49 UTC. **Statut :** acquise (traitement d'une dépréciation à la version installée, D10.3) ; configuration de collection, contrôle effectif et documentation mis à jour ; collection existante de l'instance principale inchangée à 10:49, migrée en place le 1er octobre à 12:17 sur décision de l'utilisateur (complément ci-dessous).

**Contexte :** le schéma OpenAPI officiel du tag Qdrant v1.19.1 ([QDR05](SOURCES.md)) marque `VectorParams.on_disk`, `HnswConfigDiff.on_disk` et `on_disk_payload` comme dépréciés, au profit de `memory` (`cold`, `cached`, `pinned`), qui prévaut si les deux formes sont présentes. `config/qdrant.collection.json` utilisait les trois champs dépréciés, ce que `CONFIGURATION.md` §6 demandait de migrer dès que la version retenue expose le successeur.

**Choix retenu :** vecteurs denses `memory: cold`, payload `payload.memory: cold`, graphe HNSW `memory: cached`, soit les valeurs que le schéma donne comme équivalentes des anciens réglages (`on_disk: true` → `cold`, HNSW `on_disk: false` → `cached`, `on_disk_payload: true` → `cold`). Le contrôle relu après création (`placement_matches`, `services/api/retrieval.py`) exige ce placement sous la nouvelle forme et accepte encore l'ancienne pour une collection créée avant cette décision. `pinned` n'est pas retenu : le schéma le refuse pour les vecteurs denses et le payload, et le garder pour le graphe imposerait qu'il tienne en RAM en permanence, sans mesure à ce jour.

**Mesure :** collection de sondage créée sur instance isolée avec la nouvelle forme (200), configuration effective relue ; autocontrôle complet sur instance isolée (import, extraction, recherche, provenance) avec une collection créée par le code courant, placement relu dans le stockage ; tests unitaires 473/473 ([rapport](reports/qdrant-memory-2026-10-01.json)).

**Conséquences :** les nouvelles collections (installation neuve, changement d'identité d'embedding) n'emploient plus de champ déprécié. La collection existante de l'instance principale garde l'ancienne forme, fonctionnelle en 1.19.1 et sans avertissement dans ses journaux ; sa migration (recréation par réindexation ou mise à jour des paramètres) est une opération sur l'index de l'utilisateur, à décider séparément et à refaire avant toute version de Qdrant qui retirerait l'ancienne forme. Retour arrière : restaurer l'ancien `config/qdrant.collection.json` ; le contrôle accepte les deux formes.
**Complément W017 (1er octobre 2026, 12:17 UTC) :** sur décision de l'utilisateur (12:15), la collection existante de l'instance principale est migrée en place par `PATCH /collections/{nom}` avec `{"vectors": {"dense": {"memory": "cold"}}, "hnsw_config": {"memory": "cached"}, "params": {"payload": {"memory": "cold"}}}` (schéma `UpdateCollection` v1.19.1). Avant : 724 points, ancienne forme seule ; après : statut vert, 724 points, `memory` présent sur les trois composants (l'ancien drapeau `on_disk` reste affiché, `memory` prévaut), contrôle `placement_matches` vrai, cohérence SQLite/Qdrant conservée, recherche réelle 6 résultats ([rapport](reports/qdrant-memory-migration-main-2026-10-01.json)). Retour arrière : même mise à jour avec les anciennes valeurs, ou réindexation depuis SQLite, qui reste la référence.

## W018 Double plateforme : Windows 11 x86-64 et Linux aarch64 natifs

**Date :** 1er octobre 2026, 14:52 UTC. **Statut :** décision acquise de l'utilisateur (« ajuster selon l'environnement ici, ça doit rester compatible aussi avec Windows ») ; réalisation livrée sous Linux aarch64 (lots J0 à J7, restes listés au plan) ; qualification Linux aarch64 exécutée le 02/10/2026 (lot J8, tableau « Qualification Linux » de la DoD) ; Linux x86-64 résolu, jamais exécuté ; preuves Windows acquises inchangées.

**Contexte :** le dépôt est cloné le 1er octobre à 12:42 UTC sur un second poste : NVIDIA Jetson AGX Orin Developer Kit (L4T R35.4.1, Ubuntu 20.04.6, aarch64, glibc 2.31, 61 Gio de RAM partagée CPU/GPU, mode d'alimentation `MODE_30W` : 8 cœurs Cortex-A78AE en ligne plafonnés à 1,728 GHz). L'inspection en lecture seule du même jour constate que rien n'y est exécutable : verrou uv limité à `win32`/`AMD64`, supervision dépendante de pywin32 et de `msvcrt`, lanceurs PowerShell, binaires Windows, Python 3.8 et 3.9 seulement.

**Choix retenu :** W001 reste valide pour Windows ; Linux aarch64 natif devient une seconde plateforme supportée, au même niveau d'exigence : processus natifs sans Docker ni WSL, aucune élévation de privilèges, versions et empreintes verrouillées, provisionnement par le lanceur. Toute modification préserve le comportement Windows : la résolution Windows de `uv.lock` est identique (mêmes paquets, roues et empreintes, comparaison du 01/10 à 15:09), et les mécanismes Windows qualifiés (Job Object, verrous `msvcrt`, `rag.ps1`) ne changent pas. Sous Linux : uv 0.12.21 et CPython 3.12.14 gérés par uv dans `.runtime/` ; torch et torchvision en variante `+cpu` de l'index officiel PyTorch, la roue PyPI aarch64 tirant CUDA 13 ; Qdrant 1.19.1 `aarch64-unknown-linux-musl` ; Ollama 0.35.0 `linux-arm64` ; Tesseract 5.4.0 compilé depuis les sources officielles ; supervision par groupe de processus POSIX, signaux et verrous `flock` ; lanceur `rag.sh`. Le calcul reste sur CPU (`llm.num_gpu: 0`, D-01) : le GPU du Jetson n'est pas utilisé.

**Justification :** demande explicite de l'utilisateur. Toutes les versions verrouillées existent en roues officielles manylinux aarch64 compatibles avec la glibc 2.31 (contrôle PyPI du 01/10 sur les 126 paquets : seul pywin32 est propre à Windows) ; Qdrant et Ollama publient des artefacts officiels Linux arm64 pour les versions verrouillées.

**Sources :** LNX01 à LNX19 de [SOURCES.md](SOURCES.md) (consultées le 01/10/2026) ; contrôle PyPI des paquets verrouillés : LNX22 ; empreintes des artefacts x86-64 : LNX21.

**Conséquences :**
- Les critères D01 à D11 se qualifient par plateforme, chaque preuve déclarant sa machine ; une preuve Linux ne vaut pas pour Windows, et réciproquement.
- D07 exige un hôte de 16 Go au plus. Le Jetson en a 61, et cgroup v1 sans droits d'administration ne permet pas de borner la mémoire : ses mesures sont rapportées comme celles de ce poste, sans prétendre qualifier la cible 16 Go.
- Les données lourdes de ce poste (`.runtime/`, `.venv/`) résident sur la carte microSD `/media/safae/devsave1`, par liens symboliques, la partition système n'ayant que 9 Go libres ; `.gitignore` couvre aussi ces liens.
- Le mode d'alimentation n'est pas modifié : il exige des droits d'administration.

**Décision remplacée :** aucune ; W001 est étendue. Retour arrière : retirer l'environnement Linux de `[tool.uv] environments` et relancer `uv lock` ; la partie Windows du verrou reste identique.

**Révision (01/10/2026, W024 et W025) :** la phrase « Le calcul reste sur CPU (`llm.num_gpu: 0`, D-01) : le GPU du Jetson n'est pas utilisé » ne vaut plus pour la génération, qui passe sur GPU sur les voies qualifiées ; Docling et E5 restent sur CPU. Texte d'origine conservé.

**Complément W018 (1er octobre 2026, 16:37 UTC) :** précision de l'utilisateur vers 16:34 : « je ne veux pas une implémentation ou installation qui ne fonctionne qu'ici ; je dois pouvoir le faire dans n'importe quelle machine Windows tel qu'avant, et aussi Linux ». Conséquences : (1) la plateforme Linux couvre aarch64 et x86-64 : `uv.lock` résout trois environnements (`win32`/`AMD64`, `linux`/`aarch64`, `linux`/`x86_64`), les résolutions Windows et aarch64 restant identiques après l'ajout (comparaison scriptée du 01/10 à 16:36) ; `config/artifacts.lock.json` verrouille pour chacune ses binaires officiels (Qdrant 1.19.1 musl statique, Ollama 0.35.0 `linux-arm64` et `linux-amd64`), les sources de Leptonica et Tesseract valant pour les deux architectures Linux ; (2) aucun chemin, réglage ni prérequis propre au Jetson n'entre dans le code, les lanceurs ou le verrou : le placement de `.runtime/` et `.venv/` sur la carte microSD, par liens symboliques non versionnés, et le préchargement du modèle sont des aménagements locaux de ce poste, pas des étapes du produit ; (3) l'installation Windows reste celle qualifiée (`bootstrap.ps1`, `rag.ps1`, mêmes artefacts et mêmes empreintes) ; (4) la preuve d'installation Linux (D01) passe par `bootstrap.sh` puis `rag.sh provision` sur une racine neuve, sans édition manuelle. Les prérequis système de Linux (compilateur, CMake et en-têtes d'images pour Tesseract 5.4.0, ou un Tesseract 5.4.0 déjà installé) sont documentés comme l'est l'installation de Tesseract sous Windows.

**Complément W018, `pull-model` (option a de la ronde 5) :** après un tirage ou une dérivation, `pull-model` ne compare au verrou `config/models.lock.json` que les modèles du profil (`source_model` et `model`), avec les critères de `doctor` (`model_lock_differences` dans `services/runtime/cli.py`) : un modèle du profil absent du verrou ou non conforme fait échouer la commande, un autre modèle du verrou absent ou altéré ne la fait plus échouer, l'état global du verrou n'intervenant plus. `doctor` juge toujours tout le verrou (`profile_model_lock`). Le principe est celui du complément W021 de 20:46 UTC (section W024), auquel la réalisation est désormais conforme ; il vaut aussi sous Windows, où il n'a pas encore été exécuté (tests sous Linux seulement). Consigné le 01/10/2026 à 21:45 UTC.

**Complément W018, bibliothèque C dans `bootstrap.sh` :** avant tout téléchargement, `bootstrap.sh` lit la version de la glibc par `getconf GNU_LIBC_VERSION`, puis, à défaut, dans le dernier champ de la première ligne de `ldd --version` quand celle-ci nomme « GNU libc » ou « GLIBC » ; il refuse, en nommant la cause, musl, une bibliothèque C non reconnue et une glibc antérieure à 2.28 (roues `manylinux_2_28` du verrou). Le plancher GLIBC_2.28 de `bin/ollama` 0.35.0 n'est relevé que pour l'archive `linux-arm64` (`objdump -T` : GLIBC_2.17 et GLIBC_2.28 au plus, relevé reproduit sur ce poste le 01/10) ; celui de `linux-amd64` n'est pas établi. Essais : getconf et ldd simulés par les tests du lanceur, même comportement sous dash, bash et `bash --posix` ; aucun essai sur un poste musl ou à glibc antérieure à 2.28 réel. Consigné le 01/10/2026 à 21:45 UTC. Fondement : étiquettes `manylinux_2_28` des roues de `uv.lock` et LNX06 (glibc 2.28 exigée par PyTorch) ; le comportement de `getconf GNU_LIBC_VERSION` et de `ldd --version` n'a été vérifié contre aucune documentation officielle, seulement par les essais décrits.

## W019 Espace documentaire : `docs/` stabilisé, `RAG_Local_Agents/` vivant

**Date :** consignée le 1er octobre 2026 à 16:45 UTC ; organisation livrée le 30 septembre à 18:33 UTC (`10b5dd9`). **Statut :** acquise (demande utilisateur R14 reçue le 30/09 vers 09:34 UTC) ; décision consignée a posteriori, l'inspection du 01/10 ayant constaté qu'aucune entrée de ce registre ne portait l'arborescence (le lot R14 renvoyait à tort à W008).

**Contexte :** la charte (`CLAUDE.md`, section « Documentation et textes de l'interface ») exige un espace documentaire qui sépare la documentation vivante (plan, journal, décisions, preuves) de la documentation stabilisée (architecture, interfaces, exploitation, README), avec index et en-tête de statut.

**Choix retenu :** `docs/` porte la documentation stabilisée (architecture, interface HTTP et SSE, exploitation, sauvegarde et restauration, dépannage, schémas SVG générés par `tools/docs/diagrams.py`), indexée par `docs/README.md`, qui fixe aussi l'en-tête obligatoire et la règle vivant, stabilisé, généré, historique. `RAG_Local_Agents/` reste le dossier vivant du chantier et le référentiel d'exigences V2.1, sans déplacement, parce que `build_brief.py` et `verify_pack.py` dépendent de son emplacement. Le README racine est le point d'entrée.

**Justification :** charte du dépôt ; l'outillage existant interdit de déplacer `RAG_Local_Agents/`.

**Conséquences :** un document stabilisé ne change qu'après un changement réel et vérifié du système ; `tools/docs/check_docs.py` contrôle liens, en-têtes, statuts et schémas. Les documents de `docs/` restent référencés sur `e4c7caf` tant qu'ils n'ont pas été mis à jour pour W016, W017 et W018 (lot J9).

**Complément R14-1 du 02/10/2026 (16:49–17:32 UTC) :** les références stabilisées ont été confrontées au code courant, avec propriétaire logique exigé par le contrôle d'en-tête. Les rôles manquants deviennent `docs/specifications/SPECIFICATIONS.md` (comportements, cas limites et acceptation, sans recopier les exigences V2.1) et `docs/deploiement/DEPLOIEMENT.md` (commandes des scripts, effets persistants et limites des voies non exécutées). Le plan reste unique et à son emplacement. Revue indépendante des procédures contre leurs scripts et des affirmations contre le code ; 58 tests documentaires et `check_docs` 7/7 PASS. Référence : `5ca3685` avec modifications locales R14-1 datées, pas un commit de livraison inventé. Les installateurs, retours arrière et désinstallateurs non rejoués restent non qualifiés ; R14/R22 ne sont pas clos. Sources de méthode DOCS01/DOCS02 ; skill projet `project-documentation` créé avant ce travail. Preuves et limites au [journal](journal/2026-10-02.md).

## W020 Évaluation question-réponse sur le corpus réel du poste Linux (`PDF/MGV`, `PDF/TEST`)

**Date :** 1er octobre 2026, 18:13 UTC. **Statut :** acquise (demande de l'utilisateur reçue vers 18:10 UTC : « je t'ai mis un dossier PDF afin de faire des evals avec question réponse attendue et en se basant sur de vrais documents ») ; réalisée (lot J10 : recherche et contexte le 01/10, génération et jugement le 02/10 ; [rapport](reports/evaluation/corpus-linux-2026-10-01.md)).

**Contexte :** l'utilisateur dépose sur le poste Linux un dossier `PDF/` (ignoré par Git) de 4 documents réels, 208 pages avec couche texte : `MGV/MGV-CMD0002933794-B.1.pdf` (56 pages), `MGV/MGV-CMD0002933796-D.0.pdf` (140 pages), `TEST/ePMO.pdf` (2 pages A3, 236 images) et `TEST/modelcards.pdf` (10 pages). Les décisions W013 (protocole sans juge, agrégats seuls versionnés) et W014 (jeu de référence établi par lecture intégrale par l'assistant) fixent déjà la méthode sur le corpus du poste Windows.

**Choix retenu :** (1) même méthode que W014, appliquée à ce corpus : l'assistant et des agents de lecture du même service lisent les 4 documents en entier sur les PDF originaux, sur demande explicite de l'utilisateur, et rédigent des questions de métier avec réponse attendue, valeurs, unités, pages et extraits exacts (schéma lu par `tools/qualification/annotated_eval.py`), y compris des questions sans réponse vérifiées sur tout le document ; chaque question est relue par un second agent contre le PDF ; état `ASSISTANT_READ_NOT_EXPERT_VALIDATED` ; (2) séparation par document d'après les dossiers fournis : `MGV/` en développement, `TEST/` tenu à l'écart ; (3) les jeux et réponses contiennent du texte du corpus : ils restent sous `.runtime/evals/annotated-linux-v1/` et `.runtime/qa/`, hors Git ; seuls des agrégats, des comptes et des identifiants sont versionnés ; (4) import, extraction, recherche et génération passent par l'instance Linux réelle (`rag.sh`), modèle `qwen3.5:4b-text` sur CPU.

**Conséquences :** premier corpus réel qualifiable sur la plateforme Linux ; les mesures de ce poste ne remplacent pas celles du corpus du poste Windows (W013, W014) ; la validité métier reste limitée tant qu'un expert n'a pas relu le jeu (point à trancher n° 2).

**Complément du 02/10/2026 à 02:48 UTC :** la génération J10 a été faite en mode GPU (instance redémarrée en `auto`, W024 et W025), et non sur CPU comme l'indiquait le point (4) ; le rapport le déclare, aucun appariement CPU/GPU des réponses n'a été mesuré. Le jugement des réponses suit la grille D05 (deux juges indépendants par document, arbitrage contre le PDF) ; état `ASSISTANT_JUDGED_NOT_EXPERT_VALIDATED`.

## W021 Invariants du profil contrôlés au chargement, communs aux deux plateformes

**Date :** 1er octobre 2026, 18:59 UTC. **Statut :** acquise (traitement du constat C6 de l'inspection : une trentaine de clés du profil n'avaient aucun effet) ; réalisée et testée sous Linux ; comportement Windows identique avec le profil livré (`test_runtime_windows_profile_invariants.py`, plateforme simulée) ; suite Windows à rejouer sur le poste Windows.

**Contexte :** le profil `local16` portait des clés que le code ignorait (valeurs codées en dur) : modifier ces clés ne changeait rien, ce que le profil laissait croire.

**Choix retenu :** une clé dont la valeur livrée égale la valeur codée est désormais lue (`sqlite.busy_timeout_ms`, `sqlite.cache_size_kib`, `llm.connect_timeout_seconds`, `llm.keep_alive`, `app.asgi_workers`, `resources.unload_llm_before_ingestion`, `resources.scheduling.initial_mode`) ; une clé qui n'a qu'une valeur mise en œuvre est vérifiée au chargement et toute autre valeur refusée au démarrage avec la liste des clés en cause (29 clés de `FIXED_PROFILE_VALUES`, `services/api/settings.py`, plus `app.offline: true`, `app.telemetry: false`, `app.asgi_workers: 1`, `scheduling.initial_mode: interactive` côté runtime). Trois clés lues par `embedding.py` sont contrôlées plutôt que lues, pour ne pas changer l'identité `selector_sha256` des évaluations.

**Conséquences :** avec `config/local16.yaml`, comportement inchangé sur les deux plateformes ; un profil modifié sur une de ces clés est refusé au lieu d'être ignoré en silence. Les clés sans lecteur ni contrôle sont déclarées informatives dans `CONFIGURATION.md`. Retour arrière : retirer les contrôles de `settings.py`, `supervisor.py`, `api_entry.py` et `resources.py`.

**Compléments :** contrôle du stockage d'Ollama contre `config/models.lock.json` après `pull-model` (01/10, 20:46 UTC), consigné dans la section W024 ; restriction aux modèles du profil, consignée dans la section W018 (ronde 5).

## W022 Gel de `services/ingestion` pendant le chantier Linux

**Date :** 1er octobre 2026, 18:59 UTC. **Statut :** acquise (choix technique de l'intégrateur, conséquence de W018) ; à lever avec la prochaine évolution décidée de l'ingestion (point à trancher 8).

**Contexte :** l'empreinte d'extraction (`services/ingestion/config.py`, `fingerprint`) hache les sources de `services/ingestion/*.py`. Modifier un de ces fichiers, même un commentaire, rend caduques sous Windows le cache d'extraction et les points de reprise des traitements en pause (61 documents du corpus Windows).

**Choix retenu :** aucune modification de `services/ingestion/*.py` ni de `config/local16.yaml` pendant le portage Linux ; les adaptations passent par le runtime et l'API (commande Tesseract sans `.exe` hors Windows par `platforms.native_executable`, transmise au worker) et par les tests. Exception constatée et acceptée jusqu'à la levée du gel : `mypy` sous Linux signale 3 erreurs `attr-defined` dans `services/ingestion/checkpoint.py:44` (branche `msvcrt` choisie par `os.name`, que mypy ne relie pas à la plateforme) ; `mypy --platform win32` est propre et le code est exercé par les tests sur les deux plateformes. La levée remplacera `os.name == "nt"` par `sys.platform == "win32"` dans le même changement que l'évolution d'ingestion, qui invalidera de toute façon l'empreinte.

**Conséquences :** l'empreinte change quand même sous Linux avec le binaire Tesseract (`tesseract_executable_sha256`), propre à chaque poste ; aucune extraction Windows n'est rendue caduque par le portage.

**Complément W018 (1er octobre 2026, 18:59 UTC) :** sous Linux, arrêt de Qdrant et d'Ollama par SIGTERM au groupe de processus (Qdrant : « graceful shutdown », alors que SIGINT donne « forced » ; Ollama : SIGINT et SIGTERM traités de la même façon d'après `server/routes.go` v0.35.0, quatre essais réels avec le modèle chargé), Windows inchangé (CTRL+C console) ; un processus n'est tenu pour orphelin d'une instance que si son appartenance est prouvée (`RAG_DATA_DIR` initial égal à la racine de l'instance et exécutable du programme), `up` refusant de démarrer tant qu'il en reste, sans rien arrêter de lui-même. Sources : LNX17 pour Ollama ; pour Qdrant, observation des messages « graceful shutdown » (SIGTERM) et « forced » (SIGINT) dans les journaux de Qdrant 1.19.1 sur ce poste (journal du 01/10, 16:43–17:41), sans documentation officielle consultée.

## W023 Ouverture de session sous Linux : URL de boucle locale directe

**Date :** 1er octobre 2026, 20:09 UTC. **Statut :** acquise (choix technique de l'intégrateur après la revue de la ronde 4) ; mise en œuvre en ronde 5.

**Contexte :** `open` remet au navigateur un lien de session à usage unique (W011, 300 s, consommé à la première présentation). Sous Linux, la ligne de commande d'un processus (`/proc/<pid>/cmdline`) est lisible par les autres comptes locaux par défaut. Une page de redirection `file://` (0600) essayée en ronde 4 évitait le lien en clair, mais elle ne peut pas ouvrir de session : la navigation part d'une origine opaque, le navigateur envoie `Sec-Fetch-Site: cross-site` et l'API la refuse à juste titre (403) ; les navigateurs confinés (snap, Flatpak) ne lisent pas toujours le dossier de contrôle.

**Choix retenu :** comme sous Windows, `open` ouvre directement l'URL de boucle locale du profil ; le lien n'est ni écrit sur disque ni journalisé ; `rag.sh open --no-browser` (et `rag.ps1 open -NoBrowser`) affiche l'URL à ouvrir soi-même.

**Justification :** le poste cible est mono-utilisateur (charte : API loopback mono-utilisateur) ; le lien est unique et consommé dans la seconde par le navigateur ; la protection CSRF et la vérification de l'origine ne doivent pas être affaiblies pour accepter une origine opaque.

**Sources :** LNX20 ; SEC01 (Fetch Metadata) ; module `webbrowser` de CPython 3.12.14 lu dans le runtime installé (journal du 01/10, 21:35–21:52), consultation historique sans entrée au registre. Complément officiel actuel : [WB01 et WB02](SOURCES.md#complément-actuel-cpython-webbrowser-et-w023-d111-2-octobre-2026), consultés le 02/10/2026, sans antidater l'historique. **Retour arrière :** aucun sans nouvelle décision : la page `file://` essayée en ronde 4 est refusée par l'API (403) ; `--no-browser` reste le repli.

**Conséquences et risque résiduel :** sous Linux, le lien figure en clair dans la ligne de commande des processus lancés par `webbrowser.open` (`xdg-open`, `gio` ou le navigateur par défaut, selon la session) et de ceux qu'ils lancent, à chaque ouverture, que le navigateur tourne déjà ou non. Par défaut, `/proc/<pid>/cmdline` est lisible par tous les comptes locaux (`/proc` monté sans `hidepid`, comme sur le poste de référence). Sur un poste partagé, un autre compte local qui lit le lien avant que le navigateur le présente peut ouvrir lui-même la session, puisque la boucle locale est commune à tous les comptes du poste. Il accède alors à l'atelier dans les limites de `security.session_idle_minutes` et `security.session_absolute_hours`. Le navigateur de l'utilisateur affiche « Lien d'ouverture expiré ou déjà utilisé », et le journal d'audit consigne `session_link_rejected` (`unknown_or_used`). Une fois consommé, ou au-delà de `security.launch_link_ttl_seconds`, le lien encore visible dans la ligne de commande d'un navigateur ne sert plus. Repli dans le projet : `./rag.sh open --no-browser` affiche le lien, à coller dans un navigateur déjà ouvert ; il n'apparaît alors sur aucune ligne de commande. En cas de doute, `./rag.sh down` puis `./rag.sh up` invalident toutes les sessions, que l'API tient en mémoire. Parade hors projet : monter `/proc` avec `hidepid=1` (`noaccess`), qui rend `cmdline` inaccessible aux autres comptes, ou `hidepid=2` (`invisible`) (LNX20) ; cela exige des droits d'administrateur, hors du périmètre de la charte. Windows : `os.startfile` est inchangé depuis W011 et n'est pas réexaminé ici. Paragraphe révisé le 01/10/2026 à 21:45 UTC (ronde 5) : le texte précédent sous-estimait l'effet d'une lecture du lien par un autre compte.

**Complément de preuve du 02/10/2026 à 20:14 UTC :** le contrat officiel et le module installé sont concordants (WB01/WB02), sans changement du CLI. `new=2` demande un onglet, sans le garantir ; `True` ne prouve ni le chargement de l'atelier ni la consommation du lien dans une seconde. Cette dernière affirmation dans la justification historique n'est pas une mesure de recette. Sans affichage graphique, un navigateur texte peut être choisi et attendre sa fermeture : un échec immédiat n'est pas garanti. Le code confirme la transmission de l'URL dans des arguments de processus pour plusieurs contrôleurs, pas la visibilité réelle de ces arguments sur tous les systèmes. Ouverture native et audit hooks non qualifiés ; risques et repli ci-dessus conservés, aucune élévation engagée.

## W024 Accélération GPU détectée, proposée et utilisée automatiquement quand elle est disponible

**Date :** 1er octobre 2026, 20:21 UTC. **Statut :** acquise (demande de l'utilisateur reçue vers 20:20 UTC : « sur un poste pourvu de GPU comme ici, j'aimerais que le système soit proposé, détecté, utilisé automatiquement ») ; réalisée selon les arbitrages de W025 (lots J11.1 à J11.9 ; essai réel J11.8 le 02/10/2026) ; rejeu sous Windows (J11.10) à faire.

**Contexte :** D-01 imposait le calcul sur CPU (« ne pas contourner par GPU ») et le profil `local16` fixe `llm.num_gpu: 0`, refusé sinon par le runtime et l'API. Le poste Linux de ce chantier dispose d'un GPU intégré (Jetson AGX Orin, JetPack 5, CUDA 11.4) ; sur CPU, la première réponse réelle attend 114 à 175 s avant son premier mot.

**Choix retenu :** D-01 est révisée sur ce seul point : le CPU reste le socle, la plateforme de référence et le repli ; un GPU compatible est détecté au provisionnement et au diagnostic, proposé par `doctor` et utilisé automatiquement quand il est présent et que ses bibliothèques officielles sont provisionnées ; le mode CPU peut être imposé par le profil. Les postes sans GPU, Windows compris, se comportent comme avant. Le périmètre exact (génération par Ollama ; Docling et embeddings selon la disponibilité de roues officielles) sera fixé par l'étude des sources officielles.

**Conséquences :** la recette D07 (hôte de 16 Go, CPU seul) reste mesurée en mode CPU imposé ; toute mesure GPU est rapportée à part et ne coche aucun critère D07. Les seuils de la DoD ne changent pas. Décision remplacée : la partie « ne pas contourner par GPU » de D-01, conservée comme historique.

**Complément W021 (1er octobre 2026, 20:46 UTC) :** `pull-model` compare désormais, après le tirage et la dérivation, le stockage Ollama au verrou `config/models.lock.json` pour les seuls modèles du profil (`source_model` et `model`), avec les critères de `doctor`, et échoue en cas d'écart en conservant les fichiers pour diagnostic. Ce contrôle s'applique aussi sous Windows : auparavant, seul `doctor` détectait un stockage non conforme après un `pull-model` réussi. C'est une correction (un provisionnement ne doit pas se déclarer réussi sur un modèle différent du verrou), pas un changement de modèle.

## W025 Accélération GPU : arbitrages de réalisation (W024)

**Date :** 1er octobre 2026, 21:30 UTC. **Statut :** acquise (arbitrages de l'intégrateur sur la conception J11 et sa revue, dans le sens de la demande W024 ; l'utilisateur peut les réviser) ; réalisée (J11.2 à J11.8), documentée au commit `c32b759` ; rejeu sous Windows (J11.10) à faire.

**Contexte :** étude des sources officielles et essai réel du 01/10 (Ollama 0.35.0, complément officiel `ollama-linux-arm64-jetpack5`, SHA-256 `f7f1a7e8…` conforme à la release) : sur ce Jetson en `MODE_30W`, préremplissage d'une invite de 2 121 tokens en 7,6 s sur GPU contre 103,6 s sur CPU (×13,6), génération ×2,3 à ×2,7, modèle entièrement chargé sur le GPU (`size_vram` = `size`) ; l'archive générique seule échoue (« CUDA driver version is insufficient ») et Ollama se replie sur CPU. Docling et E5 n'ont aucune roue officielle GPU pour Python 3.12 sous JetPack 5 (dernière roue NVIDIA : torch 2.1.0a en cp38). Preuves de l'essai d'étude du 01/10 (hors dépôt, copie de travail de la session sur la carte microSD) : `run1-results.json` (SHA-256 `e4d84dfb…2f57`) et `run2-results.json` (`4a22e17e…a08d`) sous `/media/safae/devsave1/agentPDFDoc-runtime/hote/scratchpad/gpu/` ; copie sous `.runtime/qa/` à autoriser (point à trancher 17). Le facteur 13,6 vient du passage 2 (invite de 2 121 tokens : 103,6 s sur CPU, 7,6 s sur GPU) ; génération ×2,3 à ×2,7 sur ce même passage. Mesure de référence de l'application : J11.8 E5 (`.runtime/qa/j11-gpu-2026-10-02/E5-calibration-*.json`).

**Choix retenu :** (P1) GPU pour la seule génération par Ollama ; Docling et E5 restent sur CPU sur toutes les plateformes (une voie GPU pour eux exigerait de lever W022, un verrou à extras exclusifs, un artefact E5 en pleine précision et une réindexation : étude séparée). (P2) `provision` télécharge et extrait le complément officiel `jetpack5` ou `jetpack6` d'après `/etc/nv_tegra_release` (même règle que le code et le script officiels d'Ollama), sauf profil `cpu`. (P3) CUDA seulement : ROCm et Vulkan sont signalés, jamais utilisés ; si un GPU d'une autre bibliothèque coexiste avec un GPU CUDA, l'instance reste en CPU avec une proposition, car Ollama choisirait lui-même la bibliothèque (`sched.go`) ; l'environnement d'Ollama n'est pas modifié. (P4) mode `auto` : le GPU est utilisé automatiquement pour les couples plateforme-bibliothèque qualifiés par un essai réel (à ce jour : Linux aarch64 avec `cuda_jetpack5`) ; ailleurs, un GPU NVIDIA détecté est proposé par `doctor`, sans être utilisé d'office ; la valeur `llm.accelerator: gpu` sert à l'essayer sur un poste non qualifié (même détection, même repli) ; un poste sans GPU, Windows compris, ne change pas. (P5) un profil existant avec `num_gpu: 0` reste en CPU et reçoit une proposition. (P6) l'instance Linux de ce poste, lancée pour ce chantier, est redémarrée en `auto` après la réalisation. (P7) l'atelier indique le matériel de la génération (CPU ou GPU). (P8) W022 est amendée : la section `llm` du profil peut changer, l'empreinte d'extraction ne lisant que la section `pdf` (vérifié). (P9) aucune estimation de mémoire propre au GPU tant que les mesures ne l'exigent pas. Corrections de la revue intégrées : un repli sur CPU après un échec GPU refait une admission à froid avant de recharger le modèle ; le repli n'a lieu que sur une erreur 500 reçue avant le flux en mode GPU (pas sur 503, 499 ni 4xx) ; la mémoire unifiée est suivie avec `SwapFree` ; la recette D07 se mesure avec un profil `llm.accelerator: cpu`, contrôlé par l'outil de performance.

**Conséquences :** D-01 révisée par W024 et W025 ; la preuve D01.4 (« `up` refuse un profil où `llm.num_gpu` n'est pas nul ») est à revalider avec la nouvelle clé ; les documents et skills qui affirment « CPU uniquement » sont mis à jour après validation (lot J9).

**Retour arrière :** profil en `llm.accelerator: cpu` (corps de requête identique octet pour octet à l'état antérieur, test du lot J11.5) ou poste sans complément `ollama-gpu` ; aucune donnée ni index à migrer. **Sécurité :** aucune consultation d'avis de sécurité n'est consignée pour le complément `jetpack5` ; à faire avant le gel d'une livraison (RECHERCHE_ET_SKILLS.md, §1).

**Complément du 02/10/2026 à 00:51 UTC (revue de la réalisation) :** deux comportements s'ajoutent à la conception, après revue et contre-vérification. (1) Dans un `provision` complet, le complément `ollama-gpu` ne bloque plus rien : absent du cache hors ligne ou en échec de téléchargement, il est signalé (« génération sur CPU », commande `provision --only ollama-gpu` pour l'ajouter) et le provisionnement continue ; avec `--only ollama-gpu`, l'échec reste une erreur. Motif : le CPU reste le socle (W024) et un poste Jetson hors ligne ne doit pas perdre l'installation complète pour un complément facultatif. (2) Une instance en marche démarrée avant cette réalisation, sans état d'accélération consigné, est traitée comme une instance CPU : la détection d'un modèle chargé sur le GPU reste active et `doctor` demande `down` puis `up`. Le résumé de `doctor` n'annonce une accélération disponible que si une action dans l'atelier y mène (passer en `auto`, provisionner le complément, essayer `gpu`) ; les propositions sur le pilote NVIDIA ou sur un GPU d'une autre bibliothèque restent dans la rubrique, sans changer le résumé d'un poste sans GPU utilisable.

**Second complément du 02/10/2026 à 03:12 UTC (constat C3 de la relecture J11.9, recommandation M1 de la revue de conception) :** un GPU intégré à mémoire partagée avec le CPU (type `iGPU` de la découverte d'Ollama, cas des Jetson) n'est qualifié en `auto` que sur un poste de plus de 16 Gio de mémoire totale (taille de l'hôte de référence de D-01) ; au-dessous, ou si la mémoire ne peut pas être lue, l'instance reste sur CPU (raison `gpu_unified_memory_not_qualified`) et `doctor` propose d'essayer `gpu`. Motif : l'essai réel suggère qu'une partie de la mémoire prise par le GPU échappe à `MemAvailable` (hypothèse H-GPU-2, non mesurable sans root), alors que l'admission repose sur cette mesure. Le poste de l'essai (62 800 Mio) reste qualifié ; un Jetson de 32 Go passerait sur GPU sans avoir été essayé, la règle ne tenant compte ni du modèle de Jetson ni de sa mémoire au-delà du seuil. Un GPU dédié n'est pas concerné. Corrigé dans le même lot : une section `llm` ou `qdrant` qui n'est pas une table est refusée par l'API en 400 `invalid_profile`, au lieu d'une erreur interne.

**Complément du 04/10/2026 à 12:03 UTC — préférence GPU pour les essais de ce poste :** décision de l'utilisateur : privilégier le GPU, y compris pour une recette jusque-là exécutée sur CPU, lorsque les résultats attendus et les assertions restent applicables. Pour les prochains parcours fonctionnels de génération, utiliser la voie Ollama qualifiée en `llm.accelerator: auto` ; consigner le mode effectif et tout repli. Une étiquette CPU ne suffit pas à imposer ce mode. En revanche, D07 mesure explicitement le coût, la mémoire et la latence sur CPU : une série GPU produit d'autres mesures et ne satisfait pas cette condition d'équivalence. Docling et E5 restent CPU faute de voie GPU officielle compatible avec les artefacts verrouillés de ce poste (P1). Aucune identité de réponse CPU/GPU n'est présumée ou nouvellement démontrée ; les assertions du parcours restent à vérifier. Pas de changement des modèles, seuils ou données, ni de modification d'un profil de QA déjà gelé. L'essai modal courant ne génère aucune réponse et ne bénéficie pas de l'accélération Ollama.

## W026 Couverture d'un identifiant quand la question et la preuve sont dans deux langues

**Date :** 2 octobre 2026, 09:24 UTC. **Statut :** acquise (choix technique de l'intégrateur, constat D04.7 de la qualification Linux J8 et de sa relecture) ; réalisée et testée.

**Contexte :** l'état de couverture d'un identifiant (`identifier_coverage_states`, [IMPLEMENTATION.md](IMPLEMENTATION.md)) compare les termes de la question au texte des preuves qui portent l'identifiant. Sur le jeu DEV, deux défauts ont été observés : 20 questions sans réponse sur 20 étaient classées « couvertes », parce que « dans le document sélectionné » fournissait un terme présent dans tout contexte ; 7 questions anglaises sur 17, dont la preuve française était bien dans le contexte, recevaient à tort l'avertissement `identifier_present_no_answer_evidence` (« ne pas en déduire de réponse »), les termes anglais n'apparaissant pas dans le texte français. Une première correction classait « couvert » tout couple de langues différentes, ce qui supprimait aussi un avertissement juste (question anglaise sans réponse sur une preuve française).

**Choix retenu :** les mots qui désignent le périmètre ou le support (document, sélectionné, page, fichier…) ne comptent plus comme termes de la question ; quand la question et la preuve sont dans deux langues reconnues différentes, l'état est `identifier_present_languages_differ`, qui n'affirme ni la présence ni l'absence de la réponse : ni « couvert », ni avertissement. Les questions dans la langue des preuves gardent la règle précédente.

**Conséquences :** l'énumération des états change (contrat, [API.md](../docs/interfaces/API.md), [IMPLEMENTATION.md](IMPLEMENTATION.md)) ; une question anglaise sans réponse sur une preuve française n'est plus signalée par cet état : son abstention dépend du modèle et se mesure dans la grille D05 ; rejeu réel sur instance le 02/10 (lot R7 de la [qualification Linux](journal/2026-10-02.md)) : 16 des 20 questions françaises sans réponse reçoivent désormais l'avertissement (aucune en J8) ; 4 restent « couvertes », parce qu'un nom générique de la question (atelier, équipement, contrôle, essai) figure aussi dans le passage qui porte l'identifiant ; un seuil plus strict ferait perdre « couvert » à 61 à 85 des 91 couples répondables (simulation sur les mêmes contextes) : l'heuristique reste un indice, et l'absence de réponse fabriquée se juge sur les réponses (grille D05) ; aucune régression sur les questions répondables, les 7 questions anglaises de J8 passent à `identifier_present_languages_differ`.

**Sources :** aucune source externe : heuristique du projet (`LANGUAGE_MARKERS` et `text_language`, `services/api/retrieval.py`). **Retour arrière :** retirer l'exclusion des mots du périmètre et l'état `identifier_present_languages_differ` (`context.py` et `retrieval.py` modifiés par `419b526`, sans toucher la numérotation des pages du même commit), puis retirer l'état du contrat ; le rejeu R7 sert de référence.

## W027 Version moderne de PDF.js et navigateurs récents

**Date :** 2 octobre 2026, 14:35 UTC. **Statut :** acquise (décision de l'utilisateur, reçue vers 14:00 UTC : « je n'ai pas besoin de PDF legacy, je veux la dernière version »).

**Contexte :** lors de son essai de l'atelier sur ce poste, l'utilisateur a ouvert les documents dans Firefox 136, le navigateur par défaut de la session. Le lecteur a échoué avec « this._requestsByChunk.getOrInsertComputed is not a function ». La version moderne de pdfjs-dist 6.3.289 (`build/`) appelle `Map.prototype.getOrInsertComputed`, absente de Firefox 136. La [FAQ officielle de PDF.js](https://github.com/mozilla/pdf.js/wiki/Frequently-Asked-Questions#faq-support), consultée le 02/10/2026, réserve la version moderne aux toutes dernières versions de Firefox et de Chrome. Elle renvoie les autres navigateurs à la version `legacy`, qui porte des compléments (Firefox ESR, Chrome 125 et suivants, Edge, Safari 18 et suivants). Un passage à `legacy` a été réalisé et testé (225 tests web, E2E du lecteur 13/13 sous Chromium 153), puis retiré à la demande de l'utilisateur avant tout commit.

**Choix retenu :** l'atelier garde la version moderne de PDF.js (API et worker de `build/`). L'ouverture des documents exige un navigateur récent ; Chrome est retenu par l'utilisateur sur ce poste.

**Conséquences :** sur un poste dont le navigateur n'est pas à jour (Firefox ESR, Firefox 136 d'Ubuntu 20.04, Chrome antérieur), le lecteur PDF ne s'ouvre pas, alors que la bibliothèque, la recherche et les réponses fonctionnent. Ce prérequis est à inscrire dans le README et le dépannage. Les E2E restent menés avec Chromium headless 153.

## W028 Corrections J8 à effet de comportement : sondes de port POSIX et télémétrie d'ONNX Runtime

**Date :** 2 octobre 2026, 09:34 UTC (commit `419b526`), consignée a posteriori au lot J9. **Statut :** acquise (choix de l'intégrateur, constats D03.5 et D08.2 de la qualification Linux J8) ; réalisée ; rejouée en réel (R1, R4).

**Choix retenu :** (1) sous POSIX, les sondes de port (`port_probe`, `services/runtime/supervisor.py`) posent `SO_REUSEADDR` : un port en écoute reste refusé, une socket `TIME-WAIT` ne bloque plus le redémarrage ; Windows sans option. (2) `ORT_DISABLE_TELEMETRY=1` est posé avant tout chargement d'ONNX Runtime dans l'API (`ONNXRUNTIME_ENVIRONMENT`, `services/api/embedding.py`) et transmis au worker (`WORKER_FIXED_ENVIRONMENT`, `services/api/jobs.py`) ; sous Windows, la variable n'est pas lue (ETW) : limite déclarée, point à trancher 14.

**Sources :** J8S01 (ONNX Runtime v1.30.0) ; `SO_REUSEADDR` : J8S02, complétée le 02/10 à 17:36 UTC par Python, Linux man-pages et Microsoft. Ces sources ont été consultées après le correctif, non à sa date.

**Conséquences et preuves :** D03.5 et D03.6 PASS (rejeu R1, `fault_check` 4/4) ; D08.2 PASS (rejeu R4, aucune requête DNS de télémétrie hors ligne). **Retour arrière :** retirer `setsockopt` de `port_probe` et `ONNXRUNTIME_ENVIRONMENT` ; les défauts de J8 réapparaissent.

## W029 Levée du gel de l'ingestion (W022)

**Date :** 2 octobre 2026, 15:33 UTC. **Statut :** acquise (décision de l'utilisateur, réponse au point à trancher 11 : lever le gel) ; corrections locales vérifiées sur fixtures Linux, y compris la reprise du petit glyphe à 90° (campagne finale 9/9, API neuve 19/19) ; régression Python et relectures indépendantes validées sur ce périmètre, corpus et cible Windows non réextraits.

**Contexte :** la qualification Linux J8 a établi trois défauts d'extraction dans `services/ingestion` (D02.6 : schéma converti en texte OCR malgré `OCR_ORIENTATION_UNRESOLVED` ; D02.7 : tableau des pages 4 et 5 non rattaché ; D02.10 : unités d'un tableau scanné perdues), plus la perte du texte natif des pages au-delà du plafond de rendu (`ePMO`, point 8). W022 gelait ces fichiers pour ne pas rendre caduc le cache d'extraction du poste Windows.

**Choix retenu :** le gel est levé pour corriger ces défauts, avec tests rouges puis verts et rejeu de `extraction_check`. Remplacement de `os.name == "nt"` par `sys.platform == "win32"` dans `checkpoint.py` dans le même changement, comme prévu par W022.

**Conséquences :** l'empreinte d'extraction change. Les documents sont réextraits : ici à la suite de la correction, sous Windows au prochain passage, y compris les 61 documents en pause. L'utilisateur a demandé si l'extraction pouvait passer sur le GPU de ce poste pour aller plus vite. W025 (P1) établit que non avec des composants officiels : la seule roue PyTorch de NVIDIA pour JetPack 5.1.x vise Python 3.8, et onnxruntime-gpu exige CUDA 12.8 ou 13. L'extraction reste donc sur CPU. Durée observée le 01/10 pour les 4 documents de `PDF/` (208 pages, OCR compris, `MODE_30W`) : environ 2 h 20, soit environ 40 s par page, dominée par `MGV-D.0` (140 pages). Le jeu final (point 12) passe après ces corrections et le gel du code.

**Réalisation locale vérifiée avant W029-7 (02/10/2026, 16:49–17:32 UTC) :** aucune reconnaissance à 0° si l'orientation reste indéterminée ; section et tableau reconstruits entre fenêtres avec gardes d'en-tête courant ; dérivation des tableaux à séparateurs horizontaux et cellules séparées par de vrais espaces d'encre, avec négatifs ; repli sur le convertisseur natif existant en route auto, seulement si la couche native/mixte est fiable après refus de rendu. Le refus reste une limite non résolue et un état partiel, pas un contournement du budget. Les originaux et seuils sont conservés. Source W029S01/W029S02, unitaires, API réelle et revue indépendante au [journal](journal/2026-10-02.md). Cette campagne comptait 8 PASS / 1 FAIL sur le petit glyphe à 90° ; elle reste conservée comme preuve antérieure au correctif W029-7. La réextraction du corpus n'a pas commencé. Retour arrière éventuel : revenir au code antérieur dans un nouveau changement autorisé, conserver les révisions d'extraction et citations déjà publiées ; ne jamais supprimer le stockage pour retrouver une empreinte.

**Complément du 02/10/2026 à 18:01 UTC — W029-7 :** reprise de densité limitée aux petits glyphes non admissibles, un seul dérivé ×2 ; cellules admissibles et confiances non finies non remplacées, mêmes moteur/langues/PSM/seuil, budget régional et coordonnées inverses contrôlés. La variante systématique est écartée car elle dégrade une cellule DA-P03. Les bornes 24/64 pixels sont locales et testées, non prescrites par Tesseract (W029S01). Gel régional `6e9b6718…`, avis indépendant et 62 tests purs PASS ; neuf tests réels finaux PASS à 17:54 UTC, dont le scan à 90°, sans changer police, fixture ou seuil. Revalidation API sur instance neuve en cours ; aucun verdict sur le corpus ou Windows. Les traces et résultats détaillés restent au journal et au plan.

**Complément du 02/10/2026 à 18:09 UTC :** API neuve terminée à 18:07:16 UTC : 19/19 contrôles PASS sur les mêmes treize empreintes d'ingestion. Régression Python isolée et revue finale encore en cours ; réextraction du corpus non démarrée.

**Complément du 02/10/2026 à 18:25 UTC :** régression générale 1442 PASS/10 SKIP (cas Windows), corrections d'isolation des tests sans changement produit, avis indépendants favorables à l'intégration bornée. Les fenêtres de sauvegarde/réextraction du corpus et les anciennes citations restent à contrôler dans W029-6 ; aucune publication partielle automatique supplémentaire décidée.

## W030 Usage interne : registre des licences sans validation de redistribution

**Date :** 2 octobre 2026, 15:33 UTC. **Statut :** acquise (décision de l'utilisateur, réponse au point à trancher 13 : « tout ça c'est juste en interne »).

**Contexte :** D09.5 demande un registre des licences et avis de redistribution de tous les artefacts livrés ; l'analyse de distribution (P7) prévoyait une validation juridique des manques avant une redistribution.

**Choix retenu :** l'atelier est d'usage interne, sans redistribution hors de l'organisation. Aucune validation juridique n'est menée. Le registre produit par `services/runtime/inventory.py` (composants installés, licences déclarées, avis présents, manques signalés) suffit à D09.5 dans ce cadre. Le point P7 est clos.

**Conséquences :** pas de collecte des textes de licence manquants ni de dossier `LICENSES/` à compléter pour ce cadre. Une distribution hors de l'organisation rouvrirait D09.5 et P7.

## W031 Contrôle lint frontend maintenu et explicite

**Date :** 3 octobre 2026, 00:59 UTC. **Statut :** choix technique réalisé et contrôlé localement dans R15-3. À l'adoption à 00:59, nouveau build et recette navigateur encore requis ; résultats ultérieurs et travaux restants dans [PLAN.md](PLAN.md) et le [journal](journal/2026-10-03.md). Base publiée `05da85c`, modifications locales du manifeste, du verrou et de la configuration ESLint.

**Contexte :** le frontend avait un typage, des unités et un build, mais aucune commande lint. Les sources officielles consignées [R15S03–R15S19](SOURCES.md#contrôles-de-qualité-frontend-r15-2-octobre-2026) distinguent ces contrôles. ESLint 9 est hors support ; les plugins React général, import et JSX accessibility du preset Next complet ne déclarent pas ESLint 10. Un peer large du preset ne suffit pas à qualifier cette combinaison.

**Choix retenu :** `pnpm lint` exécute `eslint . --max-warnings 0`, avec une configuration flat versionnée. Six dépendances de développement sont fixées exactement : `eslint` 10.12.0, `@eslint/js` 10.0.1, `@next/eslint-plugin-next` 16.3.7, `eslint-plugin-react-hooks` 7.1.1, `typescript-eslint` 8.71.0 et `globals` 17.13.0. Conserver Next, React, TypeScript, PDF.js et pnpm aux versions existantes. Composition : recommandations JS et TypeScript, plugin Next direct avec Core Web Vitals, toutes les recommandations Hooks ; globals navigateur et Node selon les fichiers. Sources, scripts et tests sont inclus ; seuls les fichiers générés et l'authentification Playwright sont exclus. Aucun diagnostic ignoré, règle désactivée, correction automatique ou cache de lint pour obtenir le vert.

**Preuves :** installation frozen dans un nouveau pool privé avec engines/peers stricts, contrôles sémantiques de configuration et conservation de l'ancien pool ; lint réel 116 fichiers zéro erreur/avertissement à 00:20, puis lint du seul test de garde modifié PASS ; 274 unités et typage configuré PASS à 00:24. Résultats, rouges, reprises et avis indépendant au [journal du 3 octobre](journal/2026-10-03.md). Ces preuves valident la commande de contrôle, pas les parcours navigateur des corrections Hooks/PDF ; leur qualification demeure dans [PLAN.md](PLAN.md), R15-3.

**Conséquences :** les commandes de développement et les procédures de vérification doivent inclure le lint. Cette composition n'est pas le preset Next complet et n'ajoute pas les règles des trois plugins incompatibles : accessibilité, comportement et rendu restent contrôlés séparément. L'ajout de paquets a modifié le contexte peer Babel facultatif de Next/styled-jsx ; un build neuf sur ce graphe est nécessaire, même sans mise à jour du framework. Aucun changement de session, d'API ou de contrat métier n'est autorisé par le choix du linter.

**Reprise/retour arrière :** conserver manifeste, verrou, configuration et receipt du pool correspondant ensemble ; ne pas supprimer ni réinstaller de force le pool partagé. La procédure de préparation compare les versions, les fichiers de paquet et les marqueurs pnpm avant de remplacer le seul lien local `node_modules`. Toute révision de ce choix se contrôle sur un pool distinct, puis sur le vrai code ; elle ne justifie pas de désactiver les règles pour masquer une régression.

## W032 Modèle choisi au démarrage, Qwen 3.5 2B par défaut

**Date :** 4 octobre 2026, 20:37 UTC. **Statut :** choix utilisateur acquis, intégration locale R23 en cours de recette. Base publiée `3e56c75` et modifications locales ; résultats dans [PLAN.md](PLAN.md#r23--choix-du-modèle-de-génération-et-défaut-qwen-35-2b), pas de qualification globale déduite.

**Contexte :** après la demande initiale d'un 2B Q4_K_M, l'utilisateur demande explicitement `qwen3.5:2b` comme défaut et le choix du modèle. L'identité officielle de ce tag est Q8_0, distincte du tag Q4_K_M initial ; manifeste, couches et tokenizer versionné dans [R23S02](SOURCES.md#r23s02--identité-du-tag-2b-et-tokenizer-versionné). Les profils transmis aux enfants fixent déjà le modèle pour toute la vie de l'instance.

**Choix retenu :** `config/local16.yaml` utilise le tag exact `qwen3.5:2b`, source et servi identiques. `config/local16-4b.yaml` conserve octet pour octet l'ancien profil 4B Q4_K_M, servi par `qwen3.5:4b-text` selon W006. `--model qwen3.5:2b` ou `qwen3.5:4b` (PowerShell : `-Model`) sélectionne un fichier physique, sans téléchargement au démarrage. Un profil utilisateur explicite reste intact et exclusif de l'option modèle. Le tokenizer et les contrôles de provisionnement/doctor suivent le modèle sélectionné.

**Conséquences :** les questions d'une même instance utilisent son modèle ; aucune bascule à chaud ni option par question. L'API annonce son nom dans `generation.model` et le frontend explique le redémarrage nécessaire. Changer de modèle ne change pas les chemins persistants d'un profil utilisateur. Le réemploi 4B→2B→4B de l'index QV-01 est vérifié sans réindexation dans la recette bornée du [4 octobre](journal/2026-10-04.md#r23--choix-au-lancement-et-parcours-natifs-validés-relevé-2202-utc). Cette observation ne prouve ni une qualité équivalente ni la qualification d'un autre corpus ou d'une autre plateforme. Les estimations mémoire et une recette GPU sur ce Jetson ne satisfont pas D07.

**Reprise/retour arrière :** arrêter avec le profil réellement actif, reprendre la section `llm` du profil souhaité sans modifier les autres sections, puis provisionner, contrôler et redémarrer avec le même profil utilisateur. Avec les profils livrés, conserver le même choix `--model` dans toute la séquence. Garder les manifestes distincts et l'ancien 4B ; ne modifier aucun verrou pour accepter un digest inattendu. La procédure canonique est tenue dans [EXPLOITATION.md](../docs/exploitation/EXPLOITATION.md).

## W033 Reprise OCR limitée au contexte d'une rangée de grille

**Date :** 5 octobre 2026, 00:21 UTC. **Statut :** choix implémenté et extraction P03 native vérifiée en Linux aarch64 ; régression élargie, typages et revue finale indépendante favorables au relevé 00:32 UTC, avant publication. Référence : base `1d73064` et sources locales épinglées au [journal du 5 octobre](journal/2026-10-05.md#validation-finale-ciblée-relevé-0032-utc). Aucune clôture de R23-OCR-01, de D05 ou de Windows.

**Contexte :** une référence multiglyphe de la fixture DEV P03 reste sous le seuil de confiance 0,8 après OCR cellulaire. Elle ne relève pas de la politique mono-glyphe W029. L'essai ×2 dégrade un zéro en lettre O malgré sa confiance admissible ; il est rejeté. À densité native, le contexte de la même rangée restitue ses trois cellules exactement. Sources de segmentation et contrat du moteur : R23OCR-S01/S02/S04 dans [SOURCES.md](SOURCES.md#r23ocr--reprise-locale-des-petites-lignes-imprimées).

**Choix retenu :** ajouter `grid_row_native_density_retry_v1` après les baselines cellulaires d'une grille géométriquement validée. Même Tesseract 5.4.0, `fra+eng`, PSM 6, bordure existante et seuil ; densité native uniquement. Ne reprendre ni une rangée entièrement admissible ni une rangée avec confiance non finie ou retry mono-glyphe déjà tenté. Valider le candidat entier : confidences finies suffisantes, boîtes positives contenues dans le crop, chaque mot entièrement dans une seule cellule, toutes les cellules imprimées présentes. Le candidat doit confirmer les textes littéraux des voisines admissibles ; elles ne sont jamais remplacées. En cas de refus ou d'erreur récupérable, conserver la baseline.

**Conséquences :** rectangles source et final bornés avant allocation à 2048×128 pixels, hauteur d'encre 48, cumul au plafond régional, au plus 32 appels supplémentaires par région. Ces bornes ne changent pas 24/64/×2. Choix, hashes, dimensions, confiance et géométrie restent dans les métadonnées, sans texte OCR ou stderr. Les zones d'incertitude suivent le résultat sélectionné, pas une baseline abandonnée. La nouvelle source Python entre automatiquement dans l'empreinte d'ingestion ; les extractions anciennes ne sont ni écrasées ni requalifiées.

**Limites :** la réussite complète de P03 ne corrige pas P02. Les alphabets installés ne contiennent pas `±` et `·` ; best/fra, best/eng et fast/Latin inspectés ne couvrent pas non plus la paire. Aucun nouvel artefact adopté ni réparation lexicale. Publication API/index, résolution DEV et comparaison qualité restent distinctes de l'extraction.

**Reprise/retour arrière :** conserver les révisions et les citations publiées. Une révision du helper constitue un nouveau changement vérifié et une nouvelle empreinte ; aucun reset du stockage ou remplacement de source gelée pour revenir à l'ancien comportement. Le suivi et les reçus demeurent au plan/journal, pas dans cette décision.

## W034 Outils séparés avant toute extension LSTM

**Date :** 5 octobre 2026, relevé 01:34 UTC. **Statut :** choix technique
ROOT acquis pour la seule phase d'outillage ; exécution conditionnée à la
relecture du skill et du protocole. Entraînement et adoption proposés,
non autorisés par cette décision.

**Contexte :** les pistes d'alphabets inspectées ne couvrent pas la paire
scientifique requise. Le remapping officiel nécessite un réseau flottant,
un nouvel alphabet/recoder et des poids réellement appris. Le préflight
constate les outils absents du préfixe nominal et ICU/Leptonica présents.
Sources : [R23OCR-S07/S08](SOURCES.md#r23ocr-s08--procédure-dextension-et-sources-doutillage).

**Choix :** préparer une construction CPU séparée de Tesseract 5.4.0 à partir
de l'archive verrouillée, avec ICU et sans renderer Pango, cache neuf et
sources non modifiées. Construire uniquement les cibles nécessaires,
dont fusion d'alphabets et export des lexiques. Aucune installation dans
le préfixe du produit, modification système ou téléchargement implicite.
Une branche CMake ne sera tenue pour fonctionnelle qu'après configuration,
compilation et exécution des contrôles des outils réellement produits.

**Bornes de cette phase :** deux tâches de compilation au maximum, vingt
minutes de deadline, QA neuve sur le volume dédié, sous verrou lourd
exclusif ; RSS de la cohorte ≤8 Gio, espace consommé ≤2 Gio, réserve hôte
≥8 Gio disponibles, disque système ≥2 Gio et volume QA ≥20 Gio libres.
Mesurer périodiquement, arrêter uniquement les descendants possédés sur
dépassement, préserver les échecs. Aucun OCR, modèle, génération ou recette
native en parallèle. Ce sont des limites de travail, pas des mesures D07.

**Suite séparée :** poids flottants, langdata, fontes, données inédites,
split groupé, budgets et critères d'apprentissage devront être gelés et
relus avant un pilote. DEV/final restent hors de l'apprentissage ; aucun
choix de checkpoint d'après les erreurs de recette. Une éventuelle adoption
exige qualification produit et plateforme, nouvelle identité et retour
au modèle précédent. Les modèles nominaux, le moteur et les seuils restent
inchangés pendant l'étude.

## W035 Pilote isolé d'apprentissage des signes scientifiques

**Date :** 5 octobre 2026, 02:58 UTC. **Statut :** choix technique ROOT acquis
dans le chantier autorisé ; phases conditionnées à leurs contrôles et à une
relecture indépendante. Aucune adoption produit décidée.

**Contexte :** W034 a livré sept outils Tesseract 5.4.0 vérifiés sur Linux
aarch64. P02 reste non résolu. Les scripts de provisionnement et de génération
de lignes inédites ont respectivement 15 et 11 tests purs conformes ; ce ne
sont pas des téléchargements, des rendus ou des résultats d'apprentissage.
Sources et identités : [R23OCR-S09](SOURCES.md#r23ocr-s09--entrées-et-mesures-du-pilote-lstm).

**Phases retenues :**

1. Provisionner uniquement les neuf entrées officielles verrouillées dans la
   QA neuve `r23-ocr03-pilot-20261005-v2Er5T`, sur le support QA existant.
   Aucun poids ou fichier nominal remplacé. TLS vérifié, URLs immuables,
   tailles et Git blob SHA-1 contrôlés, SHA-256 calculés ; 8 Mio par fichier,
   16 Mio au total et 600 s. Tout partiel reste conservé et non admissible.
2. Après vérification réelle des entrées, préparer le proto-alphabet : ancien
   alphabet en premier, IDs préservés, seuls ajouts `±` et `·`, propriétés,
   recoder et lexiques contrôlés par aller-retour. Vérifier le réseau flottant
   et la fonte réelle, ses axes et sa couverture avant allocation raster.
3. Après revue du protocole exécutable, préparer 1 000 groupes généraux inédits,
   cinq familles de 200, graine 20261005, partage 800/200 fixé avant rendu.
   Chaque texte a deux variantes 28/36 pixels, dans le même split. Noto Sans
   normal, largeur 100/poids 400 selon l'ordre réel des axes, BASIC, 300 dpi,
   bordure 12 ; images bornées à 2048×96 et 196 608 pixels. Aucun PDF, texte,
   ID ou annotation DEV/final n'alimente cette préparation.
4. Continuer le réseau flottant best/fra avec l'ancien traineddata exact et
   le nouveau proto. Plafond 500 `training_iteration`, taux 0,0001 réinitialisé,
   `target_error_rate=0`, caches train/évaluateur de 64 Mio chacun. Un arrêt
   anticipé normal reste possible ; relever les compteurs réellement atteints.
   Dans Tesseract 5.4, `max_iterations` borne `training_iteration` ;
   `learning_iteration` peut être inférieur. Ni 500 mises à jour effectives,
   ni une convergence ne sont supposées au seul réglage du plafond.
   Exporter seulement le checkpoint courant terminal, pas un fichier classé
   « best » par son erreur TRAIN. Aucun classement de candidats sur DEV/final,
   aucune conversion integer dans ce premier pilote.

**Budget lourd commun :** verrou exclusif existant, environnement enfant
explicite, pas de LLM/OCR/recette native concurrents. Enveloppe 60 minutes :
préparation ≤15, apprentissage ≤30, export et deux bras d'évaluation ≤15.
Préparation RSS cohorte ≤2 Gio et QA ≤512 Mio ; suite RSS ≤4 Gio et QA totale
≤1 Gio. Réserves : RAM disponible ≥8 Gio, système ≥2 Gio, support QA ≥20 Gio.
Mesures CPU/RSS/disques et arrêt de la seule cohorte possédée sur dépassement.
Une deadline ou un fichier manquant est un échec borné, pas un candidat qualifié.
Le cache images n'est pas une limite RSS. Aucun support GPU de cette voie
Tesseract n'a été établi ; conserver le moteur CPU retenu.

**Critères préalables du pilote, distincts de la DoD :** comparer les mêmes
400 variantes d'évaluation, OEM 1/PSM 13, à la baseline best/fra flottante.
CER micro littéral ≤2 % ; précision et rappel ≥95 % pour chaque signe,
séparément à 28 et 36 pixels. Sur les 160 variantes sans ces signes,
CER micro candidat ≤CER baseline +0,002 absolu. Alignement Levenshtein en
points de code, espaces inclus, sans normalisation ou réparation ; égalités
résolues diagonal/suppression/insertion. Retirer seulement les séparateurs
terminaux propres à la CLI : au plus deux LF (ligne/paragraphe) et une
éventuelle FF finale ; tout LF interne ou supplémentaire reste un refus,
CR et espaces conservés. Les sorties brutes sont gardées. Les sorties vides et erreurs restent dans les
dénominateurs. Détails par famille, taille et confusion conservés.

**Conséquences et reprise :** les phases échouées, logs et checkpoints restent
séparés ; aucun relancement sur un préfixe existant. Une réussite n'établit
ni P02 au PSM produit, ni extraction publiée, confiance, Windows, CPU 16 Go ou
DoD. Toute adoption demande sa qualification d'ingestion distincte et une
identité versionnée. Le retour au modèle actuel ne nécessite aucune mutation
pendant ce pilote puisqu'il reste inchangé.

### Admission du passage unique — 5 octobre, 23:34 UTC

**Statut :** décision technique ROOT acquise pour une exécution isolée ;
aucun résultat d'apprentissage ni adoption acquis.

Le défaut observé « ± » lu « + » altère les valeurs scientifiques. Les
alternatives légères examinées ne le corrigent pas ; le dernier contrôle
best/Latin est négatif. Le correctif préparatoire a été relu indépendamment
et son témoin PNG/GT réel est conforme. Retenir un passage du pilote déjà
préparé plutôt que concevoir une autre campagne. Les 1 000 groupes / 2 000
variantes restent un choix local gelé, sans preuve de nécessité ou d'optimalité.

Avis indépendant de proportionnalité favorable et
`GO_ADMISSION_CONDITIONNELLE_W035_PILOT_ONLY` acceptés ROOT. Préflight frais
à 23:30:09 UTC conforme : 26 dépendances directes, six sorties absentes,
réserves suffisantes, aucune cohorte lourde observée ; acquisition puis
libération du verrou inchangé. Le parent doit le reprendre atomiquement
avant tout lancement natif. Détail : [journal](journal/2026-10-05.md#r23-ocr-03--admission-du-passage-unique-corrigé).

Une seule exécution dans `r23-render-lanes-20261005-Ij6DSn`, avec le parent,
le raccord, les entrées et les empreintes relus. Budgets 900/1 800/900 s,
réserves, séparation des jeux, 81 contrôles, seuils et checkpoint terminal
ci-dessus inchangés. Un refus ou une deadline ferme l'essai sans relance
automatique. Aucune mutation du modèle nominal, aucun apprentissage sur
DEV/final ou le corpus privé. Une réussite ne fournit qu'un candidat ;
la fidélité dans l'ingestion réelle doit être vérifiée avant toute adoption.
Cette admission remplace l'état « non admis » du relevé de 23:13, pas les
échecs historiques ni les qualifications encore ouvertes.

**Résultat et correction nécessaire, relevé de 23:56 UTC :** l'unique passage
est fermé en échec à 23:49:24. La préparation est aboutie, pas l'apprentissage
des signes ; aucun export, évaluation ou adoption. Deux défauts du pilote
sont établis contre la source officielle 5.4 et les pièces fermées :

- `--reset_learning_rate true` laisse `true` comme argument non-option,
  ce qui interrompt le parsing avant les réglages suivants. Le même défaut
  existe dans la commande d'export non exécutée avec `--stop_training true`.
- La liste d'apprentissage suit les blocs de familles : les 100 premiers
  exemples sont en français sans les signes nouveaux. Le moteur termine
  après ce bloc à BCER TRAIN nul ; corriger uniquement les booléens ne suffit
  pas. Le premier `·` est même hors des 500 premiers exemples dans cet ordre.

| Réglage | Demandé par le pilote | Effectif dans ce passage |
|---|---:|---:|
| Taux d'apprentissage | 0,0001 | 0,001, défaut natif confirmé par le log |
| Cible d'erreur TRAIN | 0 | 0,01, défaut après interruption du parseur |
| Cache images, Mio | 64 | 6 000, défaut ; pas une consommation observée |

Correction source/tests nécessaire : booléens en un argument `=true` ou
`=false` pour l'apprentissage et l'export ; vue d'apprentissage intercalant
déterministement les cinq familles, paires 28/36 et membres train/évaluation
inchangés. Le manifeste canonique reste conservé ; la garde de liste doit
vérifier la nouvelle vue explicite, pas être supprimée. Garder critères,
budgets et contrôle de progression positive. Aucun volume supplémentaire
ni nouvelle campagne justifiés. Une nouvelle exécution nécessite sa propre
admission, pas une relance sur cet échec. Sources et limites :
[S09, diagnostic CLI et ordre](SOURCES.md#diagnostic-cli-et-ordre-des-exemples--5-octobre-2355-utc).

### Réutilisation de la préparation complète — 6 octobre, 00:46 UTC

**Statut :** admissions techniques ROOT distinctes ; résultats G/G2 clos
ci-dessous, aucune adoption.

Réutiliser les entrées complètes de L en lecture seule évite une nouvelle
génération des 2 000 exemples. Leur admission contrôle provenance, octets,
sémantiques et listes ; l'échec historique et son checkpoint restent exclus
de toute reprise. Le train continue le réseau officiel épinglé, avec le
proto étendu comme `traineddata` et la vue interlacée corrigée.

Bundle G `r23-prepared-reuse-20261006-7d9mEw`, reçu fermé SHA-256
`4bb527b9054b57c83a7870d24cec744d1cd5efe662d2c63535fd84b39cc70f07` ;
25 tests PASS, Ruff/mypy conformes. Revue finale non-auteur
`GO_SOURCE_PREPARED_REUSE_ONLY` acceptée ROOT. Préflight frais `04a808`
conforme à 00:46:14 UTC : pins, six sorties absentes, ressources et verrou.

Admettre une seule invocation de `root-source/run_pilot_latched.py`,
avec les chemins et pins exacts du reçu. Le parent conserve verrou,
supervision, stages 900/1800/900 s et réserves ; writers limités à G.
Pas de régénération, de réduction des critères, d'adoption nominale ou
de relance automatique. [Exécution et résultat](journal/2026-10-06.md#r23-ocr-03--réutilisation-de-la-préparation-complète).

**Résultat G :** parent refusé avant enfant à 00:47:10 UTC, deux liens
temporaires pytest présents dans sa cible de scan. Aucun apprentissage.
Préparer une QA native neuve sans fixtures de tests, sans supprimer les
preuves G ni changer les protections ; son raccord seul devra être relu.
Une nouvelle exécution exigera une admission ROOT distincte.

**Admission G2 — 00:53 UTC :** QA native neuve
`r23-prepared-reuse-clean-20261006-Gl8aYc`, sans fixtures ; sept pièces
strictement dérivées de G par les seuls littéraux de racine et pins.
Avis indépendant `GO_SOURCE_CLEAN_REUSE_ONLY` accepté, scanner original
conforme et préflight ROOT `a6f53c` frais conforme. Admettre une invocation
du parent exact du reçu `b49409bf…`, sans modifier scanner, critères,
budgets ou supervision. Cette admission ne reprend pas celle échouée de G.

**Résultat G2 — 01:00:12 UTC :** apprentissage, export et évaluation exécutés,
mais candidat refusé sur `signs_by_size` ; aucun signe reconnu dans les
évaluations, malgré le CER global conforme. Conserver ce résultat négatif
et le modèle nominal. Aucune adoption ou relance déduite des commandes
EXIT0 ; prochain travail limité au diagnostic des deux classes.

### Diagnostic sur deux lignes — 6 octobre 2026

**Statut :** admission ROOT du 6 octobre, 01:22 UTC, limitée au diagnostic,
après avis `GO_SOURCE_TWO_HELDOUT_DIAGNOSTIC_ONLY` et préflight `22a49d`.
Gel de l'appel `6d926aa…`, une seule invocation ; sans adoption ou relance.

Le pilote G2 échoue sur les signes, bien présents dans son alphabet.
Retenir une seule invocation de `lstmeval` déjà qualifié, sur les variantes
heldout 28/36 du groupe `55cd59cb…`, candidat G2 inchangé. Ce chemin sans
dictionnaire permet de tester une explication, pas de qualifier la qualité
sur deux lignes. [Contrat officiel](SOURCES.md#diagnostic-des-signes-sans-dictionnaire--6-octobre-2026).

Cible neuve `r23-signs-witness-20261006-3gK327`, écriture limitée aux preuves
du témoin ; listes canoniques et entrées conservées. Superviseur existant
inchangé, verrou lourd, commande 10 s/global 15 s, RSS 2 Gio, QA 64 Mio,
réserves RAM/système/QA 8/2/20 Gio. Deux paires Truth/OCR strictes requises,
sans erreur de décodage/encodage ; EXIT0 seul ne suffit pas. Aucun train,
génération, téléchargement, installation, test frontend ou retry automatique.
[Admission et résultat](journal/2026-10-06.md#r23-ocr-03--diagnostic-minimal-des-signes).

**Résultat à 01:22:58 UTC :** une commande EXIT0, deux paires exactes,
signes toujours substitués sans dictionnaire. Le témoin est conforme,
pas le modèle OCR. Les dictionnaires ne suffisent pas à expliquer ces
deux échecs ; apprentissage insuffisant plausible, correction non démontrée.
Conserver le candidat refusé et les données existantes, sans adoption,
augmentation du corpus ou relance automatique. Le prochain réglage devra
être justifié et relu avant une admission native distincte.

### Essai du taux mainteneur — 6 octobre 2026

**Statut :** gel source/tests relu indépendamment et accepté ROOT le
6 octobre à 01:50 UTC ; admission distincte d'une seule invocation dans S.
Aucun résultat ou modèle adopté à cette admission.

Après le diagnostic sans dictionnaire, tester uniquement le taux 0,001
au lieu de 0,0001, avec reset effectif après remap et préfixe neuf.
Conserver 500 itérations, données, splits, caches et critères ; pas de
corpus supplémentaire ou de nouveau flag `net_mode`.
[Contrat de la version exécutée](SOURCES.md#taux-réinitialisé-après-remap--6-octobre-2026).

Évaluer d'abord au plus cinq groupes heldout « signes » aux deux tailles,
déterminés par l'ordre du manifeste gelé. Pour une classe/taille,
80 occurrences attendues et cinq faux négatifs certains donnent un rappel
maximal de 75/80 = 93,75 %, inférieur au seuil fixé. Ce refus unilatéral
évite une suite déjà vouée à échouer ; quatre faux négatifs ne permettent
aucun PASS. Les sorties techniquement invalides doivent être distinguées.
Sinon continuer sur les 400 variantes, en réutilisant les résultats du
précontrôle, puis vérifier tous les critères d'origine sans les réduire.

QA source/native neuve `r23-rate-probe-20261006-p2hE1f`, tests dans la cible
séparée `r23-rate-probe-tests-20261006-R55fce`. Ni génération, checkpoint
échoué repris, installation ou recette applicative inchangée. Réutilisation
des 400 sorties baseline historiques différée : ses nouvelles frontières
de provenance et de chemins ne font pas partie de ce correctif.
Le candidat est évalué avant la baseline ; un refus anticipé n'exécute donc
aucune commande baseline. Gel, contrôles et avis `GO_SOURCE_RATE_PROBE_ONLY`
acquis ; invocation unique de la commande du reçu admise ROOT dans les
budgets existants, sans retry ou adoption automatique.
[Admission et résultats](journal/2026-10-06.md#r23-ocr-03--taux-mainteneur-et-refus-anticipé).

**Résultat à 01:57:09 UTC :** `PASS_PILOT_ONLY`, les quatre gates d'origine
satisfaites sur 400 variantes par bras. Ce taux est retenu pour le candidat
isolé ; aucune itération ou donnée supplémentaire justifiée par le pilote.
Adoption toujours non autorisée à ce stade : vérifier la fidélité dans
l'ingestion PDF réelle. Relecture terminale `GO_NATIVE_PILOT_ONLY` acquise :
scores recalculés, arrêt et ressources corroborés, deux omissions conservées.

### Témoin P02 du candidat — 6 octobre, 02:19 UTC

**Statut :** source/tests relus, invocation unique fermée en refus à 02:20:56 UTC ;
pas d'adoption. Admission historique conservée, aucune relance automatique.

Vérifier les deux pages du P02 synthétique DEV gelé avec le candidat validé,
les autres langues nominales copiées dans une QA neuve et le profil P03
inchangé sauf `tessdata_dir`. Conserver les oracles scientifiques, tables,
couverture et provenance ; ne pas démarrer app, index ou LLM. Supervisor
et interruption qualifiés réutilisés sans nouvelle architecture de recette.
Le worker termine mais le contrôle est refusé : `ready_partial`, signes
scientifiques substitués et références altérées ; tableau exact insuffisant.
Conserver le candidat en QA et le modèle nominal inchangé. Le pilote de
lignes ne vaut pas qualification PDF ; diagnostic sur les sorties existantes
avant toute correction ciblée, sans corpus accru ni nouveaux seuils.
[Admission et résultats](journal/2026-10-06.md#r23-ocr-01--p02-avec-le-candidat-isolé).

### Discriminant de langue P02 — 6 octobre, 02:35 UTC

**Statut :** invocation unique fermée en refus à 02:37:18 UTC et relue ;
profil bilingue conservé, aucune adoption ni relance automatique.

L'écart `fra` du pilote / `fra+eng` en ingestion motive un seul essai,
pas une grille de paramètres. Réutiliser le témoin P02 gelé dans une QA
neuve, avec seulement le dossier tessdata isolé et les langues `[fra]`.
Même PDF, candidat, moteur, seuils et oracles ; supervision et fermeture
conservées. Quatre tests du seul raccord et relecture indépendants conformes,
préflight frais accepté ; admission ROOT distincte du reçu `00de8049…`.
Aucun apprentissage ni changement nominal. Même un PASS ne qualifiera
pas le profil bilingue ; conclure à partir des sorties réelles avant toute
correction. L'essai rétablit les deux signes mais conserve quatre références
erronées et dégrade les trois références du tableau ; douze régions faibles,
un seul fait complet exact. Le passage global à `fra` seul est donc écarté.
Les langues affectent les signes ; la cause des défauts restants n'est pas
établie. Aucun réglage supplémentaire ou apprentissage automatique admis.
[Admission et résultats](journal/2026-10-06.md#discriminant-de-langue-p02--préparation-distincte).

### Correction CLI et ordre — 6 octobre, 00:17 UTC

**Statut :** correctif source/tests relu indépendamment et accepté ROOT ;
aucune nouvelle admission d'apprentissage ni adoption.

Le gel privé `r23-cli-order-20261006-JFH9VG` corrige les deux défauts
prouvés, avec inversion exacte vers le driver précédent. Les listes
canoniques restent contrôlées avant une vue dérivée, publiée par le writer
exclusif existant. Gardes, membres, splits, seuils et budgets inchangés.
34 tests purs PASS ; avis non-auteur `GO_SOURCE_CLI_ORDER_ONLY` accepté.
Le contrôle ROOT des métadonnées réelles confirme la compatibilité de la vue,
pas un apprentissage ou une qualité OCR. [Preuves](journal/2026-10-06.md#r23-ocr-03--correctif-cli-et-ordre-des-exemples).

Admission distincte ROOT : un témoin du parseur natif, sans poids ni image,
avec les anciens/nouveaux arguments train/export. `model_output` vide
imposé avant toute sortie possible, aide finale ; cinq secondes maximum
par commande, verrou lourd exclusif existant. Dans le code officiel 5.4,
l'aide termine avant le traitement des modèles ; un parsing interrompu
refuse la sortie vide avant la première écriture. La relecture non-auteur
confirme cette borne. Ce contrôle ne remplace pas le pilote, ne crée pas
de candidat et n'autorise pas sa relance.

**Résultat :** `e6b57e EXIT0`, 0,032 s de phase sous verrou : deux anciens
argv refusés avant écriture ; deux nouveaux argv atteignent l'aide et
affichent les paramètres corrigés. Pins et verrou inchangés. Aucun poids
chargé ni apprentissage ; contrôle CLI uniquement. Détails au journal.

### Correction préparatoire du rendu — choix du 5 octobre, 19:48 UTC

**Statut :** réalisation source/tests autorisée ; exécution conditionnée à
la revue indépendante et au préflight ROOT. Aucun gain ou modèle adopté.

Le diagnostic fermé montre des attentes de synchronisation dans sa fenêtre
de publication. L'analyse des reçus du pilote interrompu confirme que les
images et leur manifeste précèdent tous les BOX ; elle ne mesure pas la
durée exacte du rendu initial. Ces observations motivent une correction
ciblée, sans cache de fonte ni pipeline BOX anticipé.

Préparer deux threads de rendu/publication persistants non-daemon, avec
au plus deux lignes admises non terminées. Chaque ligne conserve les
primitives, octets, fonte, axes, erreurs et barrières existants ; seul le
thread principal collecte les résultats dans l'ordre canonique. Drainer
le bloc précédent avant chacun des 40 scans initiaux. Publier les 2 000
enregistrements et leur manifeste puis joindre les deux threads avant
la première commande BOX. Le contrôleur natif reste distinct, inchangé,
et appelé une seule fois ; ses 40 contrôles plus le contrôle final restent
conservés. Arrêter les admissions au premier refus enregistré ; tout
thread actif après jointure bornée interdit la suite.

Conséquences : cible neuve, fixtures négatives séparées et anciennes
preuves immuables. Budgets 900/1800/900, données, splits, seuils et modèle
nominal inchangés. Les tests doivent exercer inversion des fins, plafond
d'admission, refus de rendu/écriture, deadline, scans et ordre manifeste/BOX.
Une réussite pure ne prouve ni les PNG réels ni le pilote complet : témoin
discriminant, revue et préflight précèdent toute nouvelle exécution.
Contrats officiels : [S09](SOURCES.md#r23ocr-s09--entrées-et-mesures-du-pilote-lstm).
Provenance et prochaine action :
[journal](journal/2026-10-05.md#r23-ocr-03--correction-du-rendu-et-de-la-publication-initiale).

**Précision du 5 octobre à 19:57 UTC :** le dispatcher en réalisation
joint ses deux threads avant de rendre les records au batch. Retenir cet
ordre plus restrictif : lignes drainées et threads terminés, manifeste
complet publié, puis BOX. Il remplace seulement l'ordre manifeste puis
jointure décrit à 19:48 ; la frontière historique manifeste avant BOX,
les writers et les budgets ne changent pas. Le contrôle de deadline reste
requis après la jointure. Choix de structure relu dans les sources en cours,
pas encore validation du gel, des tests ou d'un résultat natif.

**Témoin de fidélité du rendu — méthode du 5 octobre à 20:12 UTC :**
préparer les sources et tests d'une comparaison isolée avant tout nouveau
pilote. Dix variantes, indices de groupe 0/200/400/600/800 et tailles 28/36,
couvrent les cinq familles du générateur inchangé. Une branche exécute les
primitives originales en série ; l'autre le corps dérivé avec le contrôleur
de rendu à deux threads. Chaque branche publie dans des répertoires neufs :
vingt rendus et quarante fichiers PNG/GT attendus au total. Comparer octets
PNG, dimensions, transcriptions exactes et identités de lignes ; seuls les
chemins des branches diffèrent. Aucun cache ou normalisation du texte.

Les entrées épinglées et leurs identités sont contrôlées avant/après. La
transformation des chemins QA intervient avant compilation, notamment avant
la capture des arguments par défaut. Le parent supervisé existant est
réutilisé par dérivation minimale, sans changer ses mécanismes d'arrêt.
Budget du témoin : 60 s depuis le démarrage du parent, RSS 2 Gio, QA 32 Mio,
réserves RAM/système/support QA 8/2/20 Gio, verrou lourd existant. Fixtures
négatives séparées. Tests purs puis avis non-auteur de méthode et préflight
ROOT frais sont nécessaires avant l'unique exécution éventuelle.

Ce témoin ne lance ni BOX/LSTMF, ni OCR, apprentissage, export ou évaluation ;
il n'ouvre pas DEV/final. Il ne valide pas les 81 scans du pilote complet,
sa réussite en 900 s ou la qualité OCR. Une durée écoulée inclut les attentes
et contrôles : aucun gain global, coût CPU ou débit disque n'en est déduit.
Le nouveau pilote reste conditionné à son admission distincte.

### Portée, données et sens de l'apprentissage — précision du 5 octobre, 10:50 UTC

Le pilote cherche à vérifier une extension des sorties du réseau OCR pour
les deux signes absents de l'alphabet constaté. Il ne réentraîne pas Qwen,
ne transforme pas les PDF de l'utilisateur en données d'apprentissage et
ne remplace pas le modèle OCR utilisé par l'application.

| Opération | Ce qui change | Ce qui ne constitue pas sa preuve |
|---|---|---|
| Préparation OCR | Création d'images de lignes, de transcriptions attendues et de fichiers `.lstmf` associant image et texte UTF-8 | Le nombre de fichiers ne prouve aucune modification des poids |
| Apprentissage OCR du pilote | Continuation du réseau flottant Tesseract ; checkpoint et compteurs réels contrôlés selon les critères ci-dessus | Un proto-alphabet, une commande réussie ou un compteur hérité ne prouve pas un apprentissage effectif |
| Indexation RAG | Extraction et représentation des documents pour la recherche | Elle n'entraîne ni le réseau OCR ni Qwen |
| Génération Qwen | Production d'une réponse à partir du contexte documentaire | Ce pilote ne modifie pas les poids du modèle de génération |

Le volume ci-dessus est un choix local de couverture : les cinq familles
exercent français, incertitude avec `±`, produit avec `·`, signes combinés et
témoins sans ces signes. Il n'est ni un minimum imposé par Tesseract, ni un
volume optimal démontré. Les deux variantes de chaque groupe restent dans
le même partage : 1 600 images de train et 400 d'évaluation. Le partage est
stratifié à 80/20 : dans chacune des cinq familles, 160 textes sont réservés
à l'apprentissage et 40 à l'évaluation avant leur rendu en deux tailles.
Le même texte ne peut donc pas apparaître dans les deux jeux sous deux
tailles différentes. Ce ratio est un choix local, pas un optimum démontré.
Ce sont de petites images de lignes, pas 2 000 PDF : 1 000 textes rendus
en deux tailles donnent les 2 000 variantes attendues. Plusieurs fichiers
représentent une même variante ; ils ne sont pas autant de documents :

| Fichier par variante | Rôle dans la préparation du pilote |
|---|---|
| `.png` | Image de la ligne générale, rendue avec la fonte et les paramètres fixés |
| `.gt.txt` | Transcription UTF-8 attendue, issue du générateur et non d'un résultat OCR |
| `.box` | Annotation de la ligne produite par le helper, avant création du LSTMF |
| `.lstmf` | Échantillon image/texte préparé pour le moteur d'apprentissage ; sa présence n'est pas une mise à jour du réseau |

Les « 792 » du premier essai comptent des LSTMF partiels constatés lors
de l'arrêt ; ils ne désignent ni des PDF ajoutés, ni un objectif de volume,
ni 792 apprentissages réussis. Leur statut et les autres essais restent
dans les entrées datées du journal, pas dans un total cumulatif de progrès.
La graine, les textes et les
transcriptions sont produits par le générateur épinglé, sans lecture du
corpus privé ou des annotations DEV/final ; le journal donne son identité.

Les 1 000 textes sont uniques, mais produits à partir de cinq gabarits,
avec un vocabulaire et des valeurs limités. L'unicité ne prouve ni une
grande diversité de formulations ni la représentativité de documents
scientifiques. Ce jeu exerce les signes et les caractères retenus ; il
ne constitue pas un corpus métier.

Une seule fonte et deux tailles propres permettent un essai contrôlé de
faisabilité, mais n'établissent pas la généralisation aux scans. Bruit,
flou, inclinaison, compression, autres fontes et mises en page ne sont pas
couverts par cette évaluation de lignes. Un bon score sur ce jeu ne vaut
donc pas qualité sur les documents réels. Avant toute adoption : reprise
de l'extraction PDF réelle, contrôle de fidélité littérale des signes,
unités et cellules, des régions non résolues et de la non-régression,
puis qualifications de plateforme prévues au plan. Ne pas réutiliser
DEV/final pour apprendre ou changer les critères à la suite du résultat.

La voie d'apprentissage Tesseract retenue ne prend pas en charge le GPU ;
la génération Qwen/Ollama dispose de son mécanisme GPU distinct. Changer
de moteur pour entraîner sur GPU ne serait pas une accélération
transparente du même protocole. La préparation des fichiers et ses accès
disque sont également distincts du calcul des mises à jour du réseau.
Contrats et réserves documentaires : [R23OCR-S09](SOURCES.md#r23ocr-s09--entrées-et-mesures-du-pilote-lstm).
L'utilisateur a confirmé la poursuite du pilote prévu après ces questions ;
volumes, budgets, séparation et critères restent inchangés. Cette précision
ne constitue ni résultat d'apprentissage ni décision d'adoption.

**Précisions du 5 octobre à 03:37 UTC, avant reprise :** les deux refus natifs
ont exposé des erreurs d'interprétation des contrôles source-only, pas un
résultat d'apprentissage. Les valeurs Fixed de fonte et les entiers retournés
par Pillow doivent être distingués ; les coordonnées normales restent 400/100.
Un message de casse manquante ne peut être admis qu'au `build-proto`, pour une
paire ancienne prouvée absente de la baseline et à `other_case` propre,
avec propriétés inchangées dans le proto. Aucun diagnostic inconnu, ajout
d'alphabet ou défaut de lexique n'est toléré. Sources : [S09](SOURCES.md#r23ocr-s09--entrées-et-mesures-du-pilote-lstm).
Une décroissance des compteurs ou un retour automatique à un ancien réseau
« best » pendant le futur pilote empêche la qualification de sa sortie ;
ce n'est pas une autre règle de sélection. Les traces restent conservées.

**Précision du 5 octobre à 04:16 UTC, avant toute préparation des lignes :**
le compteur `learning_iteration` doit être positif pour déclarer ce pilote
d'apprentissage exécuté. Dans la source 5.4, il ne progresse que si
`ET_DELTA > 0` ; `training_iteration` progresse aussi sur les lignes parfaites.
Un arrêt normal avec zéro `learning_iteration` reste une trace valide, mais
ne qualifie pas un apprentissage des signes. Aucun allongement automatique,
reprise, changement du plafond ou des seuils OCR pour le faire passer.
Cette condition d'exécution est fixée avant dataset et calcul ; ce n'est
pas un réglage sur leur résultat.

**Précision du 5 octobre à 05:38 UTC, après le refus de préparation :**
la deadline de 900 secondes a arrêté le premier pilote avant le train.
Les 792 LSTMF partiels et leurs preuves restent conservés, non admissibles.
Choix de diagnostic acquis : comparer, sur la QA neuve
`r23-ocr03-io-20261005-7rVw1X`, les mêmes PNG/GT rendus une fois à deux voies
d'écriture. Échantillon : 32 groupes généraux, 6/6/6/7/7 par famille et deux
tailles, sans donnée DEV/finale ; ce n'est pas un dataset réduit du pilote.
Une voie synchronise immédiatement chaque fichier ; l'autre garde les
descripteurs écrivains ouverts jusqu'à une barrière qui synchronise chaque
fichier, puis les répertoires. La réussite est publiée seulement après
vérification des identités et de tous les contenus. Rendu, écriture,
synchronisation et parcours de supervision sont mesurés séparément.

Ce diagnostic indépendant est borné à 180 secondes, RSS cohorte 512 Mio,
QA totale 32 Mio et réserves 8/2/20 Gio, sous le verrou lourd et l'arrêt
possédé existants. Protocole neuf, tests purs et relecture non-auteur requis
avant l'exécution ROOT ; statut attendu `PASS_IO_DIAGNOSTIC_ONLY`, aucune
commande Tesseract, aucun apprentissage ou adoption. Les sources officielles
sont consignées dans [S09](SOURCES.md#r23ocr-s09--entrées-et-mesures-du-pilote-lstm).
L'effet du regroupement reste une hypothèse. Les données, itérations,
seuils et budgets 900/1800/900 du pilote ne changent pas ; les logs/reçus
natifs gardent leur fermeture actuelle. Une correction éventuelle devra
être mesurée, gelée et relue sur cible neuve, sans reprise automatique.

**Précision du 5 octobre à 06:24 UTC :** le diagnostic réel se termine,
avec barrières et contenus conformes, mais ne confirme pas l'accélération
par regroupement. Ce regroupement n'est pas adopté dans le pilote.
La prochaine investigation porte sur les coûts de supervision et de
clôture de la préparation ; aucune modification de protocole, des données
ou des budgets n'est acquise. [Mesures et limites](journal/2026-10-05.md#diagnostic-io-natif-terminé-relevé-0624-utc).

**Précision du 5 octobre à 09:23 UTC, avant benchmark :** nouvelle cible
privée `r23-ocr03-prep-20261005-PmS30t`, sources et rapport seuls modifiables.
Comparer trois paires de scans, ordre alterné, sur les seules métadonnées
de l'ancien arbre de préparation arrêté. Conserver deux comptes distincts :
taille logique des fichiers réguliers ; compte physique conservateur de
tous les descendants, répertoires compris, hors racine : somme de
`max(st_size, st_blocks × 512)` par entrée. Racine et inventaire avant/après doivent
être identiques ; liens symboliques et erreurs ne sont pas masqués.
Plafonds diagnostiques : 180 secondes au total, 30 par parcours, 20 000
entrées, RSS 512 Mio, réserves 8/2/20 Gio. Le plafond d'entrées est propre
au benchmark, pas ajouté au pilote. Aucune lecture de contenus, commande
OCR, apprentissage ou reprise de partiel. Tests purs et avis non-auteur
requis avant une seule exécution ROOT.

La fermeture des commandes est instrumentée séparément sans déplacer sa
frontière historique, ses barrières, ses limites ou ses traitements d'erreur.
Son coût complet ne peut être connu dans le reçu dont la publication fait
partie de ce coût : conserver ces durées finales dans la clôture agrégée,
sans seconde publication par commande. Un gain sur l'arbre figé restera
une observation à cache chaud, pas une qualification de préparation native.
Une correction et un nouveau pilote exigent encore leur gel et leur revue,
avec les données, critères et budgets 900/1800/900 inchangés.

**Précision du 5 octobre à 09:59 UTC, après comparaison :** conserver le
refus mémoire V1 et sa source. La V2 distingue le pic `getrusage` historique
des relevés `VmHWM`/`VmRSS` de l'image courante ; même plafond 512 Mio,
sans mesure continue exacte ni isolation mémoire revendiquée. Les champs
absents ou incohérents restent des refus, jamais une valeur zéro admise.
Contrats et limites : [S09](SOURCES.md#r23ocr-s09--entrées-et-mesures-du-pilote-lstm).

Le benchmark V2 fermé confirme un gain sur les parcours de métadonnées,
pas sur la préparation native complète. Choix de réalisation : préparer
le raccordement du scanner mesuré à une cible de pilote neuve, avec
instrumentation de clôture. Garder les entrées admises de l'ancienne QA
en lecture seule, dans un périmètre explicite distinct des sorties neuves ;
ne reprendre aucune donnée partielle. Les 81 appels de budget du batch,
comptes logiques/physiques et délais absolus restent ceux du protocole.
Le plafond diagnostique de 20 000 entrées n'est pas transplanté au pilote.
Toute modification de cadence reste séparée, testée et relue ; aucune
garantie de période continue n'est déduite du benchmark. Gel, preuves
pures et revue finale sont requis avant calcul ; pas de relancement acquis
par la seule création des sources. [Résultat mesuré](journal/2026-10-05.md#benchmark-scanner-v2-fermé-relevé-0959-utc).

### Diagnostic borné des coûts — décision du 5 octobre, 14:00 UTC

**Statut :** composition et tests autorisés ; exécution native conditionnée à
la revue non-auteur et aux gardes de ressources. Aucun nouveau pilote admis.

Le troisième essai s'est arrêté à la deadline de préparation avant la
clôture agrégée. Sept reçus fermés conservent des observations partielles,
mais pas `receipt_publish` ni `full_callback`. Leur échantillon ne permet
pas d'attribuer les 900 secondes à un poste de coût.

Choix : instrumenter une expérience distincte sur huit rendus neufs,
indices de groupes 0/200/600/800, tailles 28/36, sous une seule deadline
absolue de 60 secondes et le verrou lourd existant. RSS 2 Gio, QA 32 Mio,
réserves 8/2/20 Gio ; fontes, moteur, commandes, gardes et publications
inchangés. Les barrières restent celles des vrais writers : fichier seul
pour `batch.exclusive` (PNG/GT/BOX), fichier et répertoire pour les reçus
de `Callbacks.publish`. Cette distinction a été vérifiée et précisée avant
exécution à 14:16 UTC ; aucune garantie de persistance globale n'est ajoutée
au prototype. Les durées sont
écoulées, pas CPU. Le [contrat exécutable et ses preuves](journal/2026-10-05.md#r23-ocr-03--instrumentation-des-coûts-et-diagnostic-borné)
restent au journal ; source d'horloge dans [S09](SOURCES.md#r23ocr-s09--entrées-et-mesures-du-pilote-lstm).

Différence explicite avec l'instrumentation du pilote : dans cette seule
expérience, publier une observation compagnon après chaque retour de
callback pour conserver ses durées finales même si la suite échoue. Son
propre coût est mesuré séparément, dans le résultat final ; il n'est pas
présenté comme un coût historique du pilote. Aucune adoption de ce writer
ou modification de cadence dans le pilote complet.

Conséquences : pas d'extrapolation aux 2 000 variantes, de comparaison de
qualité ou de reprise des anciens partiels. Les critères W035 restent
inchangés. Une optimisation exige une hypothèse mesurée, un témoin, son
contrat et une relecture avant la prochaine préparation complète.

**Réalisation du 5 octobre, 15:09 UTC :** diagnostic exécuté une fois après
revue du protocole ; huit lignes et seize commandes réussies, EXIT0.
[Mesures et preuves](journal/2026-10-05.md#diagnostic-exécuté-une-fois-relevé-1509-utc),
avec revue native indépendante acceptée dans cette seule portée.
L'investigation suivante cible le coût
observé de fermeture des journaux, sans réduire les garanties de
publication ou transposer les durées de l'échantillon au pilote complet.
Apprentissage et adoption restent non exécutés/non autorisés par ce résultat.

## W036 Admission froide du 2B fondée sur un pilote CPU local

**Date :** 6 octobre 2026, 03:03 UTC. **Statut :** correction validée sur
Linux aarch64 ; estimation chaude provisoire, recette globale ouverte.

**Contexte :** le profil 2B héritait des 3456 Mio du 4B. Un seul passage
du module de calibration existant, 2959 tokens réels d'entrée/64 de sortie,
contexte 8192 et quatre threads, mesure une baisse maximale de mémoire
disponible de 3418,79296875 Mio. La marge restante de 37,207 Mio est
inférieure aux 129 Mio historiques retenus avant l'essai. Rapport fermé
`8dde564c…`, 349 mesures et revue indépendante concordants.

**Choix :** porter la seule estimation froide du profil 2B à 3584 Mio :
3418,793 + 129 = 3547,793, arrondi local au multiple de 128 supérieur.
La marge observée est de 165,207 Mio ; réserve 1536 inchangée, soit
5120 Mio requis à froid. Le profil 4B reste octet pour octet inchangé
à 3456 Mio. Conserver 512 Mio supplémentaires à chaud comme estimation
provisoire surveillée : les différences de 3,313/144,234 Mio depuis la
première sonde des phases chaudes ne sont pas des baselines pré-requête.

**Validation et limites :** seuil exact du gouverneur exercé sur les deux
profils réels, mémoire simulée et stockage temporaire ; 83 unités PASS,
Ruff conforme. Les trois générations natives sont CPU à 100 %, sans swap
supplémentaire, avec identités/parité de tokens vérifiées et arrêt corroboré.
Aucune réduction de réserve, seconde campagne ou qualification D07,
Windows, GPU ou qualité documentaire déduite. Le pilote ne qualifie pas
une sortie de 400 tokens ni une charge maximale. Mise à jour du dépannage
et du schéma concerné après validation ; pas de modification frontend.
[Exécution, contrôle et reprise](journal/2026-10-06.md#r23--mesure-cpu-2b-bornée-admission-du-6-octobre-à-0253-utc).

Complément du 6 octobre, 03:28 UTC : la ligne « Admission » de l'architecture
renvoie au pic du profil actif et au dépannage, plutôt que généraliser le
chiffre historique du 4B. Pas de nouveau changement de seuil ou essai natif.

## W037 Candidat éditorial 2B refusé après un témoin unique

**Date :** 6 octobre 2026, 03:28 UTC. **Statut :** candidat refusé ; code
produit antérieur conservé, qualité du modèle toujours non qualifiée.

**Contexte et choix :** deux phrases demandaient de signaler une information
non documentée sans jugement sur les sources et de rester dans la question.
Un seul chat GPU sur la question fabricant QV-01 et ses quatre preuves
historiques supprime le jugement de fiabilité, mais ajoute pression/révision
hors demande avec une citation qui ne porte pas la pression. Le critère
figé n'est pas satisfait malgré les contrôles techniques et 53 unités verts.
Retirer le seul candidat et son test de présence textuelle, préserver l'échec
et ne pas lancer une boucle de prompts. Les tests utiles de synonymie et
de frontières sont conservés ; 28 unités PASS après retrait.

**Conséquences :** ni règle lexicale d'abstention, filtre de réponse, retrait
du marquage synthétique ou extension de campagne. La consigne initiale,
les budgets, modèles et preuves restent inchangés ; pas de PASS D05/D07.
[Résultat et relecture](journal/2026-10-06.md#r23--correction-ciblée-du-jugement-2b).

## W038 Livraison locale Linux avec réserves et qualification intégrale en attente

**Date de consignation :** 2026-10-06 09:36 UTC. **Statut :** décision utilisateur
acquise ; livraison locale retenue avec réserves, qualification intégrale
V2.1 différée. Ce statut n'est pas un PASS de recette.

**Contexte :** les dernières livraisons Linux sont publiées, mais les défauts
OCR P02 et de fiabilité du 2B persistent. Windows, Linux x86-64, la cible
physique CPU/16 Go et plusieurs gates V2.1 ne sont pas qualifiés. Après la
demande de ne réaliser que le nécessaire, l'utilisateur choisit explicitement
la livraison locale Linux avec réserves et demande de consigner le report
de la qualification intégrale. [Source utilisateur et références locales](SOURCES.md#w038-s01--arbitrage-utilisateur-de-livraison).

**Choix retenu :** livrer l'état publié pour ce poste Linux aarch64/Jetson,
avec une [synthèse de portée et de réserves](reports/livraison-locale-linux-2026-10-06.md).
Conserver le choix de modèle au lancement et `qwen3.5:2b` par défaut selon
W032. La qualification intégrale est mise en attente jusqu'à demande
explicite de reprise, sans date imposée ni lancement automatique d'un lot.

**Justification :** arbitrage de livraison demandé par l'utilisateur ; ne
pas prolonger l'exécution par des campagnes optionnelles ou des contrôles
inchangés. Il ne s'agit ni de contourner un échec ni de garantir une qualité
documentaire qui n'a pas été démontrée.

**Conséquences :** les cases, seuils, FAIL/NOT_RUN/BLOCKED et preuves de la
DoD restent conservés. Aucune conformité V2.1 globale, certification métier,
qualification Windows/x86-64/16 Go, purge physique ou correction OCR/2B
n'est acquise par ce choix. Les données OCR et assertions des réponses
doivent être vérifiées dans les PDF sources avant exploitation métier.
R19 reste en pause ; ni corpus, index, modèle, code ni profil ne sont modifiés.

**Historique et reprise :** W038 tranche l'arbitrage R24-EMB-01, sans annuler
les cibles W001/W018 ni les exigences initiales. Les travaux intégraux
restent inscrits, non réalisés lorsqu'ils ne l'étaient pas. À la reprise,
choisir le lot nécessaire, contrôler son matériel, ses données et ses
autorisations ; garder l'autorisation distincte requise pour toute purge.
Le [plan](PLAN.md#périmètre-courant--décision-w038-du-6-octobre-2026)
porte les actions, le journal leurs vérifications.

## W039 Plafonds de réponse et avertissement de longueur

**Date :** 6 octobre 2026, 13:05 UTC, ajustement final à 13:20 UTC.
**Statut :** correctif ciblé validé localement avec réserve de fiabilité 2B,
revue finale favorable acceptée ; qualification intégrale en attente selon W038.

**Contexte :** l'utilisateur rencontre rapidement une réponse coupée, avec
deux messages pour la même limite. Le code transmet les plafonds 384/768
des profils à `num_predict` ; le backend conserve `done_reason=length`
comme `length_limited`, et l'interface affichait cette raison puis son
avertissement `answer_length_limit`. Ce diagnostic ne lit pas les questions
ou réponses privées et ne prétend pas connaître leurs compteurs réels.

**Choix :** plafonds 768 tokens factuels, 1 536 pour les autres modes, dans
les profils 2B/4B et leurs copies. Réserver 1 536 via `num_predict`, conserver
le contexte 8 192 et la marge 256 ; l'entrée maximale devient 6 400.
Ramener le maximum de preuves et les budgets analyse/comparaison de
5 120 à 4 864 : 4 864 + 512 + 1 024 + 1 536 + 256 = 8 192. Budgets
factuel/ordinaire de preuves inchangés. Cette correction de cohérence
répond au refus du contrôle documentaire après la première hausse.
Conserver les contrôles du prompt sérialisé, de couverture et le refus
de dépassement observé par Ollama. Dédupliquer seulement l'affichage de la limite de génération,
sans supprimer les autres avertissements ou modifier les événements SSE.
L'aide oriente vers une réponse plus concise ou un point précis ; aucune
continuation exacte ou automatique n'est annoncée.

**Justification et sources :** changement minimal demandé, pas de nouveau
modèle ni d'apprentissage. Le plafond Ollama est un nombre de tokens, pas
un délai ; le GPU ne le relève pas. [Sources et contrat de version](SOURCES.md#w039-s01--plafond-ollama-et-correctif-autorisé).

**Conséquences et limites :** génération potentiellement plus longue et
moins de place réservée à l'entrée, dont 256 tokens de moins au plafond
de preuves analyse/comparaison. Les fragments nécessaires restent
contrôlés après assemblage. Davantage de tokens ne garantit ni la fin de
toute réponse ni sa fiabilité documentaire ; réserves 2B/OCR et cases DoD
inchangées. R19 et qualification intégrale restent en pause.

**Validation et retour arrière :** [R25-LEN-01](PLAN.md#périmètre-courant--décision-w038-du-6-octobre-2026)
porte les contrôles ciblés et le journal leurs résultats. Unités, lint,
types, build et contrôle UI PASS. Les essais natifs prouvent les budgets
transmis ; échec de citation factuelle conservé, question ordinaire PASS.
Ils ne démontrent pas la complétude d'une longue réponse. Revue indépendante
`GO_FINAL_R25_LEN_LOCAL_WITH_2B_RESERVE` acceptée à 13:27 UTC. Retour arrière :
rétablir les budgets de sortie et de preuves précédents dans les quatre profils, reconstruire
l'export de l'interface à la révision précédente, puis arrêter/démarrer ;
aucune migration ou réindexation des données n'est nécessaire.


## W040 Reprise R26 : réserves Linux et distribution interne Linux

**Date :** 6 octobre 2026, demande reçue vers 17:48 UTC, arbitrages de
19:20 à 19:50 UTC. **Statut :** décisions utilisateur acquises ; réalisation
suivie par [R26](PLAN.md#r26--reprise-autorisée-du-6-octobre--réserves-linux-et-distribution-interne-linux).

**Contexte :** W038 avait retenu la livraison locale Linux avec réserves et
mis en attente la qualification intégrale. L'utilisateur autorise la reprise
de W038 uniquement pour les réserves Linux et pour une distribution interne
Linux installable et vérifiée. [Source utilisateur](SOURCES.md#r26-s01--demande-et-arbitrages-utilisateur).

**Choix retenus :**

- Périmètre R26 du plan ; Windows, chantier multiplateforme général,
  corpus privé R19, purge physique, apprentissage OCR et comparatif D10.2
  restent exclus ; la DoD globale n'est pas déclarée.
- Point à trancher (15) : la méthode Playwright 1.63 avec Chrome Headless
  Shell et `PLAYWRIGHT_HOST_PLATFORM_OVERRIDE` est acceptée comme preuve D06
  sur ce poste Ubuntu 20.04 aarch64. La limite de plateforme (TOOL02) reste
  déclarée et ne vaut pas pour un autre système.
- Campagne 2B sur les 100 questions DEV autorisée, jugée par deux juges et un
  arbitre (assistant, sans expert métier) ; jeu final intouché.
- Arrêt coopératif de l'instance principale pendant les recettes lourdes,
  puis remise en service en fin de lot.
- D06.5 : l'utilisateur juge trop longue une mesure de trois à cinq heures ;
  la mesure est bornée à une passe automatisée d'environ une heure et sa
  portée de clôture lui sera soumise.

**Justification :** demande explicite ; réduire les réserves exécutables sur
ce poste sans campagne volumineuse, réglage sur le jeu final ni assertion
affaiblie.

**Conséquences :** les preuves R26 valent pour Linux aarch64 (Jetson AGX
Orin, Ubuntu 20.04.6). Linux x86-64, la recette D07 sur un hôte CPU de 16 Go
et Windows restent non qualifiés. W038 reste applicable hors de ce périmètre.

## W041 Admission froide du 2B relevée après un pilote exclusif aux limites W039

**Date :** 6 octobre 2026, critère figé à 20:20 UTC, mesure de 20:23 à 20:38
UTC. **Statut :** acquise pour le profil 2B livré ; prolonge W036 sans la
remplacer pour ses mesures historiques. Aucune case D07 n'est cochée.

**Contexte :** W036 avait porté l'estimation froide du 2B à 3 584 Mio sur un
pilote CPU de 2 959 tokens d'entrée et 64 de sortie, et laissé provisoire
l'estimation chaude de 512 Mio. W039 a ensuite porté l'entrée maximale à
6 400 tokens et la sortie à 768/1 536. L'outil de calibration mesure
désormais la mémoire juste avant chaque requête (R26-ADM-01). Un premier
pilote, non exclusif, a été écarté : un `mypy` lancé hors du verrou tombait
dans la fenêtre des pics.

**Mesure retenue :** pilote CPU exclusif sur le Jetson (`MODE_30W`, huit
cœurs, 61 Gio), profil 2B livré, qwen3.5:2b Q8_0 sur CPU, entrées de 6 319
tokens, trois contenus chauds neufs et une sortie de 768 tokens.
Pic froid retenu 3 723,50 Mio (baisse depuis la base du pilote ; 3 674,39
depuis la mesure préalable de l'essai), pic chaud 263,64 Mio, plateau d'USS
1,52 Mio, aucun swap, 768 tokens réellement produits par l'essai long.
[Journal](journal/2026-10-06.md#r26-adm-01--pilote-cpu-exclusif-et-bornes-dadmission).

**Choix :** règle de W036 inchangée (pic + 129 Mio arrondi au multiple de 128
supérieur, borne relevée et jamais baissée) : estimation froide du 2B portée
de 3 584 à 3 968 Mio, soit 5 504 Mio requis à froid avec la réserve de
1 536 ; estimation chaude de 512 Mio confirmée pour l'enveloppe mesurée.
Profil 4B inchangé.

**Justification :** le pic froid contredit la borne précédente aux limites
réelles du profil ; la borne chaude tient avec une marge de 248 Mio.

**Conséquences :** admission plus stricte de 384 Mio pour la première
génération du 2B ; un poste juste au-dessus de l'ancien seuil attendra ou
refusera. Portée : Linux aarch64, CPU, ce Jetson ; ni GPU, ni hôte de 16 Go,
ni Windows. **Retour arrière :** rétablir 3 584 dans `config/local16.yaml`,
sa copie et le test de seuil, si une mesure exclusive ultérieure, plus
représentative de la cible, le justifie.

## W042 Provenance OCR et contrôles de réponse en signaux

**Date :** 6 octobre 2026, 18:15–20:45 UTC. **Statut :** implémenté et revu
indépendamment (accord pour commit, corrections mineures demandées) ;
parcours natif dans la campagne R26-2B-01 et les E2E R26-UI-01.

**Contexte :** l'OCR livré lit `+` pour `±`, `N-m` pour `N·m` et `DA-PO2`
pour `DA-P02` sans alerte de faible confiance ; l'alphabet installé ne
contient ni `±` ni `·`, et toutes les variantes sans apprentissage ont été
refusées (R23-OCR-01/03). Les sources et citations ne portaient pas la
méthode d'extraction. En 2B, une réponse sans citation entre crochets était
acceptée sans avertissement, et une valeur citée n'était pas rapprochée de
la source citée. W037 refuse tout filtre de réponse.

**Choix :** porter la méthode d'extraction de chaque bloc jusqu'aux sources,
citations et recherche (`extraction_methods`, `unknown` à défaut, jamais
`native`) ; avertir par document (`ocr_evidence`) quand un passage transmis
au modèle vient de l'OCR ; reformuler `partial_extraction` ; ajouter quatre
contrôles déterministes en fin de réponse, dans `done` seulement :
`answer_without_valid_citation`, `source_id_mentioned_without_citation`,
`cited_value_not_in_cited_sources` et `value_not_in_context`. Aucun texte,
citation ni prompt n'est modifié ; le parseur strict `[S001]` est conservé.
L'interface affiche un badge « Lu par OCR », « En partie lu par OCR » ou
« Méthode d'extraction inconnue » et regroupe ces avis.

**Justification :** sans apprentissage, la seule correction honnête de la
cause « valeur erronée présentée comme fiable » est de signaler l'origine et
les incohérences là où l'utilisateur emploie la valeur ; un filtre ou une
normalisation reviendrait aux pistes refusées.

**Conséquences :** contrat additif ; tout document scanné reçoit un
avertissement ; faux positifs connus sur les valeurs calculées justes,
mesurés sur le jeu DEV (3 sur 123 assertions soutenues portant un nombre
dans la grille 4B) et listés dans l'API. La réserve OCR P02 et la réserve de
fiabilité 2B restent ouvertes : ces signaux ne corrigent ni le texte OCR ni
le modèle. **Retour arrière :** retirer les avertissements et champs ajoutés,
le contrat restant compatible pour les clients qui les ignorent.

## W043 Identité d'embedding : mode dégradé signalé

**Date :** 6 octobre 2026, 19:55–20:40 UTC. **Statut :** implémenté, sonde
native PASS sur instance isolée, revu indépendamment (accord pour commit,
corrections mineures demandées). D03.8 reste NOT_RUN pour un vrai
changement de modèle.

**Contexte :** la sonde R26-IDX-01 a confirmé trois défauts. Après un
changement d'identité d'embedding et une réindexation partielle, la
disponibilité répondait « present » alors que deux documents sur trois
n'avaient plus d'index dense, sans avertissement, ce qu'interdit
IMPLEMENTATION.md (fausse recherche globale) ; le nettoyage laissait les
points des générations remplacées dans l'ancienne collection ; au retour à
l'identité initiale, la branche dense restait vide sans signal.

**Choix :** sans migration SQLite, relever au démarrage puis à chaque
consultation les générations actives sans point dans la collection de
l'identité courante ; émettre `dense_identity_mismatch` dans la recherche et
les questions ; exposer `dense_index` (`complete`,
`dense_migration_incomplete`, `unverifiable`, `not_applicable`) et
`documents_to_reindex` dans `/readiness`, qui reste en 200 ; supprimer une
génération remplacée dans toutes les collections du projet, et seulement
celles-ci.

**Justification :** la branche lexicale reste valide pendant une
réindexation et le démarrage ne doit pas être bloqué ; l'utilisateur doit
savoir quels documents réindexer. Une bascule contrôlée complète (nouvelle
collection préparée pendant que l'ancienne sert) reste une évolution plus
large, non engagée.

**Conséquences :** contrat additif ; les points laissés par des nettoyages
antérieurs au correctif ne sont pas repris ; une collection courante absente
garde le refus explicite existant. **Retour arrière :** retirer
l'avertissement et les champs ajoutés ; le nettoyage reviendrait à la seule
collection courante.

## W044 PDF.js chargé hors bundle et export contrôlé

**Date :** 6 octobre 2026, 18:20–22:30 UTC. **Statut :** implémenté, build et
E2E sur instance isolée PASS, revu indépendamment (accord pour commit).

**Contexte :** l'export de l'interface embarquait le chemin réel du poste de
fabrication (`file:///media/…/pdfjs-dist/build/pdf.mjs`). Cause établie :
webpack 5.98.0, livré par Next 16.3.7, remplace `import.meta.url` par l'URL
`file:` du module au moment du build ; `pdfjs-dist` 6.3.289 l'emploie dans
sa fabrique de canvas réservée à Node. Le kit Linux refuse toute fuite de
chemin, et cette information privée n'a rien à faire dans l'interface.
[Sources WEB01 à WEB05](SOURCES.md#r26-web--chargement-de-pdfjs-hors-bundle-et-contrôle-de-lexport).

**Choix :** ne plus empaqueter PDF.js ; le navigateur charge la copie locale
`/pdfjs/pdf.min.mjs`, de la même version que le worker, par un import natif
(`webpackIgnore`), avec un seul module pour le document et la couche de
texte. Le script `build` exécute désormais `check-export-paths.mjs`, qui
échoue sur un chemin absolu du poste ; seules trois constantes amont de
PDF.js, aux fichiers et contextes exacts, sont admises.

**Alternatives écartées :** `importMeta: false` (provoque une erreur de
syntaxe dans les chunks classiques), forme objet de `importMeta` (absente de
webpack 5.98.0), `DefinePlugin` global, réécriture du code de PDF.js.

**Conséquences :** export plus léger (chunks de 1,64 à 1,19 Mo), lecteur
dépendant du fichier statique `pdf.min.mjs` servi en JavaScript (vérifié
sous Linux ; type MIME sous Windows non vérifié). Un échec de chargement
affiche « Lecteur PDF indisponible » avec l'action à mener. **Retour
arrière :** revenir à l'import empaqueté et retirer le contrôle du script
`build`, ce qui réintroduirait la fuite.

## W045 Qwen 3.5 4B par défaut, 2B conservé au lancement

**Date :** 6 octobre 2026, 23:40 UTC. **Statut :** décision utilisateur
acquise ; implémentée (R26-MOD-01) et testée en unitaire, revue avec le lot
R26-KIT-04. Remplace uniquement le défaut de W032 ; le choix au démarrage,
l'exclusivité entre modèle et profil et la conservation des profils
utilisateur restent régis par W032.

**Contexte :** la campagne DEV R26-2B-01 mesure pour le 2B une exactitude de
50/80, des citations hors crochets dans 50 réponses sur 84 et 64 assertions
soutenues sur 181 ; le 4B mesuré en J8 citait toutes ses réponses. Après
explication, l'utilisateur demande « je veux 4B par défaut » et choisit
« 4B par défaut, 2B en option », sans nouveau travail sur le 2B.
[Source utilisateur](SOURCES.md#r26-s02--arbitrages-utilisateur-sur-la-fiabilité-2b-et-d065).

**Choix :** `qwen3.5:4b` (profil `config/local16-4b.yaml`) est le défaut de
la CLI, de `rag.sh`, de `rag.ps1` et du kit Linux ; `--model qwen3.5:2b` (ou
`-Model` sous Windows) sélectionne le 2B. Tout kit Linux contient le 4B ;
`--models 4b,2b` est le défaut, un kit 4B seul est permis, un kit 2B seul
refusé. Les fichiers de profil ne changent pas de nom ni de rôle.

**Conséquences :** un profil existant n'est jamais converti : une
installation mise à jour garde son modèle principal et le rapport le
signale, avec la commande pour employer le 4B. Un clone lancé sans option
passe au 4B au démarrage suivant. Le 4B demande davantage de mémoire et de
calcul sur CPU que le 2B (W046). Windows n'est couvert que par les tests en
plateforme simulée ; rien n'y a été exécuté. Les mesures de qualité du 4B
sur le code actuel relèvent de R26-4B-01. **Retour arrière :** remettre
`config/local16.yaml` comme défaut et la règle « 2B obligatoire dans tout
kit ».

## W046 Admission du 4B relevée après un pilote exclusif aux limites W039

**Date :** 7 octobre 2026, critère figé le 6 octobre à 23:45 UTC, mesure de
22:45 à 23:31 UTC. **Statut :** acquise pour le profil 4B livré ; prolonge
W007 sans en réécrire les mesures historiques. Aucune case D07 n'est cochée.

**Contexte :** le 4B devient le modèle par défaut (W045). Ses estimations
(3 456 Mio à froid, 512 Mio à chaud) dataient de W007, avant les limites de
W039 (entrée maximale 6 400 tokens, sorties 768/1 536).

**Mesure retenue :** pilote CPU exclusif sur le Jetson (verrous lourd et GPU
tenus, aucune instance du chantier pendant la fenêtre), profil 4B livré,
`qwen3.5:4b-text` sur CPU, entrées de 6 319 tokens, trois contenus chauds
neufs et une sortie de 768 tokens. Pic froid 4 138,56 Mio (depuis la base du
pilote ; 3 830,27 depuis la mesure préalable), pic chaud 385,41 Mio, plateau
d'USS 0,22 Mio, swap consommé 260 Mio. [Journal](journal/2026-10-06.md#r26-adm-02--pilote-cpu-exclusif-du-4b-22452331-utc).

**Choix :** règle de W036 (pic + 129 Mio arrondi au multiple de 128
supérieur, borne relevée et jamais baissée) : estimation froide du 4B portée
de 3 456 à 4 352 Mio et estimation chaude de 512 à 640 Mio, dans
`config/local16-4b.yaml` et sa copie ; 5 888 Mio requis à froid avec la
réserve de 1 536. Profil 2B inchangé (W041).

**Conséquences :** admission plus stricte du 4B ; un hôte de 16 Go garde la
marge prévue mais aucune recette D07 n'en découle. Portée : CPU de ce Jetson.
**Retour arrière :** rétablir 3 456 et 512 dans le profil 4B, sa copie et le
test de seuil, si une mesure exclusive plus représentative le justifie.

## W047 Kit Linux installé en espace utilisateur, intégré au bureau par défaut

**Date :** 7 octobre 2026. **Statut :** choix techniques déduits des demandes
R26 (installation sans droit administrateur ni modification globale) et de la
demande du 7 octobre vers 00:00 UTC (« user friendly seamless avec les
composants et toute la doc ») ; implémenté (R26-KIT-01, R26-KIT-04), testé en
unitaire et relu par des relecteurs non auteurs. La recette réelle de la mise
à jour, des retours arrière et du retrait reste à faire (R26-KIT-02, phase 2).
Remplace la limite KIT16 « entrée de menu créée seulement sur demande
explicite ».

**Contexte :** la phase 1 de la recette (kit A, `78ec95c`) a installé et
utilisé le kit sans réseau, mais l'installateur exigeait deux chemins, ne
créait aucune entrée de menu et laissait l'utilisateur retrouver seul la
destination pour mettre à jour ou retirer. L'audit en quatre angles a relevé
56 constats, regroupés en 31 actions KIT4-01 à KIT4-31
(`.runtime/qa/r26-kit-ux-audit-20261007/kit-ux-spec.json`).

**Choix :**

- Format `atelier-kit-v2` : archive `<kit_id>.tar` (PAX, sans compression),
  empreinte `<kit_id>.tar.sha256` et guide `<kit_id>.LISEZMOI.md` à côté ;
  dans le kit, `kit-manifest.json`, `SHA256SUMS`, `SYMLINKS`, `EXECUTABLES`,
  `THIRD_PARTY_NOTICES.md` et `LISEZMOI.md` généré depuis le manifeste.
  Fichiers du dépôt lus au commit du kit, interface exportée accompagnée de
  sa preuve de provenance ; corpus, bases, sessions, secrets, journaux et
  preuves de qualification exclus.
- `./installer.sh` sans argument obligatoire, refusé en root. Emplacements
  par défaut `${XDG_DATA_HOME:-$HOME/.local/share}/atelier-documentaire/`
  `programme` et `donnees`, ou `--emplacement <dossier>` pour un autre
  volume. C'est une interprétation : la spécification XDG Base Directory 0.8
  ne définit aucun dossier de programmes ; uv range ses outils de la même
  façon sous `$XDG_DATA_HOME`.
- Intégration au bureau par défaut, désactivable par `--sans-menu` : entrée
  `atelier-documentaire.desktop` (`Version=1.1`, acceptée par
  `desktop-file-validate` 0.24, qui refuse 1.5), icône SVG désignée par chemin
  absolu, commande `~/.local/bin/atelier` et registre
  `${XDG_STATE_HOME:-$HOME/.local/state}/atelier-documentaire/installations.json`.
  Le PATH, `~/.profile`, `/etc`, `/usr` et `update-desktop-database` ne sont
  jamais touchés.
- Versions côte à côte sous `<programme>/<kit_id>`, désignées par le pointeur
  `installation.json` (version courante et précédente), remplacé par
  `rename(2)` une fois tous les fichiers dérivés préparés ; `repair`
  régénère le lanceur, l'entrée et la commande depuis le pointeur.
- Mise à jour : sauvegarde des données par la version en place, vérifiée
  avant toute copie. Retour arrière simple ou avec restauration de la
  sauvegarde, annoncé et confirmé avant toute action. Retrait de la version
  courante refusé tant qu'une version précédente existe ;
  `uninstall --anciennes` et `uninstall --tout` conservent toujours les
  données.
- Données conservées reprises par `install --reprendre-donnees` seulement
  si une sauvegarde existe ; sans sauvegarde, refus avec une autre racine
  proposée, car aucune version installée ne peut les sauvegarder avant une
  éventuelle évolution de format.
- Codes de sortie : 0 réussite, 1 autre erreur, 2 usage, 3 refus avant toute
  écriture, 4 contrôles système refusés, 5 échec après le début des
  écritures, 130 interruption. Messages en français, par étapes, sans durée
  promise tant qu'aucune n'est mesurée.

**Justification :** la demande de simplicité, la règle « aucune élévation »
de la charte, et les spécifications Desktop Entry et XDG Base Directory
([SOURCES R26-KIT](SOURCES.md#r26-kit--kit-hors-ligne-linux-kit01-à-kit26)).

**Conséquences :** sans `--sans-menu`, l'installateur écrit hors des deux
dossiers choisis (entrée, commande, registre) ; tout est retiré par
`uninstall --tout`. La commande `atelier` n'est trouvée que si
`~/.local/bin` figure dans le PATH, ce que l'installateur signale sans le
modifier. L'affichage de l'entrée sous GNOME 3.36 n'est pas observé. Points
non retenus, à trancher par l'utilisateur : retrait du modèle 4B source
(3,39 Go) et filtrage du groupe de développement du cache uv (99,8 Mo).
**Retour arrière :** `--sans-menu` rétablit le comportement de R26-KIT-01
(aucune écriture hors des dossiers choisis).

## W048 Modèle principal durable d'une installation Linux

**Date :** 7 octobre 2026. **Statut :** choix technique compatible avec
W045 ; implémenté (KIT4-22) et testé en unitaire ; recette réelle avec le
kit B (R26-KIT-02, phase 2).

**Contexte :** W045 interdit de convertir un profil existant ; une
installation 2B mise à jour garde donc le 2B. Sans commande dédiée,
l'utilisateur devait répéter `--modele` à chaque ouverture.

**Choix :** `atelier modele <modèle>` (ou `installer.sh modele <modèle>`)
change durablement le modèle principal, sous le verrou de l'installateur :
refus si une instance tourne avec un autre profil, sauf arrêt confirmé au
terminal ; profil dérivé s'il manque ; rubriques modèle et mémoire de
`doctor` affichées ; bascule du pointeur avec l'événement `modele` ; lanceur
et actions du menu régénérés. `update --model <modèle>` fait le même choix
pendant une mise à jour. Aucun fichier de profil n'est modifié et le modèle
doit être livré par la version installée.

**Conséquences :** le rapport de mise à jour d'une installation 2B cite la
commande pour passer au 4B. Aucune bascule automatique : l'arrêt reste une
décision de l'utilisateur. **Retour arrière :** `atelier modele` avec
l'ancien modèle, ou retrait de la commande, l'option `--modele` au
lancement restant disponible.

## W058 Identité documentaire commune et valeurs de formules dans le contexte RAG

**Date :** 11 octobre 2026 UTC. **Statut :** choix technique implémenté,
contrôlé et revu indépendamment au niveau source ; efficacité native du
nouveau kit encore à qualifier. Référence : R28-RAG-03 dans PLAN,
[rapport de preuves](reports/office-integration-2026-10-10.md#export37e-stockage-et-fabrication-suivante--11-octobre-2026).

**Contexte :** Q-MIX03 native de l’ancien PROGRAM37 possède cinq citations
résolues vers trois documents, mais sa réponse présente plusieurs extraits
du même DOCX comme des documents distincts et avance une valeur de formule
sans cache, puis la contredit. R58 confirme ces défauts ; aucun recalcul
réel n’est prouvé. En question/analysis, version_id existe déjà, mais ni
l’identité ni le nom documentaire ne sont explicités ; comparison regroupait
les extraits. Une consigne générale de non-invention était déjà présente.

**Choix :** `services/api/context.py` regroupe les extraits par document_id
et expose le nom fourni par la source dans tous les modes. Le budget compte
l’enveloppe complète avant admission et après chaque coupe, sans relever
les limites ni changer les priorités. L’instruction commune distingue les
IDs de citation des documents, interdit calcul/exécution et inférence de
valeur sans cache ; un cache présent demeure une valeur source de fraîcheur
inconnue. La représentation des messages évolue volontairement ; aucun
recalcul, exception LEN, filtre de réponse ou dépendance nouvelle ajouté.

**Justification et preuve :** identité disponible dans les sources réelles,
contrat formule/cache Microsoft déjà référencé R28-S06 et W054/W055 ;
gel `d51ebd76`, contexte `3454f1a5`, 175 cas ciblés couverts et revue R60
`c5f2dd7f`. Les trois anciennes empreintes de prompt restent des témoins
historiques indépendants ; les nouveaux messages ont leur golden strict.

**Conséquences et limites :** schéma DB, extraction, embeddings, versions,
ancrages et citations persistées inchangés ; surcoût de tokens désormais
compté dans les quotas existants. Les tests avec substitutions explicites
ne prouvent pas l’obéissance du modèle. PROGRAM37, son FAIL et sa clôture
froide partielle restent intacts ; nouveau kit, cas natifs et lecteurs
requis avant clôture C07. Réexaminer sur un défaut réellement observé,
sans changer les questions gelées ni affaiblir la DoD.

**Complément du 11 octobre, après la recette du kit `f14d87a` :** Q-MIX
compte désormais les trois documents, mais omet l'attribution de la valeur
littérale XLSX et avance un résultat numérique hypothétique malgré le cache
absent. L'avertissement additif signale cette valeur ; la réponse intégrale
reste conservée conformément à W037. La cause interne de cette réponse du
modèle n'est pas établie. R93 confirme le FAIL et la fermeture technique
partielle, avec trois autres cas non exécutés.

Un renforcement ciblé de l'instruction commune est implémenté : attribuer
les faits à chacun des documents et ne donner aucun résultat numérique,
même conditionnel, pour une formule sans cache. Son efficacité native reste
à vérifier ; aucun filtre de sortie, règle propre à une fixture, recalcul ou
relèvement de quota n'est ajouté. À la demande de l'utilisateur, les essais
fonctionnels de développement peuvent utiliser le GPU avec les mêmes
questions et critères. Ils réutilisent le dataset froid par sauvegarde et
restauration nominales, sans fabriquer un kit pour chaque essai. Le mode
réel sera observé ; ces résultats ne constituent ni une mesure CPU, ni D07,
ni une preuve de compatibilité Windows ou Linux x86-64.

La première recette GPU attribue correctement les valeurs DOCX, XLSX et
PDF et ne donne plus de résultat numérique pour la formule sans cache.
Elle reste en échec : réponse répétitive interrompue à la limite de sortie,
avec statut `length_limited`. R97 confirme ces faits et R98 la fermeture
froide partielle ; l'utilisation effective de la VRAM n'a pas été mesurée
sur ce cas interrompu. Une instruction supplémentaire limitée aux modes
`question` et `factual` demande donc une réponse brève, distincte par
document, sans synthèse répétée ni identifiants techniques. Les autres
modes conservent l'instruction commune. L'enveloppe effective est comptée
dans les budgets existants ; 101 tests affectés, lint et typage passent,
avec revue R99. L'efficacité de cette adaptation demeure à vérifier par
les cas natifs. La recette suivante réutilise directement les données
isolées froides, sans nouvel import, copie ou restauration.

La deuxième recette confirme la correction en mode question : réponse
complète, 185 tokens, trois documents et formules correctement attribués.
L'analyse demeure en échec : elle attribue au classeur une règle du
traitement et déduit d'un cache absent une formule inactive ou jamais
exécutée. R101 et R102 distinguent ces deux verdicts ; R103 confirme la
fermeture froide partielle. Le contexte associait effectivement la mention
non bornée « Formules jamais exécutées » aux extraits XLSX ; cela ne
démontre pas une cause interne unique du modèle.

Trois chaînes sont donc clarifiées : l'instruction commune et les deux
libellés de limites XLSX. Ces limites décrivent maintenant l'application,
distinctement du contenu source. Un résultat en cache indisponible ne
prouve ni inactivité ni historique de calcul ; une concordance entre
documents ne démontre pas leur indépendance. Le contrat Microsoft R28-S06
est reconsulté pour la distinction formule/cache facultatif. Les cellules,
locators, texte source, budgets et contrôles de réponse restent inchangés.
Les 111 tests affectés et le lint passent ; l'AST hors valeurs de ces trois
chaînes est identique, ce qui justifie la réutilisation du contrôle de
typage précédent sans annoncer un nouveau passage. R104 valide les sources.
La nouvelle recette native reste nécessaire avant de conclure à leur
efficacité sur le modèle.

La troisième recette détecte une régression avant la génération : le PDF
est retrouvé au rang six, puis écarté lors de la composition du contexte.
Les annotations XLSX répétées ont augmenté le coût des extraits, sans
changement des huit fragments retrouvés ni du budget de 1 536 tokens.
La garde refuse correctement la question : aucun tour enregistré, aucun
appel au modèle. La fermeture froide conserve exactement les 31 tables,
les six tours, les 40 citations et les quatre originaux ; revue R106.

Les deux annotations par extrait sont donc raccourcies ; les explications
communes restent dans SYSTEM. Le rejeu des huit fragments capturés avec
le tokenizer Qwen réel et les jointures SQLite en lecture seule reproduit
exactement l'ancien contexte, puis conserve PDF, DOCX et XLSX à 1 524 tokens
sur le même budget de 1 536. Ce résultat est obtenu avec la source appliquée
`2e75e418`, avec cellules, localisations et texte source inchangés. Les
111 tests affectés et Ruff passent ; R107 valide ce correctif source et le
démarrage de la recette suivante. Le rejeu établit la correction de la
couverture du contexte, pas la justesse des futures réponses générées.
Les preuves sont conservées dans `annotation-budget-04/` et `dev-gpu-03/`,
sous `.runtime/qa/r28-implementation/root/qmix-document-formula-context-20261011/`.
La quatrième recette conserve les trois formats et produit une réponse complète,
mais affirme que la formule C2 n’a pas été exécutée. L’absence de cache ne
permet pas cette conclusion sur l’historique du classeur. R109 confirme
le FAIL ; les trois cas suivants et les lecteurs ne sont pas lancés. La
fermeture froide conserve les sept tours, 46 citations et quatre originaux,
avec 335 identités connues absentes ; R110 vérifie cette fermeture.

Le champ interne `limitations` est alors retiré des extraits XLSX. Les
règles applicatives restent dans SYSTEM ; les faits typés des cellules,
formules, caches, textes et localisations restent inchangés. Aucun contrat
API ni lecteur ne consomme ce champ de contexte. Cette séparation suit les
rôles de messages de l’API Ollama (S02, tableau Ollama/Qwen de SOURCES), sans déduire de cette documentation
une garantie de fidélité du modèle. Le rejeu appliqué avec le tokenizer
Qwen réel conserve les six sources et trois formats à 1 482/1 536 tokens.
Quatorze assertions échouent sur la préimage ; les 112 tests ciblés, Ruff
et mypy de la source actuelle passent. R110 valide ce correctif source
`72fd5175`, dont l’efficacité native demeure à vérifier. Préimages, échecs,
journaux et résultats restent conservés ; seuls les deux dossiers de tests
et le cache mypy privés devenus inutiles sont retirés. Preuves :
`evidence-data-boundary-05/` et `dev-gpu-04/` au même emplacement QA.

La cinquième recette GPU confirme deux progrès sur cette source : Q-MIX
et A-MIX passent, avec attribution des trois documents, valeur littérale
XLSX distincte du cache et absence d'historique de calcul inventé (R112,
R113). Le cas limité à A2:C2 reste en échec : sa réponse donne deux fois
un résultat numérique de formule sans cache et attribue au document une
incapacité d'exécution propre à l'application (R115). La cause interne
du modèle reste inconnue ; les garde-fous techniques conformes ne valent
pas réussite sémantique. CMP4 et les lecteurs ne sont pas exécutés.

Une erreur de recette préalable, `KeyError: bindings`, est conservée
séparément : aucun tour ni appel au modèle. Le script QA02 raccorde les
blocs projetés aux bindings du parent autoritaire, avec offsets bornés,
trois contextes capturés et huit mutations refusées ; R114 valide cette
correction QA sans modification du produit. Le rejeu natif suivant est
le véritable FAIL sémantique décrit ci-dessus, sans retry caché.

La fermeture réelle Q5 conserve 10 tours, 63 citations, les anciens 7/46,
quatre originaux, les 77 sources et l'export. L'owner ROOT est récolté
à 0 ; le finaliseur corrigé QA02 est réellement exécuté à 0 et 522
identités connues sont absentes au relevé froid. R116 confirme
indépendamment cette fermeture partielle. Trois appels au modèle
sont effectués ; aucune qualification globale n'est acquise. Preuves :
`dev-gpu-05/root-cold-harvest-01.json` et revues R112–R115 au même
emplacement QA. La prochaine hypothèse porte sur un contrat de réponse
commun, court et affirmatif pour les états formule/cache ; elle reste
une proposition à ce relevé. Le cas actuellement défaillant doit passer
en premier, sans grille de prompts, nouveau quota ni filtrage de réponse.

Cette hypothèse unique est ensuite implémentée sur la source `6324f457` :
les six clauses de formule/cache sont remplacées par un contrat commun
fondé sur `formula_present` et `cached_present`, avec valeur littérale,
cache enregistré de fraîcheur inconnue ou résultat indisponible. Le
résultat d'une formule reste exclusivement une valeur des preuves ; les
capacités applicatives restent distinctes du document. Les autres règles,
faits, périmètres, modèles et quotas sont conservés. R117 valide les
sources et la préparation Q6 ; l'efficacité native reste inconnue.

Les 112 contrôles affectés et Ruff passent. L'AST produit hors constante
SYSTEM est identique à la source `72fd5175` contrôlée par mypy : ce passage
précédent est réutilisé, sans annoncer un nouveau typage. Le rejeu Qwen
réel conserve intégralement les deux contextes Q5 : 1 482/1 536 tokens
de preuves pour Q-MIX et 1 059/4 864 pour le périmètre borné. Les deux
tokens gagnés concernent seulement le prompt. Un premier rejeu QA avait
comparé à tort les faits d'une projection typée au producteur brut ;
l'échec est conservé séparément, puis le raccord aux DTO réellement
capturés est vérifié avec la parité complète des sources et messages.
Les deux basetemps privés sont retirés après récolte et absence des
producteurs ; preuves et préimages sont conservées dans
`affirmative-cell-state-06/completion-01.json` au même emplacement QA.

Q6 teste d'abord le cas borné, puis les trois autres seulement après
réussite sémantique. Le cas borné échoue réellement : résultat LEN=5 sans
cache et formule dite active à partir de sa présence. Un seul POST et un
seul appel modèle, DONE/stop/1 032 tokens ; R118 confirme le FAIL. Les
trois autres cas et les lecteurs ne sont pas exécutés. Cette hypothèse
met donc fin aux variantes de consigne, sans transformer les avertissements
en preuve de justesse ni masquer la réponse brute.

La fermeture nominale Q6 est acquise : owner réellement récolté à 0,
capture HOST et finaliseur à 0, RAW31 identique au dernier état du cas,
11 tours/66 citations dont les anciens10/63 exacts, quatre originaux et
sources/export exacts à froid. Les 587 vies connues sont fraîchement
absentes ; aucune absence globale de processus n'est affirmée. L'addendum
indépendant R118 `011d8d43` confirme cette fermeture partielle. Les preuves
Q6 restent conservées. Le seul candidat SYSTEM et ses quatre attentes
de tests sont réellement retirés après ce froid, par restauration exacte
des préimages vers la source structurelle `72fd5175` (`13142690`). Les
corrections antérieures et références historiques sont conservées.

Le faux avertissement numérique sur « ligne 2 » est un défaut distinct :
les coordonnées typées existent mais le contrôle ne les distinguait pas
d'une quantité. `claims.py` vérifie maintenant les seules mentions
explicites de ligne sur les cellules retenues et leurs locateurs XLSX,
dans les sources citées ou, sans citation, dans les sources retenues.
Les numéros de ligne ne sont pas ajoutés aux valeurs scalaires ; lignes
hors périmètre, trous sparse, unités et mauvaise attribution restent
signalés. Cette correction additive ne réécrit ni la réponse ni les
citations Q6 et ne transforme pas son FAIL en PASS.

Preuves `row-coordinate-warning-fix-08/` : huit échecs attendus sur les
16 nouveaux cas avant correction, puis 173 contrôles ciblés verts.
Le premier typage échoue sur une garde que mypy ne raffine pas. La garde
finale `aa858413` conserve exactement le refus des booléens et les mêmes
comparaisons ; équivalence vérifiée sur 10 000 combinaisons, AST hors
helper identique. Les 16 cas recouvrants, Ruff et le typage repris passent.
Les 173 verts précédents sont réutilisés hors ce seul raffinement,
sans additionner les tests recouvrants. Le rejeu final de la réponse Q6
capturée conserve l'alerte5 et retire seulement le faux positif2
(`48635049`), sans appel API/LLM ni écriture DB/SSE. Les échecs et reprises
d'outillage restent conservés séparément ; aucun nouveau prompt lancé.

R119 (`0a8de5cc`) valide indépendamment le rollback exact et le correctif
source final, ses contrôles et la conservation des réponses. Les quatre
dérivés privés sont réellement retirés après récolte et absence fraîche
des producteurs ; preuves et préimages restent accessibles. Cette revue
ne qualifie ni C07 complet, ni une autre plateforme, ni le futur contrat.

## W059 Restitution XLSX à partir de références typées

**Date :** 11 octobre 2026 ; proposition à 16:59 UTC, accord utilisateur
consigné le 2026-10-11 17:27 UTC. **Statut :** décision utilisateur acquise ;
contrat implémenté et contrôlé au niveau source le 11 octobre à 18:40 UTC ;
revue indépendante R121 GO source, recette native encore à établir.

**Contexte :** les faits XLSX transmis sont correctement bornés et typés,
mais Q6 invente encore une valeur et un état de formule. R118 distingue
ce FAIL des avertissements additifs. Le prototype statique de restitution
source a été présenté puis accepté explicitement : « Oui, restitution XLSX
structurée et vérifiée ». W037 continue de protéger les réponses historiques.

**Choix :** le modèle désigne des références autorisées ; le serveur valide
leur rattachement et restitue les valeurs, formules et états de cache depuis
les faits enregistrés. Aucune valeur calculée par le modèle ne devient une
donnée source. Un cache absent reste « résultat indisponible », sans
activité ni histoire de calcul déduite. La nouvelle réponse est construite
sous ce contrat explicite, sans filtrer une prose libre déjà générée.

**Validation requise :** streaming, persistance, citations, anciens tours,
scopes et frontend ; parcours PDF/DOCX préservés, documents mixtes couverts.
Aucun filtre caché, exception LEN, relèvement de quota ou assouplissement
DoD. Le prototype reste une preuve statique distincte de l'intégration.
Le FAIL Q6 et ses artefacts restent conservés. R28-RAG-04 porte l'exécution.

**Sources et limites :** R28-S36 pour la forme JSON/validation côté client,
R28-S06 pour formule/cache ; ces publications ne prouvent ni vérité du
contenu généré ni qualité RAG. Diagnostic et prototype dans
`row-coordinate-warning-diagnosis-07/` au même emplacement QA ; résultat
et revue R118 liés depuis le [rapport Office](reports/office-integration-2026-10-10.md#dev-q6--échec-du-total-borné-et-fermeture-froide).

## W060 Profils de mémoire et sélection automatique des modèles qualifiés

**Date :** 2026-10-11 17:27 UTC. **Statut :** demande utilisateur acquise ;
sélecteur intégré et testé le 13 octobre ; seul9B choisi pour essaiGPU, aucun profil haute mémoire qualifié ou promu.

**Contexte et choix :** l'utilisateur demande un profil pour les machines
ayant plus de 16 Go de RAM et une sélection automatique lors de l'installation
du kit. Il précise de comparer d'autres familles que Qwen et d'identifier,
qualifier, puis utiliser le modèle retenu. Les profils CPU existants restent
le socle ; leurs validations ne qualifient pas un modèle plus grand.

Comparer un ensemble borné depuis les publications officielles : qualité
RAG en français, fidélité aux preuves et abstention, sortie structurée,
compatibilité Ollama/tokenizer, licence, mémoire et latence réelles. Les
poids sur disque ne représentent pas le pic RAM. La RAM totale, la marge
nécessaire au système et aux services, le mode CPU/GPU réellement qualifié
et les modèles livrés déterminent les profils admissibles ; les seuils
seront fondés sur les mesures, sans présumer le résultat du benchmark.

La sélection automatique ne choisira qu'un profil/modèle effectivement
qualifié et présent dans le kit. Un choix manuel explicite restera possible.
Qualification locale et preuves Windows/x86-64/CPU physique de 16 Go restent
distinctes. Pas de téléchargement silencieux en usage hors ligne. Les essais
lourds restent séquentiels ; caches, copies de kits et candidats devenus
inutiles seront retirés après conservation des résultats et vérification
des références encore nécessaires. R28-LLM-01 porte ce nouvel axe.


**Précision utilisateur — 12 octobre 2026 :** après la présélection multi-familles,
le seul candidat autorisé à télécharger et tester est `qwen3.5:9b-q4_K_M`
(6,55 Go), contre le 4B existant et exclusivement sur GPU. Le téléchargement
Gemma et son tokenizer abandonnés sont retirés après vérification des preuves.
Les essais 9B n’autorisent aucune promotion automatique, livraison de poids
supplémentaires ni seuil de sélection RAM non mesuré. Comparaison bornée à
trois entrées gelées et une réponse par entrée, arrêt au premier FAIL 9B ;
référence PDF libre 4B historique CPU explicitement qualitative. Résultats et
limites dans le [rapport de comparaison](reports/local-llm-qualification-2026-10-12.md).

**Pilotage du 12 octobre, critique de méthode :** les deux essais initiaux ne
permettent pas de juger la qualité générale 9B. La règle de sous-ensemble des
comparaisons, déjà validée, est rendue explicite dans la consigne sans changer
le schéma ni le validateur. Une nouvelle cohorte de six scénarios DEV est
figée avant appels : douze chats4B/9B exclusivementGPU, mêmes preuves/options
par paire, budgets réels des modes, seed42 et ordre équilibré3/3 ; absence de
retry/tuning. Les FAIL de contenu sont conservés sans censurer les autres cas.
Verdicts contrat, couverture/fidélité/citations et coûts séparés ; relecture
indépendante anonymisée. SourceS42 et protocole du même rapport. Cette
comparaison ciblée ne remplace ni le mode comparison non exercé, ni la recette
finale, ni les plateformes absentes ; aucune promotion9B automatique.


**Résultat du 13 octobre :** le screening apparié est terminé avec douze chats,
relecture aveugle et contrôle technique indépendants.4B 4/6 et9B 5/6 réponses
acceptables ; les deux réponses multi-documents échouent sur la couverture.
Le9B apporte un gain local de citation/analyse avec coût supérieur, sans
avantage général démontré. Fin de campagne sans nouveau replay ni promotion.
Le sélecteur W060 est intégré et couvert par156 tests ciblés et mypy Linux/win32
statique. Il n'ajoute ni profil 9B, ni qualification, ni seuil mémoire supposé.
Choix manuel prioritaire ; auto uniquement à création/nouvelle installation,
profils qualifiés présents compatibles avec plateforme/mode/RAM et réserve.
Sans candidat qualifié, repli historique4B identifié comme nonqualifié ; aucune
re-sélection par status/down/miseàjour, aucun téléchargement horsligne.
Preuves et limites : [journal du 13 octobre](journal/2026-10-13.md),
[rapport de comparaison](reports/local-llm-qualification-2026-10-12.md).


## W057 Consultation des anciens tours par lecture des preuves persistées

**Date :** 10 octobre 2026 UTC. **Statut :** implémenté, testé et exécuté en API/navigateur Linux aarch64 ; revue indépendante finale acquise `520fe2a4`. Documentation relue et contrôles conformes `d1f7f629` ; publication selon la politique `main/origin`.

**Contexte :** le chat ne conservait que les tours de la session React alors que questions, réponses, événements et citations existaient déjà dans SQLite. C05 avait vérifié les anciens liens directs après réindexation/changement de version, sans pouvoir cliquer une ancienne réponse après reload.

**Choix :** deux GET authentifiés, liste bornée avec curseur opaque et ordre total, puis détail du tour ; même transport SSE avec `after=0` et mêmes citations versionnées. Un tour choisi reste dans `history_query`, sans réponse ni preuve dans l’URL. Le périmètre actif n’est pas remplacé par celui du tour. Les pointeurs locaux conversation/suivi/focus sont remis à zéro à la sélection ; aucun transcript ou suivi implicite n’est restauré. Le mode non persisté demeure `null`. Aucune migration, nouvelle génération, nouvelle dépendance ou nouveau stockage navigateur.

**Justification :** réutilisation de la persistance et des contrats réels, lecture déterministe et garde contre les callbacks obsolètes. Les deux branches de course détectées par revue ont des témoins de non-régression sur le composant réel sous doubles de hooks/transport. Le parcours final passe sur deux réponses existantes et quatre paires de citations littérales, avec six captures relues, 31 tables et 16 vecteurs actifs inchangés.

**Sources et limites :** [SOURCES.md, R28-S27](SOURCES.md), [rapport C05](reports/office-integration-2026-10-10.md#r28-c05-01--restauration-des-questions-enregistrées), contrat et code cités par l’API. Les bonnes pratiques officielles ne constituent pas un benchmark SOTA. Réutiliser une ancienne réponse ne requalifie pas sa qualité. Windows natif, Linux x86-64, CPU physique de 16 Go, corpus métier/final et nouveau kit de ces sources restent à traiter séparément.

**Réexamen :** besoin métier de transcript complet ou de reprise conversationnelle explicite ; pas d’inférence du mode ancien ni de substitution de ses versions.

## W056 Références candidates et obligations de couverture distinctes

**Date :** 10 octobre 2026 UTC. **Statut :** décision implémentée et vérifiée en tests ciblés et HTTP natif
Linux aarch64, revue indépendante acquise et source publiée `1af9c0f` ;
qualification globale non acquise.

**Contexte :** R28-RAG-01 reproduit DOIT-IL obligatoire dans une question
ordinaire, tandis que le focus typé ABC est accepté sans obligation exacte.
Les six témoins `2b1a1438` distinguent trois rouges et trois comportements
à préserver. L’utilisateur confirme des références hétérogènes, avec
lettres, chiffres, tirets, soulignés et barres obliques. Aucun indice syntaxique
ne permet à lui seul de reconnaître tous les codes métier alphabétiques.

**Choix :** conserver les candidats de l’extraction lexicale et leur priorité
exacte jusqu’au contexte final, indépendamment du dénominateur de couverture.
Les familles structurées existantes restent obligatoires par compatibilité ;
les composés alphabétiques sont ambigus. Le focus explicite normalisé non vide
nomme directement une obligation, même sans chiffre ou inconnue du corpus.
Un objet interne unique porte candidats, raisons et occurrences autorisées,
avec version, génération, révision, empreinte et offsets du texte original.
Le matching NFKC/casse/tirets n’altère ni les sources ni leurs offsets.
Le fallback scoped conserve le rappel sans considérer FTS5 unicode61 comme
un préfiltre complet de NFKC. Aucun registre métier ou nouvel index ajouté.

**Conséquences :** Query, Search, évaluation et comparaison partagent cette
résolution ; le focus ne peut étendre le périmètre. Les budgets et la priorité
des candidats alphabétiques sont conservés. Aucun nouvel héritage implicite
avec un candidat courant, ni ancienne réponse utilisée comme preuve. La trace
API est additive. La couverture lexicale n’est ni l’EvidenceCoverage sur
preuves annotées, ni un jugement de réponse ; D04/D05 restent inchangés.
Le faux refus génératif historique, dont la couverture était déjà 1,0, est
un constat distinct non corrigé par ce lot. La question originale gouverne
les termes et la comparaison de langue : une note de focus ne doit pas changer
la langue évaluée. Contre-cas Unicode/frontières/scopes/budget et quatre voies
vérifiés ; recette locale sans génération acquise (`63be302f`). Résultats et
limites détaillés dans le rapport Office, section R28-RAG-01. Références : SOURCES S24/S25,
skills hybrid-rag-api et rag-retrieval-evaluation ; suivi dans R28-RAG-01.

## W055 Intégration Office après clôture de son étude préalable

**Date :** 10 octobre 2026, 12:30 UTC. **Statut :** réalisation engagée,
validations isolées acquises ; recette native et revue en cours.

**Contexte :** l’utilisateur a demandé d’ajouter DOCX/XLSX puis de ne pas
commencer l’implémentation avant la finalisation de l’étude et du plan.
ST-01→04 sont finalisés et relus. La condition temporelle est satisfaite ;
la demande d’intégration demeure autorisée. L’interprétation antérieure
« absence d’action locale autorisée » reste applicable aux hôtes de
qualification manquants, mais était trop restrictive pour le produit Office.
La correction de cette interprétation a été expliquée à l’utilisateur.

**Choix :** reprendre I-01→08 dans le PLAN existant. L’OOXML original est
autoritaire pour DOCX Strict/Transitional et XLSX ; python-docx sert aux
fixtures/outils, openpyxl3.1.5 aux conversions typées, dates et formules.
Aucun double load_workbook ni rescans cellule-par-cellule : extraction
sparse bornée, formules et caches distincts, aucune exécution/recalcul.
Les versions déjà verrouillées restent inchangées. Dispatch worker Office
séparé pour préserver l’empreinte de la voie PDF parent.

**Conséquences :** migration004 avec sauvegarde SQLite cohérente préalable,
représentation par génération (archives exactes), lectures bornées et
reprise par unités complètes. Une plage XLSX est projetée avant FTS5/BM25,
identifiants, embeddings et classement ; budgets visibles, cache dense
existant et aucune collection par plage. Le lecteur structurel conserve les
localisateurs natifs et les limites d’extraction. Les findings de revue sont
corrigés et testés avant publication ; aucune qualification 16Go, Windows ou
x86-64 extrapolée. W053/W054 restent les décisions historiques de l’étude,
amendées pour l’entrée en réalisation et la lecture streaming native.

## W054 Cible technique de l'étude Office : extraction native structurée

**Date :** 9 octobre 2026, 18:04 UTC. **Statut :** choix retenu pour le plan
d'intégration ; implémentation proposée, non commencée.

**Contexte :** le socle PDF réutilise versions, générations, embeddings,
recherche hybride, contexte et citations, mais ses contrats présument pages
et coordonnées PDF. Dix-huit essais sur de vrais conteneurs annotés ont
comparé les bibliothèques installées ; Docling Office perd certains textes,
structures, types/formules et ancrages. Le benchmark est exploratoire, n=1,
petits fichiers sur aarch64 61 Gio, sans qualification 16 Go ou métier.

**Choix :** python-docx 1.2.0 et parcours OOXML borné pour DOCX ; openpyxl
3.1.5 read_only et faits OOXML streaming pour XLSX. Conserver originaux,
structure, types, formule/cache distincts, localisations typées et citations
immutables ; compléter les helpers publics pour Strict/Transitional et les
structures que leurs API omettent. Caches présents ne certifient pas leur
fraîcheur. Pas de recalcul, convertisseur bureautique ou deuxième parseur
navigateur requis. Docling reste le moteur PDF ; aucun contrat, migration,
profil, dépendance ou comportement Office produit n'est modifié par l'étude.

**Justification :** précision source et coût observé sur le même corpus ;
réutilisation du RAG et du poste documentaire. Les grands classeurs doivent
éviter les rescans par cell() en mode read_only ; les scopes bornent le
contenu classé et les statistiques lexicales avant top-k. Les principes de
publication et de révision restent ceux du socle, sans fausse page PDF.

**Conséquences :** sous-package Office proposé distinct de la voie PDF,
migration portable et contrats additionnels, lecteurs React depuis données
canoniques ; 8 lots et 12 critères dans le PLAN existant. Qualification
indépendante réelle, gros documents, CPU ≤16 Go, Windows natif différé et
Linux x86-64 restent requis avant livraison. Les 12 roues officielles
contrôlées ne prouvent pas les kits hors ligne ; notices et handles Windows
doivent être vérifiés. Étude et sources : [rapport](reports/extension-office-2026-10-09.md),
[R28 du plan](PLAN.md#r28--étude-de-lextension-docxxlsx-avant-implémentation),
[registre](SOURCES.md#r28--sources-de-létude-docxxlsx-du-9-octobre-2026).

## W053 Extension DOCX/XLSX : étude préalable et plan actionnable

**Date :**9 octobre2026, précisions pendant R27. **Statut :** mandat utilisateur
acquis pour l'étude ; aucune implémentation Office commencée.

**Contexte :** après avoir demandé l'ingestion DOCX/XLSX en plus du PDF,
l'utilisateur précise une étude approfondie des structures, pipelines,
contrats, usages et solutions, sur CPU de 16 Go sansGPU, puis un PLAN détaillé.

**Choix :** traiter cette phase dans le plan canonique existant, comparer les
bibliothèques réellement disponibles et les options officielles, mesurer sur
de vrais fichiers annotés, puis distinguer faits/benchmarks/propositions.
Les DOCX gardent hiérarchie et ordre de lecture ; les XLSX gardent structure,
types, formules et valeurs cachées disponibles. Sources et citations portent
des localisations réelles, sans fabriquer des pages PDF. L'étude finalisée
précède toute implémentation ; les corrections R27 restent indépendantes.
**Conséquences :** skill Office spécifique après recherche officielle,
prototypes de QA isolés autorisés, aucune migration/API/lecture Office livrée
à ce stade ; aucune régression du PDF ni nouveau modèle imposé.

## W052 Compatibilité des plateformes et recette Windows différée

**Date :**9 octobre2026, précision utilisateur pendant R27. **Statut :** acquis.

**Choix :** Windows natif sera recetté plus tard par l'utilisateur ; le code
reste compatible avec Windows et Linux. Linux désigne une plateforme générale,
pas le seul Jetson ni Ubuntu20.04. Les chemins, binaires, dépendances et gardes
doivent dépendre de l'architecture et des prérequis réels, pas du poste de QA.
JetPack reste une particularité d'accélération du Jetson ; les voies CPU
restent disponibles. Les preuves aarch64 constatées ici gardent leur portée,
Win32 simulé ne vaut pas Windows natif, et les architectures/distributions
non exécutées restent indiquées comme telles. **Conséquences :** garder les
critères DoD et vérifier la portabilité avant livraison sans faux PASS global.

## W051 Validation stricte commune des profils YAML

**Date :** 9 octobre 2026, 16:46 UTC. **Statut :** choix technique acquis
dans le mandat R27 ; implémenté, revu et vérifié sur contrôles ciblés
et transverses, publication préparée à partir de ce gel. Recette native
de livraison distincte, aucune qualification de plateforme ajoutée.

**Contexte :** E13 confronte une exigence explicite de CONFIGURATION §1
au chargement réel : validations ciblées séparées, types partiellement
contrôlés, paramètres inconnus ignorés. Les profils et les outils qui les
produisent ont une compatibilité à préserver.

**Choix :** modèle Pydantic2 strict et imbriqué, clés inconnues interdites,
commun aux chargeurs API/runtime, avec erreurs par chemin/type sans valeurs
d'entrée. Le dictionnaire YAML validé reste intact : aucun ajout de défaut,
conversion ou `model_dump` modifiant son empreinte. Les adaptateurs gardent
les chemins et gardes de sécurité ; APIv1/v2 et runtimev2 restent explicites.
Les invariants numériques correspondent aux consommateurs réels, sans
nouveau seuil de performance. Les extensions de profils des installateurs,
restaurations et recettes sont déclarées et vérifiées.

**Justification :** corriger le contrat à la frontière de chargement évite
les dérives entre superviseur et API, sans dépendance nouvelle ni refonte
des services. Références officielles Pydantic et sonde2.13.5 dans les preuves
R27 backend. **Conséquences :** une faute de paramètre auparavant ignorée
devient un refus explicite avant démarrage ; les profils valides livrés et
générés doivent garder leurs valeurs exactes. Tests négatifs discriminants,
contrôles transverses et revue indépendante requis avant clôture.

## W050 Reprise d'exécution et clôture depuis la baseline du 9 octobre

**Date :** 9 octobre 2026, demande reçue vers 16:16 UTC. **Statut :** mandat
utilisateur acquis, réalisation en cours au lot R27 du plan canonique.

**Contexte :** une analyse seule avait établi et fait relire la baseline
du 9 octobre, sur `75df760` et l'arbre local du kit Linux. La nouvelle
demande `/goal`, confirmée pendant la reprise, demande les corrections,
la finalisation des travaux restants et leurs preuves conformes à la DoD.

**Choix :** reprendre le plan existant ; vérifier les causes ciblées puis
corriger, tester et revoir indépendamment ; finaliser les recettes Linux
exécutables et conserver les limites explicites des cibles absentes.
La baseline reste l'instantané antérieur aux corrections. Ses observations
ne prescrivent ni refonte générale ni adoption automatique d'index,
d'ORM, de framework ou de modèle. La publication suit la politique main/origin.

**Conséquences :** le mandat d'analyse seule est remplacé. Les décisions
précises précédentes — 4B par défaut, annulation des travaux 2B,
invariants de scope/citations, gates DEV/final et seuils de DoD — restent
applicables. Un essai Jetson ne clôt pas Windows, x86-64 ou CPU≤16Go.
Les préconditions de ces cibles sont demandées pendant l'avancement des
lots indépendants ; aucune conformité globale ne peut être reconstruite.
**Réexamen :** nouvelle décision utilisateur ou preuve contradictoire,
sans modification artificielle des critères pour obtenir du vert.

## W049 Vérification d'un kit Linux avant exécution : modèle de menace et portée

**Date :** 7 octobre 2026. **Statut :** choix technique acquis après quatre
rondes de revue non-auteur sur la même classe de défaut (S3-01, S3-02,
R3S-01, R4S-01) ; implémenté (`tools/dist/install.sh`, `linux_install.py`,
`linux_profiles.py`), testé en unitaire avec mutations ; recette réelle avec le
kit B (R26-KIT-02, phase 2). Remplace la garantie « vérification complète du
kit avant toute écriture » de R26-KIT-01.

**Contexte :** chaque ronde a trouvé un nouveau moyen d'exécuter un fichier non
vérifié avant le contrôle (dossier de paquet ajouté, fichier de démarrage de
Python, bibliothèque chargée par ld.so via `$ORIGIN/../lib`, fichier vérifié
remplacé par un lien vers un autre arbre). Lire 12 Go deux fois (vérification
complète, puis copie) ne protégeait par ailleurs aucune exécution de plus que
la vérification ciblée (KIT4-24).

**Modèle de menace, repris dans le guide, DEPLOIEMENT §8.3 et l'en-tête
d'`install.sh` :** la vérification du kit protège contre
l'altération accidentelle (copie ou transport incomplets, fichiers ajoutés par
erreur, déduplication ou fermes de liens, droits perdus). Elle ne protège pas
contre une personne qui peut écrire dans le kit : `installer.sh` lui-même
s'exécute sans vérification préalable, et son intégrité repose sur
l'empreinte de l'archive (`<kit_id>.tar.sha256`) contrôlée avant extraction.

**Choix :**

- Avant Python, `install.sh` garde du PATH ses seuls éléments absolus, prend
  `sha256sum` et `find` dans `/usr/bin` puis `/bin`, vérifie par empreinte
  l'interpréteur, `libpython`, les bibliothèques listées sous `<CPython>/lib`,
  `SYMLINKS` et les trois scripts de l'installateur ; chaque entrée vérifiée
  doit être un fichier ordinaire, sans lien non déclaré sur son chemin.
- Dans le dossier de l'interpréteur, trois parcours typés : un lien doit
  figurer dans `SYMLINKS`, un fichier ordinaire dans `SHA256SUMS` (hormis le
  bytecode des `__pycache__`), aucune autre entrée n'est admise ; les fichiers
  de démarrage de Python et les dossiers de paquet ajoutés parmi les modules
  de l'installateur sont refusés.
- Python est lancé en `-B -I -S`, sans `site` ni `.pth`, avec
  `-X pycache_prefix=/dev/null` ; les modules de l'installateur sont chargés
  par leur chemin, la racine étant prise par `os.path.abspath` sans résoudre
  les liens.
- La vérification ciblée en Python (manifeste, listes, cibles de `ldd`,
  fichiers lus avant la copie) précède les contrôles système ; le reste du
  kit est haché pendant la copie, et un écart retire la copie sans rien
  désigner.

**Limites assumées :** `installer.sh` s'exécute sans vérification ; un
fichier listé de la bibliothèque standard, s'il a été modifié, s'exécute
avant d'être haché ; la cible d'un lien déclaré dans `SYMLINKS` n'est comparée
ni par `install.sh` ni par la vérification ciblée (la copie recrée chaque lien
d'après `SYMLINKS`, et `build_kit.py verify` la compare côté dépôt) ; un intervalle demeure entre contrôle et exécution ; `LD_PRELOAD` et la
configuration du système relèvent de l'environnement de l'utilisateur.
Hacher toute la bibliothèque standard avant chaque commande reste possible
(3 484 fichiers) mais n'est pas retenu.

**Conséquences :** un kit dédupliqué par liens est refusé dès le lancement,
avec le chemin en cause ; `find` devient un prérequis déclaré du poste
cible ; un fichier étranger sous `<CPython>` d'un programme installé bloque
ses commandes jusqu'à son retrait ou une réinstallation (dépannage §10.4).
**Retour arrière :** aucun sans rouvrir les constats R3S-01 et R4S-01.


## EV4B-D01 — 4B seul et branche enhanced_version (2026-11-07 UTC)

**Statut :** décision utilisateur acquise ; réalisation et mesures en cours.
**Contexte :** demande de mise en œuvre des pistes du cadrage joint après les
comparaisons documentaires 4B/8B. **Choix :** Qwen3-4B comme seul générateur ;
travail et publication autorisés sur `enhanced_version` depuis `59d47e98`.
La règle historique de publication sur `main` ne s'applique pas à ce chantier.
Les mécanismes de recherche/extraction existants sont conservés sauf correction
justifiée ; aucune promotion d'un autre générateur ni routeur 8B.

**Méthode retenue :** [protocole EV4B](reports/enhanced-4b-protocol-2026-11-07.md),
référence et améliorations appariées, preuves de contexte et citations distinctes,
mesures de ressources avec périmètre déclaré. Un résultat non exécuté reste
`NOT_RUN` et les réserves ne sont pas fermées par la rédaction du plan.
**Conséquence :** choix de configuration final après les essais disponibles ;
absence de gain ou impossibilité de mesurer rapportée. **Reprise :** conserver
la base et les traces, désactiver la variante expérimentale par la configuration
si nécessaire, sans réécrire l'historique ni toucher aux données d'origine.


## EV4B-D02 — conserver l'ambiguïté OCR, sans promouvoir le dérivé ×2 (2026-11-07 UTC)

**Statut :** choix fondé sur les essais de composant, qualification complète ouverte.
**Observation :** sur l'image synthétique portant « 0 V », Tesseract réel rend
« OV » ; les reprises de rangée à densité native et ×2 ne récupèrent pas le zéro.
**Choix :** publier la limite OCR_NUMERIC_AMBIGUITY et conserver brut/candidat/crop
privés ; aucune correction textuelle automatique. Densité native nominale,
variante ×2 accessible seulement dans le pilote de qualification, sous les
mêmes gardes de mémoire, géométrie et nombre d'appels. **Limites :** ingestion
Docling complète et reprise liée à une question non qualifiées par ce lot.
**Preuve :** [rapport et mesures](reports/enhanced-4b-ocr-2026-11-07.md).


## EV4B-D03 — profil explicite et séparation du pilote mémoire (2026-11-08 UTC)

**Statut :** implémentation et mesures locales acquises ; qualification du poste cible ouverte.
**Contexte :** les essais natifs constatent les allocations KV et le coût du
chargement. La campagne avec le seuil froid livré refuse une admission sur cet
hôte ; une séquence chaude révèle aussi la nécessité de libérer les caches
documentaires avant toute admission insuffisante, même avec un modèle résident.
**Choix :** profil 4B explicite, graine zéro, contexte 8 192, KV q8_0 et résidence
adaptative. Le moteur et les poids restent verrouillés. Le profil livré conserve
4 352 Mio à froid et 1 536 Mio de réserve ; le pilote natif utilise 3 840 Mio à
froid, justifiés et identifiés séparément. Le gouverneur reste autoritaire.
**Justification :** le q8_0 réduit l’allocation KV mesurée à 612 Mio contre
1 152 Mio en f16 sur le contexte 8 192 ; le q4_0 descend à 324 Mio, mais la
qualité comparative de ces caches n’est pas qualifiée. q8_0 est un choix de
configuration explicite, pas un optimum démontré.
**Conséquences :** continuité et coûts relus sur l’hôte disponible, sans promotion
des seuils pilotes sur les autres postes. Les deux changements cache/résidence
simultanés ne permettent pas une attribution causale au seul hook de libération.
**Preuves :** [runtime](reports/enhanced-4b-runtime-2026-11-07.md),
[bilan](reports/enhanced-4b-results-2026-11-07.md) et captures privées finales.

## EV4B-D04 — conserver les contre-exemples et les exigences figées (2026-11-08 UTC)

**Statut :** règle d’analyse appliquée. **Contexte :** les sorties natives
comprennent des abstentions qui affirment faussement l’absence d’information,
un calcul juste qui omet son facteur demandé et des plans JSON incohérents.
**Choix :** compter les affirmations fausses dans toutes les réponses terminées
relues, abstentions comprises ; conserver le dénominateur des soumissions pour
le rendement complet ; classer la conversion Excel partielle puisque le calcul
/1000 demandé n’est pas rendu, malgré son résultat numérique exact.
**Conséquences :** aucune erreur de validation n’est assimilée à un succès,
aucune citation existante à un soutien sémantique, aucun résultat du contrat local
à un jugement indépendant. Les révisions de revue et les campagnes interrompues
sont conservées. Les défauts restants de sélection, de formulation et d’OCR
maintiennent les critères concernés ouverts.
**Preuves :** [protocole](reports/enhanced-4b-protocol-2026-11-07.md),
[bilan](reports/enhanced-4b-results-2026-11-07.md) et revue XLSX finale v2.


## EV4B-D05 — confirmer les terminaux persistés, préserver le snapshot expérimental (2026-11-08 UTC)

**Statut :** correctif validé séparément après la campagne native. **Défaut :**
une annulation tardive peut rendre le terminal prévu différent de celui commis
en SQLite. **Choix :** tracer les intentions, puis observer l’état et son dernier
événement dans une lecture jointe, effectuée et capturée dans le worker drainé.
Un état non confirmé ne devient pas un succès. Le résumé SQL de la trace reste
explicitement antérieur à la confirmation ; aucune seconde publication SQL.
**Conséquences :** le code livré possède un delta d’observabilité sur un seul
module du snapshot ; aucune nouvelle inférence ni réattribution des scores.
Les trente essais ont été audités non affectés. Les cas limites passent et
les limites d’atomicité entre SQLite et fichier restent déclarées.
**Preuves :** [attestation](reports/enhanced-4b-terminal-fix-2026-11-08.json),
[bilan](reports/enhanced-4b-results-2026-11-07.md) et journal du 8 novembre.


## EV4B-D06 — comparer les révisions réelles et geler le transfert I2 (2026-11-08 UTC)

**Statut :** protocole retenu avant les essais ; résultats à mesurer.
**Contexte :** la deuxième itération doit corriger les échecs I1 sans faire
passer la désactivation d'options du nouveau code pour l'ancien comportement.
**Choix :** référence applicative au commit
`4356fd0678c1e85a35e1e2eb1aef753a5e8c7806`, checkout isolé, améliorations I1
actives ; sources I2 gelées séparément ; harnais commun et configuration
identifiés. Modèle 4B, documents, périmètres et conditions de mesure restent
contrôlés. Aucun résultat historique n'est réattribué à I2.

Les quinze questions INA226 restent inchangées. Huit nouveaux cas TMP117 sont
gelés avant sorties natives, avec source officielle hashée et témoins Office
dérivés, dont un divergent explicitement fictif. Ce transfert est non aveugle,
et ses documents ne constituent pas quatre familles indépendantes. Les UUID
restent non résolus jusqu'à l'extraction/indexation réelle ; les résolutions de
chemins/bindings produisent un manifeste dérivé sans modifier le gel.

**Conséquences :** 23 questions, 46 soumissions primaires, scores par fait et
scope ; erreurs, refus et répétitions restent visibles. Cible documentaire,
réception technique et livraison sont distinctes. Les gates manqués ne sont
pas clos par la rédaction du bilan ; V2.1, D07 et plateformes restent ouverts
selon leurs recettes. Commit/push sur `enhanced_version` sont déjà autorisés ;
l'identité exacte et le SHA distant restent à vérifier lors de la publication.
**Preuve du gel :** annotations SHA-256
`3eb39fd5b4c722b3389598ddfb11f1b978a5296c5898d670eedb16cc97bea5d0` ;
[protocole I2](reports/enhanced-4b-iteration2-protocol-2026-11-08.md), sources
EV4B-I2-S01 à S04 et contrôles de fixtures privés, sans inférence native.


## EV4B-D07 — distinguer catalogue applicatif et contexte sérialisé (2026-11-08 UTC)

**Statut :** règle de relecture appliquée ; erratum conservé.
**Contexte :** la revue TMP117 révèle que des coordonnées et liens d’en-tête
correctement conservés côté backend ne figurent pas tous dans les références
textuelles envoyées au modèle. Une ligne dont la cellule NOM/TYP vide a été
compactée conserve les nombres sans certifier tous leurs rôles de colonne.
**Choix :** sur une voie LLM, juger `in_context` à partir des messages réellement
sérialisés et de leurs relations explicites. Le catalogue riche sert à vérifier
la provenance et le rendu, sans combler rétroactivement un binding absent du
wire. Sur une voie déterministe, la frontière est le catalogue réellement
consommé par le traitement. Le statut `covered` du contrat n’est pas un oracle.

**Conséquences :** sept verdicts `in_context` de cinq revues INA226 passent de
vrai à faux ; dix notes sont clarifiées. Les 27 revues originales restent
intactes (SHA-256 `f25b16f43a280f6cc9fc188b1500f510baef23d3e49cd5223bbe48cfd36c3d2d`).
La v2, produite par le même outil d’enregistrement, et l’erratum daté explicitent
les changements. Oracles, réponses, citations, faux énoncés et refus ne sont
pas renotés par ce correctif de frontière. Aucun code produit n’est modifié
pendant la campagne. La sélection backend PSRR 1/3→3/3 est distincte du rappel
qualifié du texte transmis 0/3→2/3. Une phrase autonome peut établir les bornes
sans géométrie ; deux nombres dans une ligne ambiguë ne suffisent pas.
**Preuves :** répertoire privé `reviews/`, erratum
`ina226-context-erratum-2026-11-08.json`, SHA-256
`a096eecd0deede4134e72bd48fa7faa4492c878a23d876c3c0124b1e691335b9`,
et journal du 8 novembre, section de relecture des frontières.


**Complément de contrôle de complétude et de diagnostics, 13:11 UTC.** Le
§6.2 du protocole s’applique aussi au texte final : une citation riche ne
complète pas une relation de borne absente du rendu. La v3 INA226 corrige les
deux faits de `pdf_bus_supply` I1 sans toucher aux nombres ni aux sources.
L’erratum de complétude conserve le diff et la v2, SHA-256
`69d7932e19820f7e7579ef17124f767e5dc2f48d4c6ee9358847cb37f23ff530`.

Le §6.3 impose de compter les justifications fausses : dans les XLSX INA226
et TMP117 I1, le préambule affirme que les preuves ne relient pas les bornes,
unités ou grandeurs, alors que les adresses affichées établissent les trois
relations. Les faits restent corrects et cités ; le diagnostic applicatif est
faux et disqualifie la réussite globale. `has_unsupported_claims` reste faux
pour les assertions documentaires fidèles ; la fausse justification est
explicitement comptée dans `has_false_claims`. La prudence distincte décrivant
ce que « les contrôles ne valident pas » n’est pas requalifiée par simple
analogie. La v4 INA226 conserve v1/v2/v3 et corrige ce seul verdict global ;
erratum SHA-256 `f5c13268c1bcfc2f5ac2f56a5acf0982e010d20cde28f40e6ed65c5fc799acc5`.
Le même critère s’applique au DOCX TMP117 I1 dont le préambule identique est
contredit par les relations présentes dans le contexte : sa correction
versionnée est conservée dans l’erratum TMP117. Ces corrections de relecture
ne changent aucun oracle, paramètre, code ou résultat natif.


## EV4B-I3-D01 — générateur 4B et preuves jusqu'à la réponse, I3/F07 (8 novembre 2026 UTC)

**Statut :** choix mis en œuvre ; résultats et limites exclusivement dans le [bilan I3](reports/grounded-4b-results-2026-11-08.md). **Référence de départ :** `3956491a2d7f1f16cefebfe79e92c638b6662c10` ; [protocole](reports/grounded-4b-protocol-2026-11-08.md) et [addendum F07](reports/grounded-4b-addendum-2026-11-08.md) fixés avant leurs essais respectifs.

**Choix :** garder Qwen3-4B Q4_K_M comme seul générateur de ce lot, avec famille et taille contrôlées avant envoi documentaire. Le modèle organise uniquement les références du catalogue vérifié. Conservation des notes et provenances, registre avant génération, calculs par code et vérification du rendu avant publication empêchent l'ajout de prose libre du modèle ; ils ne certifient pas toute interprétation sémantique ni l'exactitude de l'OCR initial.

**F07 :** une voie lexicale vide peut être reprise une fois avec les alias techniques statiques existants, sans élargissement du périmètre, des plafonds ou des identifiants. Une condition de température explicitement attachée à une plage d'alimentation reste une condition, dont la valeur doit être présente dans chaque relation source. Les questions de température et les demandes mixtes gardent leurs contrôles distincts.

**Conséquences :** ablation du repli, positifs, abstentions et erreurs restent évalués séparément ; aucun refus supplémentaire ne vaut amélioration à lui seul. Les publications de méthode référencées dans [SOURCES.md](SOURCES.md#ev4b-i3--méthode-et-preuves-i3f07-8-novembre-2026-utc) motivent les essais, sans servir de preuve de benchmark local, de qualification métier ou de recette globale.


## EV4B-I4-D01 — préserver les preuves utiles aux deux budgets (8 novembre 2026 UTC)

**Statut :** décision implémentée, essais ciblés exécutés ; transfert et qualification globale suivis dans le [bilan I4](reports/production-4b-results-2026-11-08.md).

La sélection par rang perdait une propriété minoritaire pourtant retrouvée. Après correction de cette frontière, deux tests ont montré une seconde perte lors du budget de contexte. Le choix retenu est une sélection monotone des relations réellement justifiées, puis un préfixe de preuves non redondantes, sans relever les caps. Les variantes de condition et les divergences restent distinctes. Une perte faute de place entre dans le registre de réponse ; les informations hors question ne sont pas comptées comme des obligations manquantes.

Les listes PDF utilisent les marques écrites et leurs dépendances exactes. La voie structurée peut intégrer une puce au bloc ; ce bloc reste entier, sans coordonnées reconstruites pour le glyphe. Les relations de voisinage seules restent insuffisantes. La grammaire qualitative FR/EN reste bornée et les rôles inconnus restent inconnus, y compris lorsque des nombres concordent.

Conséquences : davantage de réponses simples peuvent être produites sans réserve globale inutile et sans modèle ; les questions hors grammaire, les dépendances tronquées ou l'insuffisance de preuves demeurent partielles. Ce choix ne constitue pas une preuve générale d'implication sémantique. Les oracles de transfert sont réservés jusqu'au gel du code ; aucun réglage produit ne sera fait sur leurs sorties.

## EV4B-I4-D02 — corriger le crash OCR sans changer les lectures attendues (8 novembre 2026 UTC)

**Statut :** backport exact implémenté et ablation native exécutée sur Linux x86-64 ; redistribution et cible Windows non qualifiées.

Tesseract 5.4.0 s'arrêtait par SIGFPE pendant l'OSD d'un raster de test exact. Le mode de produit scalaire générique reproduisait le même arrêt. Le correctif amont `dac6b18a4764d13d670e7f304bbdb80f756b8431` évite le dépassement flottant lorsque la liste de prototypes est vide. Il a été repris exactement, avec hashes avant/après, sans supprimer les exceptions flottantes, modifier tessdata ou imposer 0° par défaut.

La construction initiale et son binaire sont conservés. Une ablation incrémentale a recompilé un objet, `normmatch.cpp.o`, et réutilisé 223 objets, avec options, compilateur et Leptonica inchangés. Le premier contrôle du harnais a refusé à tort deux fichiers de dépendances Make régénérables ; cet échec est conservé. Une reprise vérifiée, sans recompilation, a exécuté la sonde unique : mêmes pixels et modèle, exit 0 et angle explicite au lieu de SIGFPE. Les sept intégrations OCR et le contrôle de police passent ensuite, avec assertions inchangées, contre cinq échecs et trois réussites avant. Les deux scans de transfert restent une gate distincte.

Conséquences : tout nouveau build source applique le correctif verrouillé et son manifeste est vérifié avant réutilisation. L'ancien binaire n'est pas remplacé silencieusement ; son SHA distinct invalide normalement le cache d'extraction. Le helper Debian 13 utilise des outils et en-têtes vérifiés dans un préfixe utilisateur, sans droits administrateur ni modification globale du poste. Une construction complète corrigée et un binaire redistribuable ne sont pas déduits de cette ablation incrémentale.


## EV4B-I4-D03 — factorisation exacte des traces de pages (8 novembre 2026 UTC)

**Statut :** implémenté et contrôles ciblés exécutés avant qualification finale.

Les deux requêtes PDF de référence se sont arrêtées avant génération par `trace_budget_exceeded` dans le mode `full` de la campagne native (8 Mio). La géométrie complète d'une même page était recopiée dans chaque bloc : 93,27 % d'un événement de recherche INA provenaient de cette répétition. Le défaut concerne cette capture complète ; il ne prouve pas un échec identique dans le mode applicatif par défaut `hashes` (quota de 2 Mio).

Le choix retenu factorise sans perte les dictionnaires de page répétés à l'intérieur d'un événement. Les petits événements restent au format v1. Au format v2, un registre local par SHA et des chemins typés explicitent chaque occurrence ; aucune référence externe ni marqueur documentaire n'est interprété. La chaîne stockée est vérifiée avant reconstruction, puis la taille et le SHA du payload original. Les octets HTTP originaux et le contenu du prompt restent inchangés.

Les quotas physiques ne changent pas. Les nouvelles bornes logiques de décodage sont 32 Mio par événement et 64 Mio par trace, 1 048 576 et 2 097 152 nœuds respectivement, profondeur 64, 4 096 références et 512 pages uniques. Elles préviennent une expansion non bornée ; elles ne mesurent pas le pic mémoire Python. La factorisation commence à 256 Kio, exige un gain de 4 Kio et conserve les mêmes échecs fermés avant envoi au modèle.

La reproduction synthétique a échoué avant correction ; les contrôles ciblés finaux comprennent 121 réussites avec les tests historiques de rejeu et de terminaux. La conversion hors ligne de la trace INA conserve ses sept payloads exactement, de 7 902 770 à 735 199 octets. Elle ne remplace ni l'échec primaire ni une nouvelle réponse native ; le dernier gel et les essais de bout en bout relèvent du bilan I4.


## EV4B-I4-D04 — refuser la qualification sur une relation documentaire fausse (8 novembre 2026 UTC)

**Statut :** décision de qualification appliquée au candidat gelé ; aucune diffusion de production qualifiée.

La relecture des sources originales du transfert identifie une association de colonne fausse dans H03 : une valeur typique devient une valeur minimale dans l'extraction et cette relation est publiée. Les hashes, la chaîne de provenance et les spans cités sont valides. Ils attestent l'intégrité de l'extraction, sans certifier l'interprétation du tableau original. L'abstention sur une autre valeur non fournie par le document ne rend pas cette affirmation correcte. Le critère I4-D01 est donc non satisfait.

Le choix est de conserver le résultat primaire et le gel, de documenter l'échec sémantique et de poursuivre les vérifications indépendantes déjà prévues. Aucun statut interne `covered`, test unitaire réussi ou taux de citations présentes ne remplace la comparaison entre affirmation et passage original. Les scores stricts, la complétude par fait, les erreurs techniques et les abstentions restent distincts. Cela rend notamment visible H04 : son verdict strict échoue dans les deux bras, mais la réponse candidate perd une plage d'alimentation présente dans la référence et dans son propre contexte.

Les nouveaux besoins de preuve portent sur la couverture réelle du corps des pages, l'association géométrique des cellules aux colonnes et sous-lignes, et la conservation des propriétés demandées jusqu'au plan et au rendu. Ils restent non résolus dans ce gel. Une nouvelle correction devra utiliser des cas de développement distincts et une qualification renouvelée ; les sorties de ce transfert ne servent à aucun réglage produit pendant cette campagne. Les limites de ressources, le générateur 4B et les critères préalables ne sont pas assouplis.

**Preuves :** [bilan I4](reports/production-4b-results-2026-11-08.md), [protocole figé](reports/production-4b-protocol-2026-11-08.md), revues conservées du transfert et comparaison des deux extractions. Cette décision porte sur la qualification ; elle ne prétend pas qu'un mécanisme de diffusion en production a été exécuté.


## EV4B-I5-D01 — priorités de confiance et séparation de la preuve

**Date :** 8 novembre 2026, avant modification produit. **Statut :** décision d'implémentation, validation à exécuter. **Sources :** EV4B-I5-S01/S02/E01 ; [protocole préalable](reports/trust-4b-protocol-2026-11-08.md), critères I5-D01 à D09.

**Contexte :** les contre-exemples I4 montrent qu'une citation textuellement exacte peut conserver un rôle de colonne faux ou une erreur OCR ; une plage présente au contexte peut être perdue au rendu. Le système doit contrôler les liens qui justifient chaque affirmation et l'intégralité des besoins répondables.

**Choix :** conserver Qwen3-4B et les caps ; ajouter une preuve géométrique des tableaux et une couverture du corps de page, un contrat borné d'obligations composées avant génération et leur conservation après plan, des segments de source utiles avec dépendances, puis des témoins de lecture OCR et un blocage local des relations ambiguës. Le builder recharge les métadonnées depuis la version DB autorisée et revalide les liaisons ; les hits de recherche ne font pas autorité. Les métadonnées existantes suffisent, aucune migration SQL prévue. La route déterministe reste possible lorsque toutes les obligations sont établies. Une analyse non prise en charge ne doit pas déclarer le fait absent des sources.

**Validation :** témoins de développement anciens et génériques, ablations bornées, extractions et réponses natives puis transfert nouveau figé sans retouche produit après ouverture ; fidélité et utilité mesurées ensemble. Le préparateur d'oracles ne modifie pas le produit. Un accord OCR n'est pas une preuve universelle de vérité ; les limites de reconnaissance non résolues restent explicites. **Conséquences :** les anciennes extractions dépourvues de preuve suffisante peuvent nécessiter une réingestion pour de nouvelles relations quantitatives ; leurs originaux/citations historiques restent conservés. Aucune diffusion de production autorisée par le seul commit. **Retour arrière :** rétablir les sources de référence et réindexer dans une nouvelle génération ; ne pas écraser les anciennes révisions/citations.


## EV4B-I5-D02 — préserver les conditions hors cellules et les unités explicites

**Date :** 2026-11-08 20:37 UTC, avant extension. **Constat de développement :** des conditions générales de tableaux sont des blocs voisins distincts ; une bonne attribution Min/Typ/Max ne suffit pas si ces conditions disparaissent. Le registre d'unités ne reconnaît pas ns ni la capacité d'une charge. **Décision :** témoin géométrique borné des fragments conditionnels exacts avec en-tête/qualificateur explicite, identités et offsets, revalidé depuis les blocs de la révision et dans le scope. Le paquet conserve atomiquement les conditions nécessaires dans son budget ; une proximité seule ne prouve pas une association. Tout assemblage de texte natif doit provenir de glyphes réellement mappés, avec texte parseur conservé, sans correction symbolique présumée. Extension SI limitée à ns et F/pF/nF/µF (EV4B-I5-S03) ; aucun changement du modèle, du contexte, du délai ou de la réserve mémoire.

## I5-D03 — générateur unique à tous les points d’entrée et ressources bornées (8 novembre 2026 UTC)

**Contexte :** les campagnes explicites sur enhanced-4b ne prouvaient pas les defaults API/CLI, qui sélectionnaient encore 2B ou le 4B historique sans contrôles. La revue a aussi observé une allocation cartésienne des obligations avant budget de tokens et un retour précoce avant contrôle du store dans le nouvel import.

**Décision acquise :** profil unique Qwen3-4B Q4_K_M à la génération, garde stricte avant démarrage, chemins absents refusés, vue vérifiée et contexte final recompté. Catalogue et distribution uniques, modèles auxiliaires non génératifs conservés, anciennes configurations réservées à la maintenance/aux archives. Provisionnement explicite du GGUF et du tokenizer depuis leurs références déjà verrouillées, import officiel puis vérification du store après arrêt du service possédé ; pas de téléchargement au démarrage documentaire.

**Bornes :** critères préalables dans les addenda points d’entrée et ressources, distincts du protocole gelé. 256 obligations /65 536 caractères cumulés de clauses avant allocation ; erreur explicite de complexité, aucune troncature présentée comme complète. Harnais direct supervisé à 1 500 s comme HTTP, pour les deux bras ; délais produit inchangés.

**Conséquences :** les tests des anciens démarrages migrent vers un profil renforcé valide tout en préservant leurs assertions de ressources/arrêt/intégrité ; les contrôles de maintenance gardent leurs archives. Le filtre de kit et les tests d’import ne qualifient pas une nouvelle installation Windows/aarch64. La vérification finale doit conserver ses échecs et limites, sans promotion automatique en production.


## I5-D04 — migrations explicites et grammaires bornées, 08/11/2026

**Contexte observé :** un catalogue nominal contenant un seul modèle rendait
vide la différence entre profils et pouvait conserver l'ancien générateur lors
d'une dérivation ; le premier import hors ligne exigeait le manifeste qu'il
devait justement créer ; le port temporaire fixe pouvait contredire le profil.

**Décision :** la migration explicite adopte les paramètres et contrôles du
profil renforcé, conserve les autres réglages de l'utilisateur et refuse les
chemins persistants relatifs ou absents dont l'origine serait ambiguë. Les deux
validateurs sont chargés depuis les seuls fichiers vérifiés avant copie. Le
provisioning hors ligne peut importer le GGUF déjà vérifié localement ; le port
choisi est distinct des ports API/Qdrant déclarés, et un port occupé reste un
refus. Aucun service utilisateur n'est arrêté pour libérer ce port. Les tests
avec doubles ne sont pas une preuve d'installation fraîche native.

**Non-régression des tables :** les intégrations réelles ont montré que le
contrôle de géométrie Min/Typ/Max rejetait aussi les tableaux ordinaires à trois
colonnes libellé/valeur/unité. L'extension autorise seulement leurs trois
ancrages littéraux, uniques, sur la première bande géométrique. « Valeur »
établit une quantité sans rôle statistique ; « typique », « nominal » ou une
borne restent à justifier explicitement. Les assertions historiques de table,
de localisation et d'état `ready` ne sont pas abaissées.

## I5-D05 — accord OCR et diagnostic lexical, 08/11/2026

**Contre-exemple de développement :** deux appels OCR et l'ancien contrôle de
croix étaient d'accord sur un signe « + » alors que le raster exact montre
« ± ». Le contrôle complémentaire observe désormais les bandes horizontales,
y compris lorsqu'elles se touchent, et exige de la place sous le signe. Les
anciennes attestations de signe ne sont pas promues par le nouveau contrat :
`leading-plus-raster-v2` est requis. Le texte OCR original reste inchangé ; la
donnée douteuse devient indisponible à la publication. L'ablation sur les mêmes
pixels bloque le mauvais signe et conserve deux signes positifs réels. Elle ne
prouve pas la correction de toutes les formes OCR.

Le diagnostic d'absence de recouvrement lexical des identifiants conserve son
code historique et sa métrique, mais précise son périmètre
`lexical_overlap_only` : il ne juge pas les cellules, relations et calculs
vérifiés séparément. Il ne doit pas contredire une réponse déterministe étayée.
Les trente contrôles primaires, exécutés avant cette clarification, gardent
leurs observations originales ; deux plans adverses non exercés par la nouvelle
route restent des échecs de leur critère figé.

## I5-D06 — relecture OCR sans agrandissement et repère local du tableau, 08/11/2026

**Observation :** dans l'intégration du tableau tourné à 90°, l'agrandissement
du même raster abaisse la confiance de « °C » à 0,75387695, alors que la première
lecture atteint 0,9462899. L'ablation bornée sur ces mêmes pixels donne 0,94908302
sans agrandissement ; changer PSM 6 en PSM 7 n'apporte aucun changement observé.
Les quatre essais, les rasters et les paramètres sont conservés dans le reçu
privé `degree-confidence-ablation.json`. Cela ne constitue pas une qualification
générale de l'OCR.

**Décision :** conserver PSM 6 et le seuil minimal 0,8 ; permettre une seule
relecture à facteur 1 uniquement si la lecture agrandie à facteur 2 présente
déjà un accord littéral et géométrique bijectif et si son seul défaut est une
confiance valide mais insuffisante. Aucun désaccord, signe ambigu, score invalide
ou défaut de la première lecture ne peut déclencher ce rattrapage. Les deux
lectures candidates restent enregistrées, leurs dimensions et hashes sont
recontrôlés, et leurs coordonnées reviennent au même repère PDF physique. Un
nouveau désaccord reste incertain. L'appel et ses pixels consomment les plafonds
existants de 32 appels et 13 millions de pixels par région ; aucun seuil ni
budget n'est augmenté.

**Table tournée :** le repère utilisé pour attribuer lignes et colonnes doit
suivre la correction d'orientation réellement observée et liée à la région,
au raster et à la page. Les coordonnées publiées restent celles du PDF. Un
témoin absent, contradictoire ou ne correspondant pas aux données persistées
ne peut justifier une relation. Les tests purs et les huit intégrations OCR
réelles doivent confirmer séparément ces deux corrections.


## I5-D07 — diagnostic conditionnel et fragments de lignes, 09/11/2026

**Constats de développement :** le candidat de phase 5 refuse correctement
l'extrapolation H03 mais ne cite pas la plage garantie qui justifie sa limite.
Dans SCAN2, le bandeau de conditions est réparti en treize blocs OCR alors
qu'il occupe deux lignes visuelles ; le plafond de huit pièces le rend
indisponible. Une sonde distincte de vingt-quatre lectures, segmentées et
conservées, ne récupère pas correctement les unités et indices sensibles.
Elle n'autorise donc aucune substitution de symboles ni promotion de lecture.

**Décision :** un passage présentant une plage explicitement garantie peut
justifier la limite d'une condition demandée hors de cette plage. Il ne
couvre jamais la grandeur recherchée ni une valeur hors plage. Le lecteur
reconnaît l'espace typographique de l'unité `° C` tout en conservant le texte
et les offsets originaux. Les inégalités, amplitudes ±, approximations,
restrictions du passage complet, ambiguïtés de sujet et qualité insuffisante
interdisent ce diagnostic quand leur sens n'est pas établi. La relecture
indépendante a trouvé puis fait corriger deux contre-exemples avant gel.

Les fragments d'un bandeau peuvent être regroupés en pièces de ligne sous
un format v2 explicite si le repère, la bande verticale commune, l'ordre
horizontal et l'espacement le permettent sans ambiguïté. Chaque fragment
garde son identifiant, son hash, ses offsets, sa page et son rectangle ;
aucun bloc de texte artificiel ne devient une source. La reconstruction est
refaite depuis les blocs autorisés de la révision, puis chaque fragment subit
le contrôle de lecture et de périmètre avant publication. Les maxima restent
huit pièces, 256 blocs examinés et 4 096 caractères. Le format antérieur est
conservé à l'identique quand il satisfait déjà le plafond.

**Portée de preuve :** ces corrections sont vérifiées sur des témoins de
développement et des contre-exemples synthétiques. Le regroupement de lignes
ne répare pas les lectures OCR incertaines de SCAN2 et ne clôt pas I5-D04.
La nouvelle ingestion impose des extractions complètes neuves dans la phase 6.
Les résultats natifs, les limites et les revues restent dans les rapports
[de preuve](reports/trust-4b-evidence-2026-11-08.md),
[d'ingestion](reports/trust-4b-ingestion-2026-11-08.md) et
[de développement](reports/trust-4b-development-review-2026-11-09.md).

## I5-D08 — reprise du harnais sans réécriture des primaires, 09/11/2026

Le bloc candidat B de phase 5 échoue avant démarrage avec un port indisponible.
Sa cause historique exacte reste inconnue. Un contre-exemple de socket
distinct démontre que la sonde ordinaire du harnais peut refuser un port en
`TIME_WAIT` que le helper du runtime peut réutiliser. Le harnais adopte ce
helper existant ; les écouteurs actifs restent refusés et aucun service
étranger n'est arrêté. Les budgets de cas, de bloc et du modèle ne changent pas.

Le reçu initial et les questions non exécutées restent au dénominateur de
phase 5. La phase 6, le réservé v3 et HTTP v4 sont des préparations distinctes,
sans nouvelle tentative primaire implicite. Les portes code finales passent
avant l'ouverture du réservé pour permettre la correction de régressions
logicielles sans exposition aux oracles. Cet ordre, déclaré préalablement,
ne change aucun critère du protocole. Voir le
[rapport du harnais](reports/trust-4b-harness-recovery-2026-11-09.md) et
l'[addendum d'ordonnancement](reports/trust-4b-final-blocks-addendum-2026-11-09.md).

## I5-D09 — cadres de source bornés et réserves répétées, 09/11/2026

La phase 6 conserve trois erreurs `trace_write_failed` et une omission de
réserve dans L13. Le contrôle hors moteur des charges H06/H08 établit un
dépassement reproductible de la limite de nœuds lorsque les diagnostics OCR
complets d'une page sont répétés dans chaque fragment. Le classement de ce
contrôle est simulé et ne reconstitue pas le classement natif disparu.

Les fragments transportent désormais un cadre de localisation explicite.
Les diagnostics complets restent en base et dans l'accès de page ; leur JSON
exact est identifié par hash lorsqu'ils sont omis de ce cadre. Les lecteurs
d'autorité recontrôlent toujours les enregistrements complets. Aucune limite
de trace ou de mémoire n'est augmentée, aucune preuve source n'est supprimée.

Une restriction suivante peut être rattachée au même sujet nominal répété,
dans une grammaire littérale bornée. La revue trouve puis fait corriger les
faux rattachements entre deux points de température ou deux composants nommés
dans leurs prédicats. Seule une négation simple, explicitement limitée à un
contexte distinct établi, est écartée. La grammaire de conditions numériques
existante est partagée sans changement avec les obligations ; les équivalences
d'unités utilisent les conversions décimales déjà contrôlées. Les restrictions
exclusives, globales ou ambiguës restent dans l'enveloppe. Les contre-exemples,
échecs et limites figurent dans le
[rapport des frontières de source](reports/trust-4b-source-boundaries-2026-11-09.md).

## I5-D10 — sujet explicite de page et sections sœurs de tableau, 09/11/2026

Les lignes H07 contiennent les valeurs et conditions, mais aucun sujet local.
Un nom de fichier ne peut combler cette absence. Pour un tableau PDF revalidé,
le catalogue peut utiliser un en-tête de page autonome contenant exactement un
identifiant explicite : page entière autorisée, génération/révision/texte/hash
recontrôlés en base, en-tête unique au-dessus du corps et du tableau dans le
repère affiché, qualité native ou corroborée, absence de sujet local concurrent.
Cet en-tête doit déjà être retenu dans le catalogue et devenir une dépendance
citée ; aucune recherche supplémentaire n'est déclenchée pour contourner le
budget. Une portée tronquée, un témoin ambigu ou un contexte concurrent refuse
ce rattachement. Le nom du fichier ne fournit plus le sujet d'un tableau PDF
revalidé. Les autres voies conservent leur contrat antérieur.

La relecture du catalogue H07 découvre ensuite qu'une ligne de section reçoit
la section sœur précédente comme parent. La section courante reste vérifiée
par ses glyphes et sa géométrie ; seule cette fausse dépendance est retirée.
Les lignes de données continuent d'exiger leur section propre, les en-têtes et
leurs autres dépendances. Aucun état de qualité n'est promu directement.
Le rejeu hors moteur reconstruit les annotations depuis la base en conservant
exactement les spans retenus. Son résultat positif ne remplace pas l'échec
natif de phase 6 et doit être confirmé par le suivi natif suivant.

## I5-D11 — sujet de prose et dépendance de citation, 09/11/2026

La phase 7 laisse H06 et H08 sans sujet admissible malgré leurs passages et
l'en-tête imprimé présents dans le catalogue. Le témoin de page peut désormais
s'appliquer à un paragraphe ou item PDF complet, natif ou corroboré, revalidé
depuis la même révision et autorisé dans une page entière. Les identifiants
locaux gardent priorité ; un contexte concurrent ou un tableau ne peut être
contourné par cette voie de prose. Le nom de fichier ne fournit plus le sujet
de ces blocs PDF revalidés.

Un titre imprimé complet peut aussi fournir son identifiant initial explicite
et unique. Il doit déjà être retenu, dominer le corps dans le repère vérifié et
ne présenter aucune autorité concurrente. Le texte complet, son hash, ses
coordonnées, sa qualité et sa révision restent recontrôlés ; seul le segment
d'identité utilisé est ajouté à la citation. Un en-tête composite peut révéler
un conflit, mais ne devient pas une autorité positive par cette règle. Aucun
fragment supplémentaire n'est récupéré, aucun plafond n'est contourné.

Lorsqu'un passage admis emprunte cette identité, sa sélection impose la
dépendance exacte dans la réponse. La restitution et son budget traitent les
deux éléments ensemble ; le contrôle final refuse la valeur privée de son
témoin. Cette fermeture n'ajoute pas un nouveau fait diagnostique au plan et
ne s'applique pas à un fait qualitatif autonome qui n'emprunte pas le titre.

Le contrôle hors moteur rétablit H06/H08 et INA226, mais conserve une régression
TMP117 : des éléments de navigation OCR incertains et une ligne native de
révision sont classés comme corps au-dessus du titre. L'original permet
d'identifier le pictogramme, sans fournir une règle structurelle générale qui
autorise à écarter toute la bande. Aucune exception de texte, de fabricant ou
de corpus n'est introduite. Le refus TMP reste un échec de complétude à mesurer
dans le suivi natif 8 ; les réussites de phase 7 restent historiques.

Cette décision ne change ni la grammaire des valeurs, ni les règles de garantie,
ni les critères de réception. La revue, les contre-exemples et les résultats
sont conservés dans le [rapport des preuves](reports/trust-4b-evidence-2026-11-08.md)
et le [bilan I5](reports/trust-4b-results-2026-11-08.md).


## I5-PJ-D01 — qualifier l'opérande et la polarité des conditions, 09/11/2026

**Décision :** retenir les contrôles bornés de relation numérique et de points
exclus, avec conservation des littéraux. **Référence :** `fe4693da` ;
[protocole fixé avant code](reports/trust-i5-pj-protocol-2026-11-09.md),
[étude des sources primaires](reports/trust-i5-pj-research-2026-11-09.md) et
[bilan des essais](reports/trust-i5-pj-results-2026-11-09.md).

Le défaut reproduit porte sur la relation, alors que le nombre et la citation
sont présents : une borne est admise comme valeur exacte ; une exception est
admise comme point d'application. Les opérateurs et qualificatifs reconnus
restent liés à leur opérande. Un point exclu reconnu par cette grammaire ne fournit pas un point positif,
et contredit l'appui au même point canonique. Les clauses originales conservent
les unités et leur casse. Aucune valeur issue du corpus n'est codée dans la
règle. Les extraits utiles restent publiés avec la limite correspondante.

Les ablations de développement attribuent séparément le gain aux deux gardes.
Sur le jeu final, les faux appuis exacts passent de 9/12 à 1/12, à couverture
positive inchangée (9/12) et 28/28 littéraux préservés. Le bénéfice borné justifie
la conservation du correctif. **L'objectif zéro faux appui n'est pas atteint :**
H24, « à l'exception de », n'est pas reconnu. Il n'y a aucun réglage après
ouverture du final. H06 et les comparaisons H11/H12 gardent leurs faux rejets.
Ces jeux synthétiques, annotés et relus par des agents distincts, ne valent
ni annotation experte humaine ni transfert industriel.

La comparaison algébrique de bornes et la compréhension générale des
exceptions sont différées. La correction du produit cartésien sujet/document
nécessite ses propres contre-exemples. Le retrieval reste inchangé : les
passages nécessaires étaient déjà présents dans les défauts reproduits ;
aucun gain lexical/dense/hybride ou de reclassement n'est revendiqué. Une
campagne dédiée devra étudier rappel, bruit, ordre, découpage et budget sur un
corpus représentatif. L'étude HalluGuard ne conduit pas à installer ses poids
spécialisés : Qwen3-4B Q4_K_M reste le seul générateur. Les contraintes de
mémoire, de contexte et de délai ne sont pas augmentées.

Le complément est livré avec ses échecs mesurés. Il ne clôt ni les exigences
historiques I5, ni la qualification des installations et plateformes.


## I6 — portée littérale et séparation des axes de comparaison

**Date :** 9 novembre 2026 (UTC). **Statut :** choix implémentés, qualité
de développement mesurée ; coût et qualification finale encore ouverts.
**Sources :** [protocole préalable](reports/trust-i6-relations-protocol-2026-11-09.md),
[R1](reports/trust-i6-relations-r1-2026-11-09.md), [R2](reports/trust-i6-relations-r2-2026-11-09.md)
et [complément R1b](reports/trust-i6-relations-r1b-2026-11-09.md).

La décision porte sur des formes explicites FR/EN : isoler uniquement les
prédicats dont l'indépendance est établie localement, garder leurs négations,
exceptions et dépendances, et conserver les citations complètes. La comparaison
de sujets recherche chaque sujet dans le périmètre autorisé ; les obligations
par document sont rétablies quand la question les exige. Un rôle ou sujet
non établi reste diagnostique et ne fournit pas un opérande.

Les 48 cas de développement passent après corrections ; le p95 de 319,59 ms
dépasse le seuil préalable. Le choix n'est pas présenté comme une qualification
finale, une compréhension sémantique générale ou un gain de recherche.
Le générateur 4B, le profil et les budgets sont conservés ; les répétitions
de calcul et la route partielle sont le prochain travail autorisé.


## I6 — reprise des conditions communes et des identités techniques

**Date :** 9 novembre 2026 (UTC). **Statut :** correctifs ciblés vérifiés.
**Référence :** `250a7d209aac7deb1dfb3705ae47167c56136e80`.

Une condition technique conserve sa casse et ses symboles. Une condition
commune verbale ou numérique s’applique à chaque grandeur coordonnée seulement
si sa portée est délimitée dans la question originale ; une portée tronquée
reste un diagnostic sans opérande admis. Le budget qualitatif compte tous les
documents et sujets avant allocation, sans changer son plafond. Ces choix
sont retenus après reproduction sur la révision publiée, 50 nouvelles
régressions et 526 contrôles voisins. Sources, résultat rouge, reprises et
limites sont dans le [rapport de reprise](reports/trust-i6-recovery-scope-2026-11-09.md).
Le point de reprise ancien sert de piste ; aucun code ni PASS perdu n’est
présenté comme récupéré. Les corrections Linux historiques sans défaut sur
la révision courante ne sont pas transposées.

## I6 R3 — limiter la sélection déterministe et le travail répété

Le contrat réutilise ses relations uniquement pendant un appel à `assess`. Une
sélection réduite, la publication et le contrôle après rendu réanalysent leurs
propres preuves. Aucun cache transversal, modèle supplémentaire ou plafond
relevé n’est introduit.

La nouvelle route partielle exige un diagnostic numérique fermé, des sources
complètes et toutes leurs dépendances. Les incertitudes de liaison, de notes,
de qualité ou de groupe empêchent cette route même si `ambiguous` est vide.
La première suite complète a révélé cette frontière sur six cas historiques ;
ils restent inchangés et deux reproductions supplémentaires sont ajoutées.

Les recettes natives historiques gardent leurs dénominateurs et leur quota
d’appels. Les deux témoins directs et le parcours HTTP supplémentaires sont
figés avant exécution, séparément. Le FINAL historique reste indisponible.

Source : [rapport R3](reports/trust-i6-r3-2026-11-09.md) et reçus liés.

## I6 — recette native et validation de l’enveloppe API

Le premier bloc natif de reprise conserve ses 11 résultats, l’erreur de
préparation N_I6D35 et les six positions non exécutées. Tous ses processus
possédés sont arrêtés. Il n’est pas reclassé en campagne réussie.

La recette v2 valide les enveloppes avant matérialisation et emploie le mode
question pour une comparaison explicite de sujets dans un document. Le
préparateur garde les validations API, les textes et les annotations ; seuls
le mode N_I6D35 et les métadonnées de version changent. Les originaux et
extractions existants sont réutilisés après vérification de leurs empreintes.

Source : [incident et correctif](reports/trust-i6-native-api-mode-repair-2026-11-09.md).

## I6 — bilan natif v2 et réserves conservées

Le candidat `6394f62` est exécuté sans modification sur huit blocs isolés.
Les 18 positions originales produisent 18 réponses, dont deux diagnostics
de conflit avec réserve de portée ; la référence produit 13 réponses et
cinq erreurs mémoire. Les 29 littéraux/citations candidat sont conservés.
Le seul échange 4B candidat original n'atteint pas le quota initial de deux.
Les suppléments directs et HTTP restent séparés et ne le remplacent pas.
Le verdict historique HTTP candidat reste FAIL à cause de deux contrôles
qui requièrent cet échange absent ; les contrôles de versions restent acquis.
Les échecs d'explicitation de propriété et les métadonnées rejetées sont
consignés pour un nouveau lot. Les budgets ne changent pas, le FINAL48 manque
toujours et aucune qualification globale n'est attribuée au bilan.

Source : [bilan figé et preuves](reports/trust-i6-native-v2-2026-11-09.md).

## I6R-06 — séparer diagnostic, qualificatif lexical et preuve du rendu

**Date de session :** 9 novembre 2026 UTC. **Statut :** implémenté, validation du complément en cours. **Référence :** `0574f4e` et modifications locales I6R-06.

Les constats natifs v2 restent historiques. Le diagnostic de conflit n'affirme pas de condition commune non établie. Les obligations manquantes sont nommées depuis le contrat, avec des libellés contrôlés et le contexte documentaire utile. La portée lexicale des qualificatifs est distincte de la portée de preuve : une négation dominante continue de rendre la relation inadmissible. Le registre rendu est conservé après validation dans la trace privée, sous les mêmes modes et quotas.

Le nouveau I6R06-F48 est annoté et gelé par un évaluateur distinct ; il ne remplace pas le FINAL48 perdu. Les auteurs n'y accèdent qu'après gel du candidat, sans modification après ouverture. Le modèle, les budgets, la base, les scopes et les citations restent inchangés. Référence du lot : [protocole, critères et limites](reports/trust-i6-diagnostics-protocol-2026-11-09.md).

## I6R-06 — bilan figé et nouveau lot de pertinence I7

**Date :** 10 novembre 2026 UTC. **Statut :** décision appliquée. **Référence :** `522d868`.

Le nouveau final I6R06 conserve 47/48, contre 39/48 sur sa référence, avec
68/68 littéraux/citations et sans régression stricte. F05 reste un échec de
pertinence d'une relation contextuelle réellement citée, pas une valeur
inventée. Le code et l'oracle I6 ne sont pas modifiés après ouverture.
Le correctif de ce défaut relève du protocole I7, avec un nouveau jeu réservé
et des preuves distinctes. Les limites du corpus historique et de diffusion
restent ouvertes ; la recette R4 ne requalifie pas les campagnes antérieures.

Source : [bilan I6R-06](reports/trust-i6-diagnostics-results-2026-11-10.md) et
[protocole I7](reports/trust-i7-property-protocol-2026-11-10.md).

## I7 — reprise, identité de mesure et conservation, 6 décembre 2026

La référence du chantier est `enhanced_version`, reprise à `9930d5b`. Les branches
ont été lues dans le dépôt et sur GitHub ; le dernier plan publié ouvre I7.
L’absence de branche API distante n’autorise ni migration d’architecture ni
changement de générateur : Qwen3-4B Q4_K_M reste imposé avec ses budgets.

La propriété demandée doit être liée à sa grandeur. Les conditions de mesure
conservent leur identité complète ; la présence d’une autre variable dans une
exception ne prouve pas sa disjonction. Les citations intégrales et leurs offsets
restent des preuves à conserver, même si une relation n’est pas admise pour répondre.
Les corrections, contre-exemples et contrôles positifs sont des données de développement.

Le FINAL16 I7 reste réservé. Sa conservation durable et la protection du lanceur
contre une référence localement modifiée ne valent pas autorisation d’ouverture.
Le [paquet et sa procédure](reports/artifacts/i7-evaluation-2026-12-06/README.md)
exigent les contrôles de développement, quatre positions natives par bras,
le moteur réel lorsqu’appelé, les arrêts et identités vérifiés avant libération.
Les ressources indisponibles ne conduisent à aucun remplacement du moteur ni
abaissement de réserve.

La documentation de référence décrit le produit ; les états datés restent dans
le plan, le journal et les rapports. Les anciennes références sont archivées
intégralement. La QA Firefox de cette reprise utilise une API et Qdrant réels
avec le moteur absent : elle prouve les parcours et refus observés, sans
qualifier la génération, l’extraction ou la qualité des réponses.

La reprise globale confirme que `point_is_excluded` doit rester l’autorité
directe unique de classification des exclusions. Les noms complets et leurs
offsets alimentent ce prédicat ; aucun second booléen ne doit court-circuiter
la garde ni rendre une ablation annoncée inefficace. L’oracle historique reste
inchangé et les résultats normaux sont vérifiés après cette centralisation.

La recette CI conserve le calcul local aux services du runner et n’utilise
aucun fournisseur d’inférence. Les seuls documents transférés sont les
originaux synthétiques connus. Le job n’ouvre pas le FINAL, n’élargit pas
les budgets et distingue une machine virtuelle de la cible physique D07.
Le bootstrap neuf et les tests qui y passent restent des observations de
CI ; leur succès ne ferme pas les recettes utilisateur et hors ligne.
Les critères d’exécution, la possession des processus et l’export borné
sont décrits dans le [protocole CI](reports/trust-i7-native-ci-2026-12-06.md).

Le refus des écritures de tests sous le compte réel reste applicable sur
un runner éphémère. `RUNNER_TEMP` ne constitue pas une permission générale
d’écriture : son emplacement sous `/home/runner` a été refusé au premier
essai. Le workflow place ses preuves dans un dossier privé de `/tmp` ;
le précontrôle résout les liens et lit la base des comptes avant le gel.
Aucun changement de la garde de tests ou de la variable HOME ne remplace
ce choix d’emplacement.
