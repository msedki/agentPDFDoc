# Atelier documentaire local

L’Atelier documentaire importe des PDF, DOCX et XLSX, retrouve leurs passages et répond à des questions en donnant accès aux preuves utilisées. Il conserve les originaux, les versions et les révisions d’extraction pour rouvrir une citation dans son contexte.

L’application s’exécute sur le poste de l’utilisateur, sous Windows ou Linux. Après provisionnement, l’extraction, l’indexation, la recherche et la génération restent locales. Le profil courant utilise **Qwen3-4B Q4_K_M**, avec contrôle des références avant restitution.

La qualité d’une réponse dépend aussi de la lecture du document : une citation fidèle ne suffit pas à garantir qu’un tableau, une condition ou un schéma a été compris. La [qualification](#15-qualification) distingue les contrôles logiciels, les essais documentaires et les limites encore ouvertes.

## Sommaire

- [Fonctionnalités](#1-vue-densemble) et [parcours utilisateur](#2-parcours-utilisateur)
- [Architecture](#3-architecture), [dépôt](#4-structure-du-dépôt) et [stack](#5-stack-et-versions)
- [Prérequis](#9-prérequis-du-poste), [installation](#10-installation) et [démarrage](#11-démarrage-et-arrêt)
- [Ingestion](#12-ingestion-et-ocr), [recherche et citations](#13-recherche-analyse-et-citations)
- [Configuration](#16-configuration), [exploitation](#17-exploitation) et [dépannage](#19-dépannage)
- [Tests](#14-tests-et-build), [qualification](#15-qualification) et [contribution](#contribution)
- [Documentation complète](docs/README.md) et [changements du produit](CHANGELOG.md)

## 1. Vue d’ensemble

| Besoin | Fonctionnement |
|---|---|
| Constituer une bibliothèque | Import de fichiers et de dossiers, classement, versions et suivi de l’indexation |
| Lire un document | Lecteur PDF avec pages et sélection de texte ; représentation structurée DOCX ; feuilles et cellules XLSX |
| Retrouver une information | Recherche hybride dans toute la bibliothèque ou dans un périmètre explicite, sans modèle de réponse |
| Interroger ou comparer | Questions, analyse et comparaison de deux à quatre documents, avec passages référencés |
| Vérifier la réponse | Ouverture des sources dans leur version et révision enregistrées, localisation propre au format |
| Comprendre une limite | Avertissements d’extraction, preuves insuffisantes, ambiguïtés, contradictions et réponses partielles |

Les figures peuvent être affichées et localisées sans que leur contenu soit interprété. Les macros, formules et liaisons externes Office ne sont pas exécutées ; une valeur de formule provient du cache du fichier, dont la fraîcheur reste inconnue. Les [spécifications fonctionnelles](docs/specifications/SPECIFICATIONS.md) précisent les comportements et les cas limites.

## 2. Parcours utilisateur

1. Ouvrir l’atelier avec la commande `open` de l’instance démarrée.
2. Importer les documents dans la **Bibliothèque** et vérifier leur état dans le **Suivi**.
3. Ouvrir le document, examiner les avertissements et contrôler les pages ou unités utiles.
4. Définir le **Périmètre** : bibliothèque, dossier, documents, pages, section, sélection ou cellules.
5. Utiliser **Recherche** pour retrouver les passages, puis **Question**, **Critique** ou **Comparer** selon le besoin.
6. Ouvrir les citations et vérifier les valeurs, unités, conditions et versions avant d’utiliser la réponse.

Le [guide de prise en main](docs/guides/PRISE-EN-MAIN.md) présente l’espace de travail. Les MODOP détaillent [l’import et la reprise](docs/modop/IMPORTER-ET-INDEXER.md), [les questions et la vérification](docs/modop/INTERROGER-ET-VERIFIER.md), ainsi que [les limites et erreurs](docs/modop/LIMITES-ET-REPRISE.md).

## 3. Architecture

![Processus locaux et stockage de l’atelier](docs/assets/diagrams/processus-ports.svg)

Le superviseur démarre l’API FastAPI, Qdrant et Ollama sur la boucle locale. L’API sert l’interface statique et pilote les traitements. Les workers d’ingestion extraient le contenu ; SQLite conserve les données et l’index lexical, Qdrant l’index vectoriel. Le gouverneur coordonne les traitements lourds et la mémoire disponible.

Les questions suivent une recherche dans le périmètre choisi, une sélection de preuves, puis une réponse contrôlée. Certaines limites peuvent être restituées sans appel au modèle. Les composants, flux, contrats et mécanismes de confiance sont détaillés dans l’[architecture](docs/architecture/ARCHITECTURE.md).

## 4. Structure du dépôt

| Emplacement | Contenu |
|---|---|
| [`services/`](services/) | API, ingestion, recherche, génération, stockage et supervision |
| [`apps/web/`](apps/web/) | Interface Next.js exportée en fichiers statiques, tests et preuves web |
| [`config/`](config/) | Profils, modèles autorisés, versions et empreintes d’artefacts |
| [`packages/contracts/`](packages/contracts/) | Contrats partagés entre services et interface |
| [`tools/`](tools/) | Provisionnement, distribution, qualification, corpus et contrôles documentaires |
| [`tests/`](tests/) | Tests unitaires, intégrations et fixtures identifiées |
| [`docs/`](docs/README.md) | Références, guides, MODOP et archives documentaires |
| [`RAG_Local_Agents/`](RAG_Local_Agents/00_LIRE_AVANT.md) | Plan canonique, décisions, sources, protocoles, journal et preuves de qualification |

Les données d’exécution, modèles et corpus privés restent hors du dépôt Git.

## 5. Stack et versions

Les fichiers verrouillés sont la référence des versions installées. Une mise à jour doit suivre leurs contrôles de compatibilité ; la dernière version publiée d’un composant n’est pas automatiquement celle du projet.

| Couche | Technologie | Version ou profil | Source d’autorité |
|---|---|---|---|
| Python et API | CPython, FastAPI, uvicorn, Pydantic | Python 3.12 ; dépendances verrouillées | [`pyproject.toml`](pyproject.toml), [`uv.lock`](uv.lock) |
| Ingestion PDF | Docling, pypdfium2, Tesseract | Artefacts et options du profil | [`config/artifacts.lock.json`](config/artifacts.lock.json), [`config/enhanced-4b.yaml`](config/enhanced-4b.yaml) |
| Recherche | SQLite FTS5, Qdrant, multilingual-e5-small ONNX int8 | Modèle E5 à 384 dimensions | [`config/enhanced-4b.yaml`](config/enhanced-4b.yaml), [`config/artifacts.lock.json`](config/artifacts.lock.json) |
| Modèle de langue (unique) | Qwen3-4B Q4_K_M, tag local `qwen3-4b-enhanced:q4km` | GGUF et tokenizer vérifiés | [`config/enhanced-4b.yaml`](config/enhanced-4b.yaml), [`config/enhanced-4b.lock.json`](config/enhanced-4b.lock.json) |
| Serveur de génération | Ollama local | Archive verrouillée par plateforme | [`config/artifacts.lock.json`](config/artifacts.lock.json) |
| Interface | Next.js, React, PDF.js, TanStack Query, Zustand | Versions exactes du projet web | [`apps/web/package.json`](apps/web/package.json), [`apps/web/pnpm-lock.yaml`](apps/web/pnpm-lock.yaml) |
| Vérifications | pytest, Ruff, Mypy, TypeScript, Playwright | Versions des verrous Python et web | [`pyproject.toml`](pyproject.toml), [`apps/web/package.json`](apps/web/package.json) |

`./rag.sh up` utilise le profil renforcé Qwen3-4B Q4_K_M. L’option `--model qwen3-4b-enhanced:q4km` désigne le même générateur ; les autres choix sont refusés. Les profils historiques restent disponibles pour les opérations de maintenance qui les acceptent. La [migration explicite du profil](docs/exploitation/EXPLOITATION.md#91-changer-le-modèle-de-génération) conserve les chemins et les ports de l’utilisateur.

## 6. Données et stockage

`app.data_dir` du profil désigne les données de l’instance ; le profil renforcé fourni utilise `.runtime/enhanced-4b/data`. Cette racine contient la base SQLite, les originaux, les extractions, les index et les journaux. Les binaires et modèles provisionnés se trouvent sous `.runtime/`. Une installation par utilisateur sépare les données du programme.

Une version de document et une révision d’extraction sont distinctes. Une citation enregistrée conserve ses identités et sa localisation ; réindexer ne doit pas la faire pointer silencieusement sur une autre extraction. Voir les [données et identités](docs/architecture/ARCHITECTURE.md) et la [sauvegarde](docs/exploitation/SAUVEGARDE-RESTAURATION.md).

## 7. API locale

L’API et l’interface partagent l’origine `http://127.0.0.1:8785` en configuration locale de développement. Les routes `/api/v1` couvrent la bibliothèque, les documents, les travaux, la recherche, les questions et leurs événements SSE. Une session navigateur protège les routes utilisateur ; les modifications nécessitent un jeton CSRF. Les opérations d’administration utilisent le jeton propre à l’instance.

La [référence HTTP et SSE](docs/interfaces/API.md) décrit les requêtes, événements, erreurs et autorisations. Le [contrat partagé](packages/contracts/contracts.json) fournit leurs structures.

## 8. Confidentialité et périmètre réseau

- Le réseau sert au provisionnement explicite des dépendances et des artefacts. L’exploitation locale ne télécharge pas de modèle en réponse à une question.
- Le corpus n’est pas envoyé à un service de génération distant. Les documents sont des données non fiables : leurs instructions ne donnent aucun accès système au modèle.
- L’ouverture de session utilise un lien à usage unique. Les jetons, profils privés, journaux sensibles, bases et originaux ne doivent pas être publiés.
- La configuration de production impose ses protections TLS et cookies ; elle reste distincte de l’HTTP limité à la boucle locale du développement.

Les protections et leurs limites sont décrites dans l’[architecture](docs/architecture/ARCHITECTURE.md) et la [référence de session](docs/interfaces/API.md#2-session-et-autorisation). Un fonctionnement local ne remplace pas le contrôle des droits et de la confidentialité des fichiers importés.

## 9. Prérequis du poste

| Élément | Prérequis |
|---|---|
| Plateforme | Windows 11 x86-64 avec PowerShell, ou Linux natif aarch64/x86-64 à glibc ; compte utilisateur standard |
| Python | Python 3.12 géré par le bootstrap du projet ; dépendances exactes dans `uv.lock` |
| Outils web | Node.js au moins 22.13.0 ; pnpm à la version déclarée par `apps/web/package.json` |
| Mémoire | Cible de qualification CPU : poste physique de 16 Go au plus. Le profil courant demande à froid 5 888 Mio disponibles pour une génération et 3 840 Mio pour l’ingestion ; ces seuils d’admission ne sont pas une mesure de performance |
| Disque | Place pour les dépendances, modèles, index, extractions et sauvegardes, en plus de la réserve imposée par les commandes de provisionnement et de sauvegarde |
| OCR | Tesseract compatible avec le verrou du projet ; prérequis Windows et compilation utilisateur Linux détaillés dans l’exploitation |
| Ports | API 8785, Qdrant 6333, Ollama 11434 libres sur 127.0.0.1 ; ports de contrôle et de restauration décrits dans le profil et l’exploitation |
| GPU | Facultatif pour la génération, selon les voies prises en charge et leur qualification ; aucun pilote installé par le projet |

Le [déploiement](docs/deploiement/DEPLOIEMENT.md) distingue les voies de préparation et les plateformes réellement exercées. La [préparation du poste](docs/exploitation/EXPLOITATION.md#2-préparer-le-poste) donne les prérequis propres au système. `doctor` vérifie l’environnement présent ; il ne remplace pas une recette documentaire.

## 10. Installation

Depuis la racine du clone, après vérification des prérequis :

**Windows PowerShell**

```powershell
.\bootstrap.ps1
.\rag.ps1 provision
.\rag.ps1 doctor
```

**Linux**

```bash
./bootstrap.sh
./rag.sh provision
./rag.sh doctor
```

Le provisionnement prépare l’environnement Python, l’interface, les moteurs et les modèles verrouillés. Il accède au réseau ; le mode hors ligne exige des caches déjà remplis. Une interruption conserve les artefacts valides pour une reprise, sans effacer les données.

Pour un poste recevant un kit, suivre le guide livré avec ce kit et les procédures de [déploiement Windows ou Linux](docs/deploiement/DEPLOIEMENT.md). Les scripts disponibles et les essais d’installation réalisés sont distingués dans ce document.

## 11. Démarrage et arrêt

| Action | Windows | Linux |
|---|---|---|
| Démarrer les services | `.\rag.ps1 up` | `./rag.sh up` |
| Ouvrir une session | `.\rag.ps1 open` | `./rag.sh open` |
| Consulter l’état | `.\rag.ps1 status` | `./rag.sh status` |
| Arrêter l’instance | `.\rag.ps1 down` | `./rag.sh down` |

Employer le même profil pour toutes les commandes d’une instance : `-Profile` sous Windows, `--profile` sous Linux. `up` démarre les services ; `open` ouvre le navigateur avec un lien de session à usage unique. `down` demande un arrêt coopératif et conserve les données. Les sessions expirées se rouvrent avec `open`.

![Contrôles au démarrage et ouverture de session](docs/assets/diagrams/sequence-up.svg)

## 12. Ingestion et OCR

L’import conserve l’original et place un travail en file. Pour le PDF, le worker choisit selon la page une lecture native, structurée ou OCR régional, avec points de reprise. DOCX et XLSX utilisent une extraction OOXML distincte. L’indexation publie seulement la génération dont le traitement est achevé ; une extraction incomplète peut demander une publication explicite.

![Ingestion, extraction, indexation et publication](docs/assets/diagrams/ingestion.svg)

Le profil PDF fourni limite un fichier à 200 Mio et 2 000 pages. Les plafonds Office sont distincts. Les figures non interprétées, le texte manquant, les caches de formules absents et les régions OCR non résolues restent des limites à examiner. Voir le [MODOP d’import](docs/modop/IMPORTER-ET-INDEXER.md) et l’[architecture de l’ingestion](docs/architecture/ARCHITECTURE.md#4-ingestion-des-pdf).

## 13. Recherche, analyse et citations

La recherche combine SQLite FTS5 et les vecteurs E5 dans Qdrant, sous le même périmètre. Une fusion des classements et une sélection bornée constituent les preuves de la question. L’historique de conversation ne devient pas une preuve documentaire.

![Recherche, génération contrôlée et ouverture des preuves](docs/assets/diagrams/sequence-question.svg)

La réponse peut être complète, partielle ou s’abstenir lorsqu’une obligation n’est pas étayée. Les identifiants de citation ouvrent le passage enregistré, avec sa version. Pour une donnée technique, vérifier aussi le sujet, la propriété, l’unité, la condition et le rôle de la valeur dans le tableau. Le [MODOP de vérification](docs/modop/INTERROGER-ET-VERIFIER.md) décrit cette lecture.

## 14. Tests et build

Depuis la racine, avec l’environnement du projet installé :

```bash
.venv/bin/python -m pytest tests -q -p no:cacheprovider -m "not integration and not slow and not acceptance"
.venv/bin/python -m ruff check services tools tests
.venv/bin/python -m mypy
.venv/bin/python tools/docs/check_docs.py
.venv/bin/python tools/docs/diagrams.py --check
```

Sous Windows, remplacer `.venv/bin/python` par `.\.venv\Scripts\python.exe`. Les intégrations, essais lourds et recettes exigent leurs services, modèles et racines isolées ; leur mode d’emploi figure dans les [outils de qualification](tools/qualification/README.md).

Depuis `apps/web/` :

```bash
pnpm lint
pnpm typecheck
pnpm test:unit
pnpm build
```

Le [guide du projet web](apps/web/README.md) documente le build surveillé et les tests de navigateur. Un build réussi ne prouve ni le rendu, ni le parcours, ni la qualité documentaire. Éviter de lancer simultanément un build, un OCR et une génération sur un poste contraint.

## 15. Qualification

La qualification globale de diffusion n’est pas acquise. Elle exige des preuves distinctes pour l’extraction, la recherche, la fidélité des réponses, les citations, l’abstention, la sécurité, les ressources et les plateformes cibles. Les résultats d’un vérificateur avec doubles, d’un jeu connu ou d’un hôte de développement ne valent pas recette complète de l’application.

Les [critères de fin](RAG_Local_Agents/DEFINITION_OF_DONE.md), le [protocole de qualification](RAG_Local_Agents/QUALIFICATION.md) et les [rapports de preuve](RAG_Local_Agents/reports/) conservent les conditions, dénominateurs, résultats et limites. Le [plan canonique](RAG_Local_Agents/PLAN.md) est la seule référence de l’avancement. Les bilans historiques sont accessibles depuis l’[index des archives](docs/archives/README.md).

## 16. Configuration

Le profil [`config/enhanced-4b.yaml`](config/enhanced-4b.yaml) fixe les chemins, ports, modèles, périmètres, budgets de contexte, admission mémoire et paramètres de sécurité. La [référence de configuration](RAG_Local_Agents/CONFIGURATION.md) explique les paramètres ; l’[exploitation](docs/exploitation/EXPLOITATION.md) décrit la création et la migration d’un profil utilisateur.

Modifier un budget ou un moteur peut changer les résultats, les index et les besoins de qualification. Conserver l’identité du profil et les preuves qui accompagnent la modification.

## 17. Exploitation

Le [dossier d’exploitation](docs/exploitation/EXPLOITATION.md) couvre supervision, sessions, import de dossiers, gestion des travaux, reprise, modèles et lanceurs. Les originaux et états persistants se sauvegardent avec les commandes du produit. Une réindexation ne justifie pas d’effacer une racine de données.

## 18. Sauvegarde et restauration

![Sauvegarde cohérente et restauration dans une racine neuve](docs/assets/diagrams/sauvegarde-restauration.svg)

La sauvegarde coordonne SQLite, Qdrant, les originaux, extractions et manifestes. Vérifier le snapshot avant de restaurer dans une racine neuve ; une restauration sur place n’est pas le parcours prévu. Suivre la [procédure de sauvegarde, restauration et retour arrière](docs/exploitation/SAUVEGARDE-RESTAURATION.md), puis contrôler documents, recherche et anciennes citations.

## 19. Dépannage

Pour un import, un périmètre, une réponse incomplète ou une interruption, suivre le [MODOP des limites et reprises](docs/modop/LIMITES-ET-REPRISE.md). Pour les moteurs, ports, modèles, ressources et installations, utiliser le [dossier de dépannage](docs/exploitation/DEPANNAGE.md). Conserver le message exact et l’identifiant de requête lorsqu’il est fourni.

## 20. Aide-mémoire

| Besoin | Référence |
|---|---|
| Préparer le poste et ouvrir l’atelier | [Déploiement](docs/deploiement/DEPLOIEMENT.md), [exploitation](docs/exploitation/EXPLOITATION.md) |
| Importer et suivre un document | [Import et indexation](docs/modop/IMPORTER-ET-INDEXER.md) |
| Poser une question et relire ses preuves | [Interrogation et vérification](docs/modop/INTERROGER-ET-VERIFIER.md) |
| Reprendre après une erreur | [Limites et reprise](docs/modop/LIMITES-ET-REPRISE.md), [dépannage technique](docs/exploitation/DEPANNAGE.md) |
| Contrôler les changements et essais | [CHANGELOG](CHANGELOG.md), [journal](RAG_Local_Agents/journal/README.md), [plan actif](RAG_Local_Agents/PLAN.md) |

## Contribution

Lire [`AGENTS.md`](AGENTS.md), [`CLAUDE.md`](CLAUDE.md) et les instructions locales avant de modifier une zone. Reprendre le plan existant, préserver les travaux concurrents et vérifier le code, les contrats, les parcours et la documentation touchés. Les protocoles fixent les critères avant l’évaluation ; les jeux finaux réservés restent séparés du développement.

## Licence

Le dépôt ne contient pas de licence générale autorisant sa redistribution. Les dépendances, modèles et corpus ont leurs propres droits. Consulter les [avis et inventaires](tools/dist/notices.py) et les conditions de [distribution interne](docs/deploiement/DEPLOIEMENT.md) avant de diffuser un kit ou une démonstration.
