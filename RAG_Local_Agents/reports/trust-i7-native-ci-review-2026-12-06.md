# I7 — Revue indépendante de la proposition de recette native en CI

**Rôle :** revue de l'orchestration et de la valeur probante des artefacts.
**Propriétaire logique :** revue indépendante ; intégration et publication restent à l'intégrateur.
**Date :** 6 décembre 2026 (UTC).
**Référence :** `9930d5b434ad23c9f6b2b3e16ce36fda7f0c417c`.
**Statut :** revue initiale et reprise du chemin CI terminées, avis favorable au gel sur le périmètre décrit. Aucun lancement natif n'est attesté par ce document.

## Périmètre et méthode

La revue porte sur le [workflow proposé](../../.github/workflows/i7-native.yml),
son [orchestrateur](../../tools/qualification/i7_native_ci.py) et les
[tests de ses frontières](../../tests/unit/test_i7_native_ci.py). Elle confronte
leurs hypothèses aux producteurs existants :
[pilote natif](../../tools/qualification/run_grounded_native.py),
[campagne de révision](../../tools/qualification/revision_campaign.py),
[gel et mesures](../../tools/qualification/enhanced_campaign.py),
[provisionnement 4B](../../tools/qualification/provision_enhanced_4b.py),
[QueryService](../../services/api/query.py),
[traces](../../services/api/execution_trace.py),
[extraction Office](../../services/ingestion/office/pipeline.py) et
[possession des processus POSIX](../../services/runtime/posix_process.py).
Les critères applicables demeurent ceux du [protocole I7](trust-i7-property-protocol-2026-11-10.md).

Les règles `AGENTS.md` et `CLAUDE.md` applicables ont été lues. Le skill
[linux-rag-runtime](../../.agents/skills/linux-rag-runtime/SKILL.md) sert de
référence de méthode pour les groupes possédés, les signaux, l'environnement
des enfants et les limites de preuve Linux. Un second lecteur a examiné
indépendamment les pilotes, les chemins d'artefacts et les budgets ; ses
constats ont été confrontés au code par le réviseur.

Le réviseur n'a ouvert aucune archive réservée, aucun cas FINAL, aucun
script de préparation du jeu réservé, aucune trace existante et aucun fichier
privé d'instance ou de contrôle. Il n'a lancé aucun modèle, service natif,
téléchargement, workflow ni suite globale. La lecture des producteurs et des
tests ne constitue pas l'ouverture des données qu'ils savent manipuler.
Les seuls contrôles exécutés ici sont les tests unitaires et sondes
explicitement décrits ci-dessous, sans fixture qui ouvre l'archive réservée.

## Constats du premier candidat

| Identifiant | Nature et sévérité | Conséquence initiale | État après correction |
| --- | --- | --- | --- |
| I7-CI-R1 | Bug d'orchestration, P2 | Les profils des deux bras ne pouvaient jamais être égaux à cause du port Ollama propre à chaque bras | Corrigé et testé : `llm.base_url` rejoint les seuls champs d'isolation normalisés |
| I7-CI-R2 | Insuffisance d'attestation, P1 | Quatre résultats écrits pouvaient suffire malgré l'échec ultérieur du bloc ou l'absence de preuve de stabilité des sources | Corrigé ; reçus, identités, profils, traces et publication confrontés aux producteurs réels ; résiduel d'exception interne reproduit puis corrigé |
| I7-CI-R3 | Bug de nettoyage, P2 | Le dernier recours tuait seulement le PID du pilote et pouvait laisser des descendants hors de son `finally` | Corrigé ; chemins d'interruption relus et tests de pilote mort / contrôleur interrompu réussis |

### I7-CI-R1 — Le port d'isolation interdisait l'égalité des profils

Le pilote fixe `llm.base_url` sur `http://127.0.0.1:11439` pour la référence
et `http://127.0.0.1:11449` pour le candidat. La première version de
`comparison_profile()` normalisait les chemins et le port Qdrant, mais
conservait cette différence Ollama. `same_effective_profile` restait donc
faux même après deux exécutions correctes.

La version relue retire ce champ d'isolation. Le test dédié conserve les
options du modèle et les ressources : changer `num_ctx` ou la réserve
mémoire rend toujours les profils différents. Cette normalisation ne
prouve pas, à elle seule, que chaque résultat appartient au profil gelé de
son bras ; ce lien est traité avec les autres identités.

### I7-CI-R2 — Les résultats de cas ne prouvaient pas la fin du bloc

La campagne écrit chaque résultat avant sa fermeture et avant sa vérification
finale des sources. Un scénario valide pour le producteur est donc : quatre
fichiers de résultat présents, puis erreur de fermeture ou dépassement du
délai de bloc. Dans la première version, le collecteur copiait les reçus
sans exiger leur succès ; il pouvait conclure `READY_FOR_INTEGRATOR_REVIEW`
à partir des cas et de l'arrêt des services. L'absence d'un fichier exporté
n'était pas un refus, puisque l'export ignore les chemins absents.

La version relue exige maintenant les conditions suivantes pour chaque bras :

- retour zéro du pilote, sans délai externe dépassé ni arrêt forcé ;
- retour zéro de la mesure, sans délai dépassé, avec le transport `direct` ;
- liste vide de changements après gel ;
- quatre cas dans l'ordre figé, identité du bras et racine applicative exactes ;
- dataset et empreinte des entrées identiques à la préparation ;
- empreinte du harnais de mesure et HEAD du code attendus ;
- inventaire des sources conforme aux octets du checkout et empreinte de cet inventaire dans le protocole gelé ;
- contrôles portables réussis pour cette identité de sources, avec journaux et JUnit liés à leur reçu.

Deux incompatibilités de schéma ont aussi été corrigées pendant cette revue :
le résultat public de `QueryService.run_detail()` expose `query_id`, et non
la colonne SQLite `id` ; le scope doit être comparé au résultat réel de
`Scope.model_dump()`, comprenant ses champs optionnels. La présence des
phases de trace ne prouve pas leur appartenance au cas. La version revue
confronte `query.start` à l'identifiant, la question, le mode et le profil
du cas. Elle relie le scope résolu à l'unique document/version/génération
attendu, puis les identités de source à l'extraction Office réelle et à son
empreinte de contenu. Les empreintes des deux registres de preuves sont
recalculées et comparées aux métriques, puis à l'événement public validé.
Le terminal `query.done` doit confirmer la persistance et porter le même
état et le même texte que le résultat publié. Les champs ont été vérifiés
dans les producteurs, sans déduire leur format d'un double de test.

Le contrôle du modèle confronte le digest servi, l'empreinte du manifeste,
le mode CPU et un nombre de tokens évalués strictement positif lorsqu'un
appel a lieu. Le provisionneur existant retourne `verified_existing` au
deuxième bras sans réécrire le manifeste : les métriques du premier bras
peuvent donc être confrontées au même fichier. Une route déterministe garde
explicitement `model_called: false` ; elle ne devient pas une preuve d'appel
du 4B.

Une dernière sonde indépendante a révélé un résiduel après la première
correction des arrêts : `invoke_driver()` consignait une exception interne
dans `exception_type`, mais les critères de succès ne la refusaient pas.
Un double de processus dont `wait()` lève `OSError` puis dont `poll()` rend
zéro faisait retourner zéro à `portable()`, avec `passed: true` et trois
exceptions enregistrées. Aucun programme n'était exécuté par cette sonde.
Le correctif rend maintenant le code non nul après une telle exception et
exige aussi `exception_type is None` dans les critères de `portable`,
`require_portable`, `run` et `collect`. La même sonde rend désormais
`portable_returncode: 1`, `passed: false`, et conserve les trois `OSError`.

### I7-CI-R3 — L'arrêt du leader ne couvrait pas toutes les interruptions

Dans la première version, le délai externe envoyait `SIGINT` au pilote,
attendait soixante secondes, puis appelait `kill()` sur son seul PID.
Il n'y avait pas de nettoyage autour d'une autre `BaseException` du
superviseur. Or les services lancés par le pilote possèdent leurs propres
sessions. Le nettoyage complet par groupes et descendants se trouvait dans
le `finally` du pilote ; une terminaison forcée peut l'empêcher de s'exécuter.

`setpriv --pdeathsig TERM` ne transmet pas cette propriété à tous les enfants
créés par `fork`. L'absence d'un reçu d'arrêt empêche de déclarer le succès,
mais ne termine pas les ressources survivantes. Le même examen s'applique
aux sessions créées par la nouvelle étape `portable()`.

La version revue possède maintenant le pilote avec `PosixJob`, intercepte
`SIGINT`, `SIGTERM` et les autres `BaseException`, puis accorde une attente
coopérative bornée avant l'arrêt du groupe. Le contrôleur devient subreaper
Linux pour ce bloc, après avoir refusé tout enfant préexistant. Les
descendants devenus orphelins sont ainsi encore identifiables ; le nettoyage
ne parcourt que cette descendance, vérifie l'identité avant signal et
récolte chaque PID explicitement. Le réglage subreaper et les handlers
précédents sont restaurés. Le reçu distingue l'interruption, l'arrêt forcé,
les processus visés, les restants et `owned_cleanup_verified`.

Le même chemin protège les commandes portables. Les étapes du workflow
utilisent désormais `exec` pour remettre directement la main à Python.
Les deux tests de processus doubles relus et exécutés couvrent la mort
du pilote avec un enfant dans une autre session, puis `SIGTERM` sur le
contrôleur. Ils vérifient le reçu et l'absence du PID enfant dans `/proc`.
Ce sont des tests de possession de processus, sans modèle ni service RAG.

Le workflow appelle initialement Python sous un shell. La documentation
GitHub indique que les signaux d'annulation visent le processus d'entrée
du step : `SIGINT`, puis `SIGTERM` après 7,5 secondes, puis arrêt de l'arbre
après 2,5 secondes supplémentaires. Passer la main avec `exec` permet aux
handlers Python de recevoir directement ces signaux. Un `SIGKILL` externe
reste une limite de la preuve applicative ; aucun reçu manquant ne doit
être remplacé par un succès supposé.

## Points vérifiés dans le code

- Le candidat et la référence sont deux checkouts distincts. Les sources
  `services/*.py` sont confrontées aux blobs du commit, y compris leur
  inventaire ; une modification antérieure à la préparation n'est pas
  légitimée par une attestation calculée après coup.
- Les fichiers de profils et de verrouillage communs sont identiques entre
  les bras. L'application de la référence s'importe depuis sa propre racine.
  Les binaires, le tokenizer et le GGUF partagés viennent du runtime du
  candidat ; seul le lien E5 prévu est créé sous le runtime ignoré de la
  référence. Aucune mutation de ses sources suivies n'est requise.
- Les délais existants de 600 secondes par cas et 1 500 secondes par bloc,
  la réserve mémoire de 1 536 Mio et l'admission à 5 888 Mio restent les
  paramètres des pilotes. Le délai externe laisse le temps au démarrage et
  à l'arrêt ; il n'allonge pas le budget de mesure par cas.
- L'export utilise une liste explicite, refuse liens symboliques et chemins
  sortants, borne chaque fichier à 8 Mio et l'ensemble à 96 Mio. Il examine
  les octets pour la clé Qdrant de l'instance avant publication. Ni bases,
  modèles, configurations privées, environnement complet, archive réservée
  ni script du jeu FINAL ne font partie de cette sélection.
- L'attestation sépare résultat documentaire, exécution complète et preuve
  d'arrêt. Le modèle de release garde l'autorisation de l'évaluateur et la
  validation des étapes de développement à `false`, avec FINAL `NOT_RUN`.
  Même un résultat natif futur ne constituerait pas une qualification D07,
  Windows, OCR, GUI, corpus métier ou poste physique de 16 Go.

Le lint porte explicitement sur `services`, `tools`, `tests` et
`RAG_Local_Agents/tools`. Les trois premières racines sont la commande
prescrite dans le [README, section Tests et build](../../README.md#14-tests-et-build) ;
la quatrième ajoute les outils documentaires actifs. Le commentaire du
lanceur et les champs `ruff_roots` / `archived_scripts` du reçu rendent cette
portée visible. Les scripts de capture déjà exécutés sous `reports/artifacts`
conservent leurs octets ; ce contrôle ne revendique pas leur lint.
Le passage initial à `ruff check .` avait élargi le contrôle à ces preuves
historiques et relevé leurs imports : l'alignement demandé par l'intégrateur
ne retire aucun service, test ou outil actif du gate prescrit.

## Contrôles exécutés par le réviseur

Commande exécutée depuis la racine du dépôt :

```bash
.venv/bin/python -m pytest tests/unit/test_i7_native_ci.py -q -k 'committed_identity or same_checkout or profile_normalizes or closed_listener or stop_receipt or never_starts or insufficient_resources or export_rejects or collect_failure or workflow_is'
```

Résultat observé : **11 PASS, 6 deselected, 0,78 seconde**. Ce sous-ensemble
emploie des checkouts temporaires et des reçus artificiels. Il exerce les
contrôles d'identité, les ports, les refus de ressource et d'export, le
dénominateur d'échec et la sélection publique du workflow. Il n'utilise
pas la fixture `known_inputs` qui ouvre les seuls membres natifs de l'archive.
Il ne valide pas une exécution native.

Après stabilisation du nettoyage, la sélection suivante a produit
**5 PASS, 15 deselected, 1,39 seconde** :

```bash
.venv/bin/python -m pytest tests/unit/test_i7_native_ci.py -q -k 'dead_or_interrupted or portable_gate or native_provisioning'
```

Après correction du résiduel d'exception interne, le nouveau cas ciblé a
produit **1 PASS, 20 deselected, 0,45 seconde** :

```bash
.venv/bin/python -m pytest tests/unit/test_i7_native_ci.py -q -k internal_exception_with_exit_zero
```

La sonde indépendante décrite dans I7-CI-R2 a été rejouée au niveau de
`invoke_driver`, en substituant seulement `PosixJob` et l'identité d'entrée
de `portable`. Son résultat initial positif erroné devient un refus avec
le code 1 ; les journaux et les exceptions restent disponibles. Les sorties
temporaires de cette sonde étaient explicitement artificielles et ont été
supprimées avec son répertoire temporaire.

La dernière portée Ruff et sa consignation dans le reçu ont été vérifiées
avec le sous-ensemble `-k portable_gate` : **4 PASS, 17 deselected,
0,72 seconde**. Le test contrôle la liste des quatre racines, le refus des
échecs et des exceptions internes, la conservation du JUnit et des journaux,
ainsi que le refus de provisionner avant ce gate.

Les reprises ci-dessus se recouvrent partiellement ; leurs nombres ne sont
pas additionnés pour former un total de tests distincts. Les résultats de
la suite complète restent ceux de l'intégrateur.

## Revue complémentaire de la fixture mémoire

L'intégrateur a demandé une lecture distincte de
[test_retrieval_comparison_runner.py](../../tests/unit/test_retrieval_comparison_runner.py).
Le diff remplace seulement `comparison.psutil` par un objet local au module :
`Process` et `disk_usage` restent les fonctions réelles ; `virtual_memory`
rend une disponibilité contrôlée, déclarée comme double d'hôte. Le module
global `psutil` n'est pas modifié.

La lecture du [comparateur](../../services/api/comparison.py) confirme que
`ResourceSamples`, son thread, `sample()`, `ensure()` et le seuil du profil
restent utilisés. Les assertions existantes restent présentes. Deux tests
supplémentaires font passer la réserve sous le seuil avant l'encodage, puis
pendant la recherche ; ils exigent `FAIL`, la phase attendue et l'absence
d'encodage ou la fermeture du store selon le cas. Aucun affaiblissement
n'est relevé dans ce diff. Ce constat est une revue de code ; le résultat
des tests ciblés appartient au compte rendu de l'intégrateur.

## Sources primaires consultées

Consultation le 6 décembre 2026 ; les sources décrivent les mécanismes,
elles ne prouvent pas l'exécution de ce workflow.

- [GitHub Actions : annulation d'un workflow](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-cancellation), ordre et destinataires des signaux.
- [Linux man-pages 6.19 : `PR_SET_CHILD_SUBREAPER`](https://man7.org/linux/man-pages/man2/PR_SET_CHILD_SUBREAPER.2const.html), adoption des orphelins et collecte de leur état.
- [Linux man-pages 6.19 : `PR_SET_PDEATHSIG`](https://man7.org/linux/man-pages/man2/PR_SET_PDEATHSIG.2const.html), portée sur le processus et effacement au `fork`.
- [Release officielle `actions/checkout` v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1) et [release officielle `actions/upload-artifact` v7.0.2](https://github.com/actions/upload-artifact/releases/tag/v7.0.2), provenance des révisions épinglées dans le workflow.

## Identité des fichiers à la clôture initiale

Empreintes SHA-256 recalculées sur les fichiers relus ; elles identifient
la proposition avant le commit d'intégration, sans inventer un SHA candidat.

| Fichier depuis la racine | SHA-256 |
| --- | --- |
| `tools/qualification/i7_native_ci.py` | `870c314484ad0f17685aab1f603711cd7a94446dab4e27aa03e1b0e211f626bb` |
| `tests/unit/test_i7_native_ci.py` | `aa5b9c7397871446dfe9dbf114bacc08a2a36928258f5985553b2cad032dc49a` |
| `.github/workflows/i7-native.yml` | `0a31d39d2381f6436aeee9763069634bdad4b9f7e055921ad58e356caa50421d` |
| `tests/unit/test_retrieval_comparison_runner.py` | `17b03045435e2c06a26d259cdb5a3aed1835a939eb00614b15844ebaeee726ba` |
| `.agents/skills/linux-rag-runtime/SKILL.md` | `d09078539e3b9516b67a98ade1bddfb75b0258386fad4de4e0e211d48eb350c6` |

## Conclusion de la revue

Les constats I7-CI-R1 à I7-CI-R3 sont corrigés sur le périmètre examiné.
La revue est favorable au gel de cette proposition ; aucun défaut bloquant
ne reste identifié dans ses chemins examinés. L'intégrateur conserve la
décision de publication et de lancement après ses gates. La preuve native
réelle et FINAL restent `NOT_RUN` pour cette revue. Un arrêt imposé de la VM
ou un `SIGKILL` du contrôleur peut empêcher de produire un reçu ; ce cas
demeure incomplet, jamais une preuve d'arrêt ou de succès inventée.

La revue du contrat documentaire reste consignée séparément dans
[son rapport indépendant](trust-i7-independent-review-2026-12-06.md).

## Reprise après le premier essai CI — I7-CI-R4

Le [run `47718013328`](https://github.com/msedki/agentPDFDoc/actions/runs/47718013328)
a révélé un défaut de chemin, avant toute mesure native. Les reçus publics
récupérés par l'intégrateur indiquent Ruff et Mypy à zéro, puis pytest à un,
sans timeout ni exception du contrôleur. `portable-gates.json` indique
`passed: false`, et `native-proof.json` conserve `INCOMPLETE_OR_FAILED` et
FINAL `NOT_RUN`. Le premier échec reste conservé ; il n'est pas reclassé.

La garde existante de [tests/unit/conftest.py](../../tests/unit/conftest.py)
interdit les écritures dans le dossier réel du compte, hormis le dépôt et
le temporaire système. Le dossier choisi initialement sous `RUNNER_TEMP`
était `/home/runner/work/_temp/i7-native`, sous le compte `/home/runner`.
Le journal public confirme notamment le refus d'écrire `portable-junit.xml`
à cet emplacement. La revue locale initiale n'avait pas exercé ce placement
propre au runner GitHub.

Le correctif de l'intégrateur est limité aux trois fichiers CI :

- le workflow fixe une racine dédiée `/tmp/agentpdfdoc-i7-${run_id}-${run_attempt}`,
  partagée par la préparation, les contrôles, le provisionnement, les mesures,
  la collecte et l'upload public ;
- `require_test_safe_output()` lit le dossier réel via
  `pwd.getpwuid(os.getuid()).pw_dir`, indépendamment de `HOME`, et compare les
  chemins résolus, y compris les alias symboliques ;
- `prepare()` refuse cette mauvaise cible avant le gel des identités ou la
  création d'une sortie ; les restrictions sur les checkouts restent en place.

La garde des essais a été relue et son diff vérifié vide. Aucun test, seuil,
budget, oracle ou contrôle d'isolement n'est désactivé pour permettre la
reprise. Deux tests sélectionnés par le réviseur — refus du compte réel et
contrat du workflow — donnent **2 PASS, 20 deselected, 0,55 seconde** :

```bash
.venv/bin/python -m pytest tests/unit/test_i7_native_ci.py -q -k 'preparation_rejects_real_account_home or workflow_is'
```

Le test discriminant vérifie le refus avant gel et écriture, l'alias vers le
dossier interdit et l'admission d'un dossier séparé. Les assertions YAML
vérifient que toutes les étapes et l'upload utilisent la même racine.
**Avis favorable à la publication de cette reprise**, après les gates de
l'intégrateur ; la nouvelle exécution CI reste une preuve à produire.

| Fichier à la reprise | SHA-256 |
| --- | --- |
| `tools/qualification/i7_native_ci.py` | `74c966c3af3565033ef700e7c9929cf950ea0d0e6784a602a3dc8cf8cedecade` |
| `tests/unit/test_i7_native_ci.py` | `2a41596082cfdc0871cc42dd2d95ed1684f66805b2e6d0d19034ae0a91f404f3` |
| `.github/workflows/i7-native.yml` | `88d34ec56d750ebadb63356a9e482ed354994f1a21314f764e0a71209ac61703` |

## Reprise du 7 décembre 2026 — I7-CI-R5 : récolte des zombies adoptés

Cette reprise examine uniquement le diff du contrôleur
[i7_native_ci.py](../../tools/qualification/i7_native_ci.py) et de ses
[tests](../../tests/unit/test_i7_native_ci.py). Le défaut reproduit avant le
correctif est conservé dans le [reçu initial](artifacts/i7-ci-attempt2-2026-12-07/process-before.json)
et le [journal initial](artifacts/i7-ci-attempt2-2026-12-07/process-before.log).
Le test historique d'arrêt de l'arbre échoue après **10,62 s** : le processus
déjà mort reste zombie, adopté par le contrôleur, alors que pytest attend
sa disparition. L'ancien contrôleur attend lui-même la fin de pytest avant
de récolter cet enfant. Le reçu initial indique `returncode: 1` et
`driver_forced_stop: true` ; l'échec n'est pas effacé.

Le nouveau `reap_adopted_zombies()` ne parcourt que les enfants directs du
contrôleur, exclut explicitement le PID du leader `PosixJob`, exige l'état
zombie, puis utilise `waitpid(pid, WNOHANG)`. L'identité, le PID et le statut
recueilli sont consignés dans `reaped_adopted_children`, séparément des
processus vivants ciblés par le nettoyage. Cette récolte est exécutée pendant
l'attente normale, l'attente coopérative et le nettoyage final. Elle n'ajoute
aucun signal et ne modifie ni les budgets ni les services du produit.

Ce mécanisme correspond aux contrats Linux relus pour cette reprise :
[PR_SET_CHILD_SUBREAPER](https://man7.org/linux/man-pages/man2/PR_SET_CHILD_SUBREAPER.2const.html)
donne au sous-récolteur la responsabilité des descendants orphelins adoptés ;
[wait/waitid](https://man7.org/linux/man-pages/man2/waitpid.2.html) distingue
la récolte qui libère un zombie de l'observation `WNOWAIT` qui conserve
l'état disponible pour le propriétaire du leader.

### Contrôles indépendants

```bash
.venv/bin/python -m pytest tests/unit/test_i7_native_ci.py -q -k 'subreaper_reaps or dead_or_interrupted or portable_gate'
```

Résultat : **7 PASS, 16 deselected, 2,00 s**. Le nouveau cas exécute le test
historique réel, inchangé, à travers `invoke_driver`. Il exige l'absence
de timeout, d'arrêt forcé et de cible de secours, ainsi qu'un enfant adopté
récolté avec le statut `-9`. La sélection conserve aussi les refus du gate
portable et les cas de mort ou d'interruption du pilote. Elle n'ouvre aucune
fixture native ni archive réservée.

Une sonde supplémentaire, avec uniquement des processus Python de
développement, a observé le leader juste avant l'appel réel à
`PosixJob.close()`. Le leader ayant quitté avec zéro était encore zombie,
`reaped` valait `false`, et `waitid(P_PID, ..., WEXITED | WNOWAIT | WNOHANG)`
rendait toujours son PID et son statut zéro. Il n'apparaissait pas dans les
enfants adoptés récoltés. Un enfant vivant laissé dans une autre session a
été ciblé puis récolté avec `-9`, avec `driver_forced_stop: true`, aucun
processus possédé restant et `owned_cleanup_verified: true`. Un processus
frère créé hors du contrôleur est resté vivant. La sonde a ensuite arrêté
son propre processus témoin et supprimé ses fichiers temporaires.

**Avis favorable sur la correction I7-CI-R5 elle-même.** La distinction entre
récolte d'un mort et arrêt d'un vivant est conservée, ainsi que la possession
du leader jusqu'au nettoyage de son groupe.

### Résiduel distinct I7-CI-R6 — statut du second bras après arrêt forcé

La revue a identifié un défaut préexistant dans le prédicat final de
`run()` : il exige deux tentatives et des codes nuls, mais ne vérifie pas
`driver_forced_stop`. Si seul le second bras laisse un orphelin vivant,
`break` intervient après la deuxième tentative et le code du pilote peut
rester zéro ; `run()` peut alors renvoyer zéro malgré son reçu d'arrêt forcé.
Le collecteur vérifie déjà ce drapeau et refuse la qualification ; le défaut
concerne donc le statut de l'étape d'exécution, sans créer à lui seul une
attestation native valide.

Une sonde avec reçus doubles, précontrôles contrôlés et aucun lancement
natif a reproduit `run_returncode: 0`, `attempts: 2`,
`second_driver_forced_stop: true`, `second_returncode: 0`. Le constat a été
transmis à l'intégrateur pour exiger aussi `driver_forced_stop is False`
dans le prédicat final, avec un test discriminant sur le second bras.

Le correctif de l'intégrateur ajoute cette condition stricte sans modifier
les autres critères. Le test ajouté couvre le premier bras forcé, le second
bras forcé après un premier bras normal, et deux bras normaux qui doivent
conserver le code zéro. La sélection indépendante suivante donne
**3 PASS, 23 deselected, 0,72 s** :

```bash
.venv/bin/python -m pytest tests/unit/test_i7_native_ci.py -q -k native_run_rejects_forced_cleanup
```

La sonde indépendante du second bras, rejouée avec les mêmes reçus doubles,
rend désormais `run_returncode: 1` en conservant les deux tentatives et le
reçu exact d'arrêt forcé. **Le résiduel I7-CI-R6 est corrigé.** Ce contrôle
porte sur le statut de l'orchestrateur et ne démarre aucun service natif.

| Fichier examiné avant correction du résiduel R6 | SHA-256 |
| --- | --- |
| `tools/qualification/i7_native_ci.py` | `96c3cb63013eec7b80596561a8db4fd200d391bf4e2bd94834fa4706f0de2a35` |
| `tests/unit/test_i7_native_ci.py` | `92c510932569b1c6f11b0d75381b03463a1b592848932072dabcb348f22649c4` |

| Fichier à la clôture de la reprise R5/R6 | SHA-256 |
| --- | --- |
| `tools/qualification/i7_native_ci.py` | `da38c81939ce0b886d48fef394d9f83196a83fef31288337ceacbb4872003931` |
| `tests/unit/test_i7_native_ci.py` | `06cc49564b304e7fd67235d07a19df5bd168b8bc76ae92efc2e9fd9053183bc8` |

**Avis favorable au gel des corrections R5/R6 sur le périmètre relu.**
Les dix cas sélectionnés dans les deux commandes de cette reprise sont
distincts ; ils ne constituent pas une nouvelle suite globale. La seconde
panne de CI signalée sur la bibliothèque standard reste hors du périmètre
de cette revue, de même que la modification ultérieure du groupe de
concurrence du workflow.

Aucun produit, test historique, oracle ou workflow n'a été modifié par le
réviseur. Aucun modèle ni mesure native n'a été lancé. Le statut natif
transmis par l'intégrateur reste **0/8**, et FINAL demeure fermé.
