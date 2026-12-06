# De la source documentaire à la réponse

**Rôle :** expliquer les principes, contrôles et limites de la chaîne de preuves · **Propriétaire :** architecture et qualification documentaire · **Statut :** Stabilisé · **Référence :** mécanismes de `9930d5b` et sources primaires consultées le 6 décembre 2026 · **Mis à jour :** 2026-12-06 (UTC) · **Source de vérité :** code API et ingestion, profils, protocoles et publications cités · **Remplace :** aucun document

## Trois questions différentes

Une réponse exploitable doit distinguer trois propriétés : le passage cité existe dans la bonne version, ce passage soutient l’affirmation publiée, et cette affirmation répond à la question. Une empreinte ou une localisation protège la première propriété. Elle ne démontre pas à elle seule les deux autres.

Le projet conserve donc les originaux et révisions, sélectionne des passages dans un périmètre explicite, construit un catalogue de preuves et vérifie la restitution. Ces contrôles sont bornés par les formats, les relations et la grammaire reconnus. L’[architecture technique](ARCHITECTURE.md) décrit les modules et leurs interfaces ; le présent document explique ce que leurs résultats permettent de conclure.

## Extraction et représentation

L’extraction transforme un fichier en éléments utilisables pour la recherche. Elle peut perdre un signe, un en-tête de tableau, un indice ou une relation entre une note et sa valeur. Une phrase fidèle à l’extraction peut alors rester fausse par rapport à l’original.

| Niveau | Information conservée | Défaut qui reste possible |
|---|---|---|
| Original et version | Fichier importé, format, identité et empreinte | Original incomplet, erroné ou non pertinent |
| Révision d’extraction | Pipeline, contenu extrait, couverture et localisation | Mauvaise lecture OCR, cellule mal associée, figure non interprétée |
| Fragment de recherche | Texte, contexte et liens de provenance | Contexte nécessaire situé dans un autre fragment |
| Relation documentaire | Sujet, grandeur, propriété, valeur, unité, rôle et condition reconnus | Portée de négation, qualificatif ou exception hors grammaire |

Le choix d’un OCR régional et de routes natives ou structurées limite les traitements inutiles ; il ne garantit pas la fidélité de toutes les pages. Les DOCX/XLSX suivent leurs structures OOXML et conservent leurs localisations propres. Le produit ne doit pas inventer un numéro de page Word ou attribuer à un cache de formule la valeur d’un recalcul.

Les composants et limites de chaque format sont dans [l’ingestion](ARCHITECTURE.md#4-ingestion-des-pdf). Pour vérifier une donnée technique, la revue revient jusqu’à la région, au tableau ou à la cellule de l’original.

## Recherche et sélection

La génération augmentée par recherche associe un générateur à une mémoire documentaire externe ; l’article de [Lewis et al., NeurIPS 2020](https://arxiv.org/abs/2005.11401v4) décrit une architecture entraînée selon ce principe. L’atelier utilise une chaîne locale de recherche puis de restitution ; il ne reproduit ni l’entraînement ni les résultats de cet article.

Le projet combine la recherche lexicale et les embeddings E5. La première aide à retrouver les expressions et identifiants, la seconde des proximités de formulation. Les deux branches appliquent le périmètre demandé avant leur fusion. Un classement élevé demeure une mesure de recherche, pas une preuve qu’un passage implique la réponse.

Le profil fixe un budget de fragments et de jetons. Sélectionner davantage de texte peut couvrir plus d’obligations, mais consomme mémoire et temps de génération ; sélectionner moins peut perdre la condition qui change le sens d’une valeur. La sélection par propriété vise à conserver les preuves nécessaires à la question dans ce budget. Elle ne remplace pas une mesure du rappel sur des annotations indépendantes.

Sources du contrat local : [profil renforcé](../../config/enhanced-4b.yaml), [recherche et génération](ARCHITECTURE.md#5-recherche-contexte-et-génération), [protocole de qualification](../../RAG_Local_Agents/QUALIFICATION.md).

## Catalogue, relations et restitution

Le modèle reçoit un catalogue borné de preuves et produit une organisation de références. Le serveur contrôle les identifiants, les relations reconnues et le texte rendu. L’historique de conversation ne fournit pas de nouvelles preuves. Les faits d’une autre version ou d’un autre périmètre ne deviennent pas valides parce qu’ils ont été évoqués plus tôt.

L’appui d’une valeur ne se limite pas à sa présence littérale. « 24 V » peut désigner une entrée, une sortie, un maximum, une valeur typique ou une valeur exclue. Une demande de tension d’entrée doit lier cette propriété à la tension ; une demande simultanée de courant de sortie ne doit pas appliquer son qualificatif globalement à tous les nombres.

Le contrat distingue les relations utilisées pour répondre et l’extrait intégral conservé comme preuve. Le contexte cité peut contenir une autre propriété ; sa présence fidèle n’est pas en soi une hallucination. Il devient un défaut de pertinence si le système l’admet comme réponse à une propriété qui n’a pas été demandée.

Les mécanismes concernés sont [le contrat de réponse](../../services/api/answer_contract.py), [les portées littérales](../../services/api/literal_evidence.py) et [le catalogue et rendu structurés](../../services/api/structured_answer.py). Leur réussite sur des tests précis ne constitue pas un vérificateur sémantique universel.

## Appui, couverture et abstention

[FActScore, Min et al., EMNLP 2023](https://aclanthology.org/2023.emnlp-main.741/) évalue l’appui de faits atomiques. Cette distinction aide à éviter un verdict unique qui masquerait un mélange de faits soutenus et non soutenus. L’atelier n’utilise pas ici l’évaluateur de la publication et n’en reprend aucun score.

[ALCE, Gao et al., EMNLP 2023](https://aclanthology.org/2023.emnlp-main.398/) distingue notamment la justesse de la réponse et la qualité des citations. Le projet applique cette distinction à ses protocoles : citer une source existante ne suffit pas, et soutenir tous les faits publiés ne garantit pas que toutes les obligations de la question ont été couvertes.

| Contrôle | Question posée à l’évaluation |
|---|---|
| Fidélité de l’extraction | Le contenu et ses relations correspondent-ils à l’original ? |
| Couverture de recherche | Les preuves nécessaires ont-elles été retrouvées et conservées ? |
| Appui factuel | Chaque affirmation publiée est-elle soutenue dans ses conditions ? |
| Pertinence | Chaque relation admise répond-elle à une propriété demandée ? |
| Complétude | Toutes les obligations répondables ont-elles reçu une réponse ? |
| Abstention | La limite protège-t-elle d’un faux appui sans rejeter une preuve suffisante ? |
| Citation | Identité, localisation et passage permettent-ils de vérifier l’affirmation ? |

La coordination, les exceptions et les négations exigent des contre-exemples spécifiques. [ConjNLI, Saha et al., EMNLP 2020](https://aclanthology.org/2020.emnlp-main.661/) étudie l’inférence sur des phrases coordonnées en anglais. Il justifie la présence de telles difficultés dans les évaluations ; il ne valide pas les règles françaises ou les documents techniques du projet.

## Lire un résultat d’évaluation

Une campagne doit identifier ses documents, questions, annotations, révisions, modèles, configuration et conditions d’exécution avant de conclure. Les jeux de développement servent au diagnostic. Le jeu final réservé sert à évaluer le candidat figé ; un défaut découvert à son ouverture reste dans le résultat et ne doit pas devenir un réglage du même candidat.

Une évaluation contractuelle peut employer des doubles déclarés pour isoler l’admission des relations. Elle ne mesure alors ni OCR, ni retrieval, ni modèle. Une recette native mesure la chaîne qu’elle a réellement exécutée ; elle ne qualifie une autre plateforme, un autre corpus ou une autre enveloppe mémoire que si ces conditions ont été évaluées séparément.

Les erreurs, interruptions, abstentions injustifiées et cas non exécutés restent visibles. Le nombre de réussites doit être accompagné de son dénominateur et du critère mesuré. Les [critères de fin](../../RAG_Local_Agents/DEFINITION_OF_DONE.md) et les [rapports de campagne](../../RAG_Local_Agents/reports/) portent ces verdicts ; aucun taux général de fiabilité n’est déduit de ce document.

## Références et portée

| Source primaire | Version et consultation | Usage dans cette explication |
|---|---|---|
| [Lewis et al., RAG](https://arxiv.org/abs/2005.11401v4) | Article NeurIPS 2020, version arXiv v4 du 12 avril 2021 ; consulté le 6 décembre 2026 | Principe de génération alimentée par des passages recherchés ; architecture et mesures de l’article distinctes du produit |
| [Min et al., FActScore](https://aclanthology.org/2023.emnlp-main.741/) | EMNLP 2023, DOI 10.18653/v1/2023.emnlp-main.741 ; consulté le 6 décembre 2026 | Appui atomique, distinct de la couverture de la demande |
| [Gao et al., ALCE](https://aclanthology.org/2023.emnlp-main.398/) | EMNLP 2023, DOI 10.18653/v1/2023.emnlp-main.398 ; consulté le 6 décembre 2026 | Justesse et qualité des citations évaluées séparément |
| [Saha et al., ConjNLI](https://aclanthology.org/2020.emnlp-main.661/) | EMNLP 2020, DOI 10.18653/v1/2020.emnlp-main.661 ; consulté le 6 décembre 2026 | Portée des coordinations et limites des règles d’inférence |

Le registre [SOURCES.md](../../RAG_Local_Agents/SOURCES.md) conserve les références de conception et leurs conditions d’applicabilité. Ces publications sont des fondements méthodologiques ; elles ne revendiquent aucune performance actuelle de l’atelier.
