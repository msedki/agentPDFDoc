# Préparation d’une démonstration Firefox nominale — 6 décembre 2026

## Statut et portée

Cette recette indépendante prépare une observation UI réelle sur un runner
GitHub Linux. **Elle n’a pas encore exécuté Firefox, importé le modèle ni produit
une vidéo nominale sur ce runner.** Les contrôles locaux ci-dessous sont des
tests de développement du harnais ; ils ne qualifient pas l’ingestion native,
la qualité des réponses ou I7. Aucun oracle réservé ni aucune position de la
recette I7 ne sont chargés par ces nouveaux scripts.

Le corpus est limité au DOCX public W3C/WAI déjà autorisé et publié :
`docs/assets/demos/2026-12-06/documents/w3c-table-header-row.docx`, 14 182 octets,
SHA-256 `9dd91304d70c43b66c6acade15d29c32c38eebd0ed8414dfe59d5eb9c0db7b16`.
La provenance, le copyright et la licence restent ceux de
`docs/assets/demos/2026-12-06/sources.json`. L’exemple W3C ne vaut pas approbation
de l’application par le W3C. Le document n’est pas modifié.

## Parcours prévu, preuves attendues

| Étape visible dans Firefox | Preuve distincte de l’image |
| --- | --- |
| Bibliothèque neuve et choix « Priorité aux imports » | Instance et origine loopback possédées ; liste documentaire initialement vide |
| Import du DOCX par le sélecteur de fichier | Réponse réelle HTTP 202, IDs document/version/job, empreinte de l’original relu par l’API |
| Suivi jusqu’à publication | Job exact `ready` ou `ready_partial`, génération publiée, extraction et unité OOXML `word/document.xml` |
| Lecture du tableau et périmètre explicite | Version et révision originales ; représentation DOCX consultée dans le lecteur réel |
| Recherche « Elm Street » | Réponse réelle du service avec périmètre transmis ; compteur d’inférences E5, collection Qdrant et publication SQLite/FTS |
| Question simple | « Que présente ce tableau et quels sont ses en-têtes ? Citez le document. » |
| Question composée | Relever First grade et Second grade pour Elm Street et Spruce Street, garder les associations et les limites |
| Citation puis retour | ID présent dans `done.citations` et dans `.answer-text`, résolution API exacte, élément DOCX cité ; restauration du document/version/unité/localisateur précédent |

Les deux questions restent dans **Question** : le mode **Comparer** requiert
deux à quatre documents et n’est donc pas adapté à ce périmètre d’un DOCX.
Les réponses, avertissements, événements SSE et statuts sont conservés tels
qu’observés. Aucun statut `covered` n’est imposé et aucune réponse attendue
n’est injectée. Une absence de citation effectivement publiée empêche de
déclarer le parcours nominal complet. Un bouton de source dans un avertissement
ne remplace pas une citation dans le texte de la réponse.

## Runtime et limites inchangées

`firefox_nominal_ci.py` réutilise `available_port` et `stop_owned` de
`run_grounded_native.py`, `PosixJob`, l’environnement assaini du superviseur,
les téléchargements/extractions vérifiés du runtime, le provisionnement natif
du 4B et la vérification de provenance du build web. Il n’appelle pas le pilote
I7. L’adoption temporaire des descendants par `PR_SET_CHILD_SUBREAPER` reprend
le contrat de possession du contrôleur CI existant et couvre les enfants
Firefox qui auraient créé une session séparée. Les processus préexistants sont
refusés ; aucune recherche de PID par nom ni aucun arrêt d’un service étranger.
Les zombies adoptés sont récoltés pendant l’attente, pas seulement à la fermeture :
un enfant peut attendre la disparition du PID d’un petit-enfant. Les leaders
possédés par `PosixJob` restent exclus de cette récolte anticipée pour réserver
leur identifiant de groupe jusqu’à l’arrêt.

Le profil reste `config/enhanced-4b.yaml` : Qwen3-4B **Q4_K_M**, E5 int8,
Ollama **0.35.0**, Qdrant **1.19.1**, calcul CPU. Seuls chemins, ports,
collection, manifeste d’instance et mode de capture de trace sont isolés.
Le passage explicite de `trace.mode: hashes` à `full` concerne ce document
public ; les plafonds des traces restent inchangés. Tous les budgets de contexte,
sortie, récupération et ressources sont comparés au profil original par test.

Les groupes provisionnés sont exclusivement `e5`, `qwen-tokenizer`
Qwen/Qwen3-4B, `qwen-4b-gguf`, `qdrant`, `ollama`. Aucun modèle de remplacement,
Docling PDF ou OCR n’est ajouté. Le téléchargement est une phase distincte ;
le lancement courant ne télécharge aucun modèle. La somme réserve hôte +
estimation initiale LLM exige 5 888 Mio disponibles au précontrôle. L’admission
du produit reste souveraine pendant les requêtes. Une mesure sur le runner ne
qualifie pas un poste natif de 16 Gio.

Les données et preuves sont sous un **répertoire direct `/tmp` neuf**, privé,
sans lien symbolique, nommé `agentpdfdoc-firefox-*`. `RUNNER_TEMP` est exclu :
il peut être situé sous le véritable compte du runner. Les quatre ports sont
18885, 11459, 6359 et 6360 ; un port occupé bloque la recette et n’est jamais
libéré par arrêt d’un autre service. Le stockage Qdrant, SQLite, les profils,
jetons et traces appartiennent à cette instance. Les poids verrouillés restent
dans le runtime du checkout éphémère.

## Vidéo et publication des observations

`record_firefox_nominal.mjs` utilise le Firefox fourni par Playwright **1.63.0**
du verrou web. Il conserve la capture WebM originale en 1366 × 768, ferme le
contexte avant de finaliser le fichier et écrit des sous-titres français SRT.
Le MP4 dérivé garde la chronologie entière et ajoute une bande de 104 pixels
pour les sous-titres. Aucun DOM n’est injecté, aucun appel réseau n’est intercepté,
aucune réponse n’est substituée. Le harnais compare les durées du WebM et du
MP4 pour refuser une vidéo tronquée. Il n’y a ni voix off ni remontage accéléré.

Les plafonds de harnais sont séparés des budgets du produit : 8 Mio par journal,
128 Mio par vidéo, 384 Mio de captures en cours, 320 Mio de publication et une
réserve disque de 2 Gio. La navigation est bornée à 2 100 s ; l’ingestion à
540 s et chaque question à 600 s. Ce sont des délais d’observation du harnais,
sans augmentation des délais du produit. Un échec conserve les observations
obtenues et interdit la déclaration nominale complète.

Le répertoire `public/` est une liste autorisée explicite : provenance et
reçus, images, vidéos, SRT, événements des questions, citations, traces chaînées
vérifiées, preuve d’index et manifeste de modèle. Les profils privés, jetons,
cookies, SQLite, stockage Qdrant et journaux bruts ne sont pas téléversés.
La collecte refuse un secret connu dans un fichier autorisé ainsi que les
liens symboliques, y compris dans un répertoire parent.
Pour déclarer le parcours complet, la collecte exige le WebM, le MP4, le SRT,
le reçu vidéo, le reçu navigateur et les sept captures. Le reçu vidéo lie par
empreinte les deux médias, les sous-titres et le reçu navigateur ; une disparition
ou un changement laisse la collecte partielle et le statut nominal fermé.

La preuve d’appel 4B exige au moins un véritable couple `llm.request` /
`llm.response` terminé, avec le modèle fixé, le digest natif et l’empreinte du
manifeste identiques à l’import natif. Une présence de poids ou un tag local ne
suffit pas. Une route déterministe est conservée comme telle. La relecture
documentaire des réponses reste distincte de ces contrôles techniques.
La trace doit également commencer par l’identité exacte de la question, de son
périmètre, du profil et de la génération du DOCX. Les événements SSE capturés
sont comparés aux événements SQLite du même `query_id`. Le terminal de la trace
doit confirmer le même texte, le même état et le même ID de persistance. Les
requêtes et réponses Ollama sont appariées dans l’ordre ; les métriques terminales
doivent confirmer cette exécution CPU et ses comptes de tokens. Copier une trace
authentique d’une autre question sous le nom attendu ne satisfait pas ce contrat.

## Reproduction et contrôles locaux

Depuis la racine du dépôt, les contrôles de développement exécutés sont :

```sh
.venv/bin/python -m ruff check tools/qualification/firefox_nominal_ci.py tests/unit/test_firefox_nominal_ci.py
.venv/bin/python -m mypy tools/qualification/firefox_nominal_ci.py
node --check tools/qualification/record_firefox_nominal.mjs
.venv/bin/python -m pytest -q tests/unit/test_firefox_nominal_ci.py
```

Résultat initial : **18 PASS**, Ruff PASS, Mypy PASS, syntaxe Node PASS.
Les processus de développement sont réels : arrêt par délai, SIGINT, SIGTERM,
enfant passé dans une autre session puis orphelin, conservation d’un processus
étranger. Les autres contrôles portent sur l’identité du document, l’absence
de modification des budgets, les sorties hors compte réel, les plafonds,
l’absence de secrets/liens dans la collecte et le refus d’une vidéo tronquée.
Ces tests n’ouvrent pas Firefox et ne chargent aucun modèle.

La première revue indépendante a trouvé deux réserves dans le prédicat de
collecte : une chaîne de trace valide était insuffisamment liée à la question
filmée, et un média absent n’empêchait pas le statut complet. Les deux gardes
ci-dessus ont été ajoutées. La reprise comprend **44 tests de développement**,
dont des traces synthétiques réellement encodées et relues par le vérificateur
de chaîne, avec question/profil/snapshot/terminal/SSE différents, échanges non
appariés et médias manquants ou modifiés. Ce sont des preuves de refus du harnais,
pas des appels de modèle réels. Un test de processus reproduit aussi le blocage
avec récolte des zombies différée jusqu’à `close()`, puis le résout en récoltant
les seuls zombies adoptés pendant l’attente.
La reprise de revue a également identifié la différence entre le scope JSON
minimal envoyé par l’interface et les valeurs par défaut enregistrées par
Pydantic. La comparaison utilise désormais le vrai modèle `Scope`, avec refus
des champs inconnus et conservation de toute valeur non par défaut. Le fixture
de transport emploie les vraies migrations `Database`, `ScopeResolver`,
`QueryService.prepare_query/finish/run_detail/capture_persisted_terminal` et
`OllamaGateway.stream`. Seul le serveur HTTP Ollama y est un double de
développement explicitement synthétique ; aucun modèle n’est chargé. Les champs
`attempt`, `fallback`, les options CPU et la forme des métriques proviennent ainsi
des producteurs du dépôt, puis les traces passent dans le véritable encodeur et
vérificateur de chaîne.

L’exécution native future exige un checkout propre et commité, un Node satisfaisant
le manifeste web, le pnpm déclaré par `packageManager`, le build web exact,
les dépendances Firefox et ffmpeg. Les privilèges usuels du runner éphémère
pour `apt` / `playwright install --with-deps firefox` sont autorisés pour cette
recette ; cette permission ne modifie pas les règles du poste utilisateur.
Le workflow séparé doit être revu avant toute publication ou exécution.
La proposition se trouve dans `.github/workflows/firefox-nominal-demo.yml`.
Elle reprend le bootstrap Python et les actions verrouillées existants, construit
le web avec le verrou pnpm, installe Firefox et ffmpeg explicitement, puis appelle
uniquement cette recette DOCX. Le groupe de concurrence est
`agentpdfdoc-native-validation`, commun à I7, avec `cancel-in-progress: false`.
Une modification délibérée de ce fichier sur `enhanced_version` déclenche le job ;
aucun push ni lancement n’a été effectué par l’auteur de cette préparation.

Commandes centrales à exécuter uniquement dans ce runner préparé :

```sh
python3 tools/qualification/firefox_nominal_ci.py prepare --output /tmp/agentpdfdoc-firefox-RUN-ATTEMPT --commit COMMIT_COMPLET
./bootstrap.sh
# Installer les dépendances web verrouillées, Firefox et ffmpeg ; construire l’export web.
.venv/bin/python tools/qualification/firefox_nominal_ci.py provision --output /tmp/agentpdfdoc-firefox-RUN-ATTEMPT
.venv/bin/python tools/qualification/firefox_nominal_ci.py run --output /tmp/agentpdfdoc-firefox-RUN-ATTEMPT
.venv/bin/python tools/qualification/firefox_nominal_ci.py collect --output /tmp/agentpdfdoc-firefox-RUN-ATTEMPT
```

## Sources et contrats consultés

- [Exemple DOCX W3C/WAI](https://www.w3.org/WAI/WCAG22/working-examples/pdf-table-headers/table-example-header-row.docx)
  et [licence documentaire W3C 2023](https://www.w3.org/copyright/document-license-2023/) :
  provenance déjà consignée dans `sources.json` ; aucun nouveau téléchargement.
- [Playwright — Videos](https://playwright.dev/docs/videos) et
  [Video.saveAs / Video.delete](https://playwright.dev/docs/api/class-video) :
  fermeture du contexte, finalisation et conservation de l’enregistrement.
- [Playwright — Browsers](https://playwright.dev/docs/browsers) et
  [CLI install](https://playwright.dev/docs/test-cli) : navigateur lié à la
  version Playwright, installation séparée de Firefox et dépendances CI.
- [Image GitHub Ubuntu 24.04](https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md)
  et [Corepack officiel](https://github.com/nodejs/corepack), relus le
  **7 décembre 2026 UTC** : l’image `20261129.29.1` annonce Node `22.23.5`
  et Corepack est distribué avec les versions Node concernées jusqu’à 24.
  Le workflow vérifie Node ≥ 22.13 et la présence effective de `corepack` ; il
  n’ajoute pas un gestionnaire ou un modèle de repli. Le Firefox système annoncé
  par cette image n’est pas le navigateur de la recette, qui utilise la révision
  téléchargée par Playwright 1.63.0. La version effective est consignée à l’essai.
- [Linux — PR_SET_CHILD_SUBREAPER](https://man7.org/linux/man-pages/man2/pr_set_child_subreaper.2const.html) :
  adoption et récolte des seuls descendants devenus orphelins.
- Contrats du dépôt : `services/runtime/posix_process.py`,
  `tools/qualification/run_grounded_native.py`, scripts Firefox publiés sous
  `RAG_Local_Agents/reports/artifacts/firefox-reprise-2026-12-06/`,
  `apps/web/tests/e2e/answer-citations.ts`, `office-workspace.spec.ts`,
  `import-priority.ts`, `services/api/execution_trace.py`.

Les pages officielles Playwright et Linux ont été relues lors de la préparation.
Elles justifient les mécanismes utilisés ; elles ne prouvent aucune exécution
native de cette nouvelle recette.
