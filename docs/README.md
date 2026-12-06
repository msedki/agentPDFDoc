# Documentation de l’atelier

**Rôle :** navigation et conventions de la documentation du produit · **Propriétaire :** documentation du produit · **Statut :** Stabilisé · **Référence :** `9930d5b` et réorganisation documentaire du 6 décembre 2026 · **Mis à jour :** 2026-12-06 (UTC) · **Source de vérité :** ce fichier pour l’organisation ; chaque document pour son sujet · **Remplace :** l’organisation précédente de ce même index

Le [README du projet](../README.md) présente le produit et son démarrage. Cette documentation sépare les parcours utilisateurs, les procédures d’exploitation, la référence technique et l’explication des mécanismes. Les actions et résultats de qualification restent dans leur [plan canonique](../RAG_Local_Agents/PLAN.md), leur journal et leurs preuves.

## Documents stabilisés

### Utiliser l’atelier

| Document | Rôle | Statut | Source de vérité |
|---|---|---|---|
| [Prise en main](guides/PRISE-EN-MAIN.md) | Repères, premier parcours, modes et raccourcis | Stabilisé | Interface web et contrats |
| [Démonstrations filmées](demonstrations/README.md) | Deux vidéos sous-titrées, captures, originaux publics et portée des refus observés | Stabilisé | Captures Firefox, rapport de séance et provenance des documents |
| [Importer et indexer](modop/IMPORTER-ET-INDEXER.md) | Import, couverture, publication partielle, reprise et réindexation | Stabilisé | Bibliothèque, suivi, API et ingestion |
| [Interroger et vérifier](modop/INTERROGER-ET-VERIFIER.md) | Périmètres, recherche, questions, tableaux, figures, comparaison et citations | Stabilisé | Contrats de question et interface |
| [Limites et reprise](modop/LIMITES-ET-REPRISE.md) | Ambiguïtés, abstention, erreurs et actions de correction | Stabilisé | Messages, états, sessions et travaux |
| [Spécifications fonctionnelles](specifications/SPECIFICATIONS.md) | Règles de gestion, comportements et critères d’acceptation | Stabilisé | Contrats, code et exigences référencés |

Les MODOP indiquent le comportement décrit par leur révision. Une capture ou une vidéo ne vaut preuve que pour la version, le document et le scénario effectivement enregistrés. Les essais se consultent dans le journal et les rapports ; une procédure rédigée n’est pas un essai réussi.

### Installer et exploiter

| Document | Rôle | Statut | Source de vérité |
|---|---|---|---|
| [Déploiement](deploiement/DEPLOIEMENT.md) | Clone, provisionnement, kits Windows/Linux, installation, mise à jour et retrait | Stabilisé | Bootstrap, lanceurs et `tools/dist/` |
| [Exploitation](exploitation/EXPLOITATION.md) | Démarrage, sessions, supervision, profils, modèles, import de dossiers et reprise | Stabilisé | Lanceurs et `services/runtime/` |
| [Sauvegarde et restauration](exploitation/SAUVEGARDE-RESTAURATION.md) | Snapshot, vérification, restauration dans une racine neuve et retour arrière | Stabilisé | Gestionnaire de sauvegarde et installateurs |
| [Dépannage](exploitation/DEPANNAGE.md) | Symptômes, diagnostics et commandes de correction | Stabilisé | Messages et contrôles du produit |

Le guide `LISEZMOI.md` d’un kit Linux est généré par [kit_guide.py](../tools/dist/kit_guide.py) depuis le [modèle du kit](../tools/dist/templates/LISEZMOI-linux.md), son manifeste et les constantes de l’installateur. Il renvoie aux procédures canoniques livrées avec le kit. Les recettes de chaque plateforme restent distinctes.

### Comprendre et intégrer

| Document | Rôle | Statut | Source de vérité |
|---|---|---|---|
| [Architecture technique](architecture/ARCHITECTURE.md) | Composants, flux, données, ressources, sécurité et déploiement | Stabilisé | Code des services, interface, profils et lanceurs |
| [De la source à la réponse](architecture/PREUVES-ET-LIMITES.md) | Extraction, recherche, relations, citations, appui, couverture et évaluation | Stabilisé | Code, protocoles et publications primaires |
| [Interface HTTP et SSE](interfaces/API.md) | Routes, sessions, autorisations, erreurs et événements | Stabilisé | API et contrats partagés |

Les [paramètres](../RAG_Local_Agents/CONFIGURATION.md) restent à leur emplacement canonique. La [référence du projet web](../apps/web/README.md) décrit son environnement et ses vérifications. Les [outils de qualification](../tools/qualification/README.md) documentent les commandes des campagnes.

## Schémas

Les cinq schémas SVG sont produits par [diagrams.py](../tools/docs/diagrams.py). Ils ont un fond explicite et se régénèrent depuis ce script ; ils ne sont pas retouchés à la main.

| Schéma | Relation présentée | Statut | Source de vérité |
|---|---|---|---|
| [Processus et ports](assets/diagrams/processus-ports.svg) | Navigateur, API, moteurs, workers et stockage local | Généré | Fonction `processes` |
| [Démarrage et session](assets/diagrams/sequence-up.svg) | Contrôles de `up`, services et ouverture par `open` | Généré | Fonction `startup` |
| [Ingestion PDF](assets/diagrams/ingestion.svg) | Import, admission, extraction, reprise, indexation et publication | Généré | Fonction `ingestion` |
| [Question et citation](assets/diagrams/sequence-question.svg) | Recherche, sélection, génération, contrôle et preuve | Généré | Fonction `question` |
| [Sauvegarde et restauration](assets/diagrams/sauvegarde-restauration.svg) | Snapshot cohérent, vérification et racine restaurée | Généré | Fonction `backup` |

La voie Office est décrite dans l’architecture ; le schéma d’ingestion représente le flux PDF. Une image de flux n’attribue pas à une plateforme un essai qui n’a pas été exécuté.

## Documents vivants et exigences (hors de docs/)

| Référence | Rôle |
|---|---|
| [PLAN.md](../RAG_Local_Agents/PLAN.md) | Seul suivi actif : objectif, lots, dépendances, critères, état et prochaine action |
| [DEFINITION_OF_DONE.md](../RAG_Local_Agents/DEFINITION_OF_DONE.md) | Critères de qualification et règles de clôture |
| [DECISIONS.md](../RAG_Local_Agents/DECISIONS.md) | Choix retenus, contexte, conséquences et décisions remplacées |
| [Journal](../RAG_Local_Agents/journal/README.md) | Commandes, résultats, erreurs, reprises et publications par date |
| [SOURCES.md](../RAG_Local_Agents/SOURCES.md) | Sources officielles et scientifiques, versions, consultations et limites |
| [QUALIFICATION.md](../RAG_Local_Agents/QUALIFICATION.md) | Méthode d’évaluation, jeux, métriques et conditions |
| [SPEC_ARCHITECTURE.md](../RAG_Local_Agents/SPEC_ARCHITECTURE.md), [IMPLEMENTATION.md](../RAG_Local_Agents/IMPLEMENTATION.md) | Exigences et contrats du référentiel, à lire avec les décisions |
| [CONFIGURATION.md](../RAG_Local_Agents/CONFIGURATION.md) | Paramètres du produit et profils |
| [EXPLOITATION_WINDOWS.md](../RAG_Local_Agents/EXPLOITATION_WINDOWS.md) | Contrat de la plateforme Windows native |
| [Rapports](../RAG_Local_Agents/reports/), [preuves web](../apps/web/reports/) | Protocoles, gels, sorties, relectures, captures et limites de chaque campagne |
| [CHANGELOG.md](../CHANGELOG.md) | Changements du produit et leurs références |

`RAG_Local_Agents/` conserve son emplacement : ses outils de consolidation et de vérification en dépendent. Les rapports ne sont ni déplacés ni recopiés pour changer leur statut. Les résultats antérieurs restent accessibles par l’index ci-dessous.

## Archives

| Document | Rôle | Statut | Source de vérité |
|---|---|---|---|
| [Archives et bilans](archives/README.md) | Navigation vers les rapports historiques conservés | Stabilisé | Rapports et journal d’origine |
| [Ancien README](archives/README-avant-reorganisation.md) | Point d’entrée antérieur, bilans retirés du README courant et empreinte d’origine | Historique | README de `9930d5b`, liens adaptés au classement |
| [Ancienne architecture](archives/ARCHITECTURE-avant-reorganisation.md) | Référence technique et bilans avant réorganisation | Historique | Document de `18ca5f9b`, liens adaptés |
| [Ancien déploiement](archives/DEPLOIEMENT-avant-reorganisation.md) | Procédures et recettes de distribution avant réorganisation | Historique | Document de `18ca5f9b`, liens adaptés |
| [Ancienne exploitation](archives/EXPLOITATION-avant-reorganisation.md) | Procédures et résultats d’exploitation avant réorganisation | Historique | Document de `18ca5f9b`, liens adaptés |
| [Ancien dépannage](archives/DEPANNAGE-avant-reorganisation.md) | Diagnostics et limites historiques avant réorganisation | Historique | Document de `18ca5f9b`, liens adaptés |
| [Ancienne API](archives/API-avant-reorganisation.md) | Contrats et compléments datés avant réorganisation | Historique | Document de `18ca5f9b`, liens adaptés |
| [Anciennes spécifications](archives/SPECIFICATIONS-avant-reorganisation.md) | Règles métier et critères avant réorganisation | Historique | Document de `18ca5f9b`, liens adaptés |

## Règle vivant, stabilisé, généré, historique

| Statut | Emplacement habituel | Règle |
|---|---|---|
| Vivant | Plan, décisions, journal et rapports de chantier | Suit le travail et conserve les preuves ainsi que les limites |
| Stabilisé | `docs/` et README | Décrit le code et les procédures à la référence indiquée ; distingue disponibilité et qualification |
| Généré | Schémas et guide de kit | Produit par un script versionné, contrôlé après régénération |
| Historique | Archives ou rapport remplacé | Conserve le verdict d’origine et renvoie vers son successeur |

Une information possède une source de référence : les autres documents y renvoient. Les mesures volatiles et les résultats intermédiaires appartiennent aux rapports. Un changement de modèle, de protocole ou de qualification ne se résout pas par la modification d’un libellé documentaire.

## En-tête obligatoire

Chaque document de `docs/` commence par son titre puis une ligne comportant :

```text
**Rôle :** … · **Propriétaire :** … · **Statut :** Stabilisé | Vivant | Historique | Généré · **Référence :** … · **Mis à jour :** AAAA-MM-JJ (UTC) · **Source de vérité :** … · **Remplace :** …
```

Un document historique utilise **Remplacé par :**. Le propriétaire est une responsabilité durable. La référence désigne une révision réelle, éventuellement accompagnée des modifications locales datées ; aucun commit futur n’est annoncé. Le statut correspond à celui de l’index.

L’organisation reprend les besoins distingués par [Diátaxis](https://diataxis.fr/) ; les étapes, liens et formulations suivent les principes applicables du [guide rédactionnel Google](https://developers.google.com/style/highlights), adaptés au français. Ces deux sources primaires ont été relues le 6 décembre 2026 ; elles guident la présentation, sans qualifier le produit.

## Contrôles

Depuis la racine, dans l’environnement Python du projet :

```bash
.venv/bin/python tools/docs/check_docs.py
.venv/bin/python tools/docs/diagrams.py --check
.venv/bin/python -m pytest tests/unit/test_docs_space.py tests/unit/test_docs_tooling.py -q -p no:cacheprovider
.venv/bin/python RAG_Local_Agents/tools/build_brief.py --check
.venv/bin/python RAG_Local_Agents/tools/verify_pack.py --report .runtime/qa/verify-pack-<horodatage>.json
```

Sous Windows, remplacer `.venv/bin/python` par `.\.venv\Scripts\python.exe`. Donner à `verify_pack.py` un rapport neuf : sans `--report`, il réécrit le fichier de contrôle suivi par Git. `build_brief.py` sans `--check` régénère le brief dérivé après modification de ses sources canoniques.

Les contrôles vérifient les liens relatifs, ancres, en-têtes, statuts, index, SVG, versions déclarées et point d’entrée. Ils ne prouvent ni la fidélité d’une explication technique, ni l’exécution d’un MODOP. Relire chaque affirmation contre le code ou la preuve citée ; refaire une QA réelle lorsque le parcours change.
