# Démonstrations de l’atelier

**Rôle :** vidéos, captures et documents permettant de comprendre les parcours effectivement observés · **Propriétaire :** documentation utilisateur et qualification · **Statut :** Stabilisé · **Référence :** vidéos sur interface web inchangée de `9930d5b` à 22:48–22:49 UTC ; reprise CSS observée à 23:07 UTC · **Mis à jour :** 2026-12-06 (UTC) · **Source de vérité :** médias de cette séance, [provenance des documents](../assets/demos/2026-12-06/sources.json) et [journal de reprise](../../RAG_Local_Agents/journal/2026-12-06.md) · **Remplace :** aucun document

Ces démonstrations montrent l’import de deux documents publics, la lecture du PDF original et les contrôles d’une instance dont le moteur de réponse est indisponible. L’API et Qdrant sont réels ; Ollama est absent. L’ingestion échoue, les documents ne sont pas indexés et les recherches ou questions sont refusées. Cette situation permet de voir la différence entre **consulter un original** et **interroger son contenu publié**.

Pour suivre le parcours nominal après installation, lire le [guide de prise en main](../guides/PRISE-EN-MAIN.md). Les procédures détaillées couvrent l’[import et l’indexation](../modop/IMPORTER-ET-INDEXER.md), l’[interrogation et la vérification](../modop/INTERROGER-ET-VERIFIER.md) et les [limites et reprises](../modop/LIMITES-ET-REPRISE.md).

## Sommaire

1. [Regarder les vidéos](#1-regarder-les-vidéos)
2. [Lire un original avant indexation](#2-lire-un-original-avant-indexation)
3. [Comprendre le refus d’une question](#3-comprendre-le-refus-dune-question)
4. [Examiner les différentes largeurs](#4-examiner-les-différentes-largeurs)
5. [Conditions et portée des observations](#5-conditions-et-portée-des-observations)
6. [Documents, provenance et licence](#6-documents-provenance-et-licence)

## 1. Regarder les vidéos

Les deux vidéos sont accompagnées de sous-titres français au format SRT. Les durées ci-dessous sont celles des MP4 publiés, au format 1 366 × 864 ; elles ne mesurent pas une performance d’ingestion ou de génération.

| Vidéo | Durée du MP4 | Contenu | Sous-titres |
|---|---|---|---|
| [Importer et lire un original — MP4](../assets/demos/2026-12-06/01-import-lecture.mp4) | 35,92 s | Import PDF/DOCX, lecture du tableau PDF, zoom, rotation et consultation de l’échec dans le Suivi | [Français — SRT](../assets/demos/2026-12-06/01-import-lecture.fr.srt) |
| [Choisir un périmètre et comprendre les refus — MP4](../assets/demos/2026-12-06/02-perimetre-et-refus.mp4) | 41,88 s | Périmètre explicite, recherche, questions simple et composée, comparaison refusées, limites du mode Critique et aide clavier | [Français — SRT](../assets/demos/2026-12-06/02-perimetre-et-refus.fr.srt) |

### Repères de la première séquence

| Position approximative | Action observée |
|---|---|
| 00:00 | L’instance annonce que le moteur de réponse est indisponible |
| 00:04 | Deux originaux W3C sont importés |
| 00:09 | Le PDF original s’ouvre et son tableau est visible |
| 00:14 | La lecture est agrandie et le zoom réglé |
| 00:19 | La rotation change l’affichage |
| 00:24 | Le Suivi expose l’échec de contrôle du runtime avant ingestion |
| 00:30 | Le parcours rappelle que le document reste non indexé |

### Repères de la seconde séquence

| Position approximative | Action observée |
|---|---|
| 00:00 | Le PDF est choisi comme périmètre explicite |
| 00:05 | La recherche de `Blind` est refusée faute de document indexé |
| 00:10 | Une question simple reçoit le même refus technique |
| 00:14 | Une question composée reçoit le même refus |
| 00:19 | Les deux fichiers sont sélectionnés pour la comparaison ; l’envoi est refusé |
| 00:27 | L’onglet Critique affiche les limites de ce mode |
| 00:31 | L’aide est ouverte puis fermée avec Échap ; le focus revient au bouton |
| 00:35 | La portée des observations est rappelée |

## 2. Lire un original avant indexation

![Le PDF W3C est affiché dans le lecteur ; les deux documents de la bibliothèque sont en erreur et l’extraction n’est pas publiée](../assets/demos/2026-12-06/lecture-tableau.png)

*Capture réelle à 1 366 × 768. Le tableau appartient au PDF original ; son affichage ne valide ni son extraction ni l’association de ses cellules. [Source W3C](https://www.w3.org/WAI/WCAG22/working-examples/pdf-complex-table/complex-table.pdf), © 2023 W3C®, [licence 2023](https://www.w3.org/copyright/document-license-2023/).*

Le transfert des deux fichiers est accepté par l’API. Le lecteur PDF peut ensuite afficher l’original, même si aucune génération d’index n’est publiée. Les passages extraits, le sommaire et les actions qui en dépendent restent indisponibles. Les clics de zoom et de rotation ont été exécutés et enregistrés ; ce premier script ne vérifie pas automatiquement leurs valeurs obtenues. Les fichiers utilisés sont les originaux non modifiés dont les empreintes figurent en [section 6](#6-documents-provenance-et-licence).

![Le Suivi montre deux échecs avec le message Impossible de contrôler le runtime local avant ingestion](../assets/demos/2026-12-06/erreur-ingestion.png)

*Le Suivi conserve les deux échecs : « Impossible de contrôler le runtime local avant ingestion. » L’import accepté n’est pas présenté comme une ingestion réussie. Contenu documentaire : [source W3C](https://www.w3.org/WAI/WCAG22/working-examples/pdf-complex-table/complex-table.pdf), © 2023 W3C®, [licence 2023](https://www.w3.org/copyright/document-license-2023/).*

Pour reprendre ce type de situation, identifier le service indisponible avec le [dépannage](../exploitation/DEPANNAGE.md), rétablir les prérequis puis suivre la [procédure de reprise d’ingestion](../modop/LIMITES-ET-REPRISE.md#reprendre-une-ingestion). Les vidéos ne montrent pas cette reprise aboutie.

## 3. Comprendre le refus d’une question

![Le PDF est le périmètre actif ; le panneau Analyse affiche Aucun document demandé n’est indexé et autorisé](../assets/demos/2026-12-06/question-non-indexee.png)

*Le document est sélectionné, mais il n’est pas indexé. Le message est un refus de traitement. Contenu documentaire : [source W3C](https://www.w3.org/WAI/WCAG22/working-examples/pdf-complex-table/complex-table.pdf), © 2023 W3C®, [licence 2023](https://www.w3.org/copyright/document-license-2023/).*

Les quatre envois observés rendent HTTP 409, code `no_document_in_scope`, avec le message « Aucun document demandé n’est indexé et autorisé. » :

| Mode | Saisie réellement envoyée |
|---|---|
| Recherche | `Blind` |
| Question simple | « Combien de participants figurent pour la catégorie Blind ? » |
| Question composée | « Pour Blind et Low Vision, comparez les participants et les bulletins terminés, en conservant les catégories. » |
| Comparer | « Comparez la structure des en-têtes des deux tableaux. » |

Ces refus interviennent avant une réponse documentaire. Ils ne démontrent ni l’absence de l’information dans les originaux, ni une abstention correctement étayée, ni la réussite d’une recherche ou d’une comparaison. La présence du nom Qwen3-4B dans le bandeau identifie la configuration ; elle ne prouve pas que le moteur est chargé.

## 4. Examiner les différentes largeurs

| Capture | Dimensions | Observation enregistrée |
|---|---|---|
| [Atelier à 1 366 pixels](../assets/demos/2026-12-06/atelier-1366.png) | 1 366 × 768 | Pas de débordement horizontal de la page mesuré |
| [Atelier à 1 920 pixels](../assets/demos/2026-12-06/atelier-1920.png) | 1 920 × 1 080 | Pas de débordement horizontal de la page mesuré |
| [Atelier à 940 pixels](../assets/demos/2026-12-06/atelier-940.png) | 940 × 760 | Pas de débordement horizontal de la page mesuré |
| [Atelier à 390 pixels](../assets/demos/2026-12-06/atelier-390.png) | 390 × 844 | Pas de débordement horizontal de la page mesuré ; l’avertissement de préparation est tronqué verticalement sur cette capture |

### Correction vérifiée après la première séance

L’avertissement tronqué de la capture à 390 pixels a conduit à retirer sa hauteur maximale. Une nouvelle séance Firefox à 23:07 UTC mesure un texte entièrement visible à **320, 390, 940, 1 366 et 1 920 pixels**, sans débordement horizontal. À 390 pixels, hauteur visible et hauteur du contenu valent toutes deux 98 pixels ; à 320 pixels, elles valent 116 pixels. Le [rapport de reprise](../../RAG_Local_Agents/reports/artifacts/firefox-reprise-2026-12-06/readiness-followup.json) conserve les mesures, les erreurs JavaScript et les requêtes externes surveillées dans ce nouveau contexte (aucune observée).

![Après correction, le message de préparation est entièrement lisible à 390 pixels](../assets/demos/2026-12-06/atelier-390-corrige.png)

*Nouvelle capture à 390 × 844. Les deux traitements sont encore en attente au moment de cette image ; elle n’atteste pas leur ingestion. Contenu documentaire : [source W3C](https://www.w3.org/WAI/WCAG22/working-examples/pdf-complex-table/complex-table.pdf), © 2023 W3C®, [licence 2023](https://www.w3.org/copyright/document-license-2023/).*

La reprise vérifie aussi le zoom affiché à 125 %, l’augmentation effective du canvas PDF, sa rotation à 90° puis le retour à 0°. Ces assertions complètent les clics filmés dans la première séance ; elles ne lui sont pas réattribuées. Les [preuves et scripts](../../RAG_Local_Agents/reports/artifacts/firefox-reprise-2026-12-06/README.md) distinguent les deux états de sources et leurs exports.

Ces observations portent sur les états affichés. Elles ne constituent pas une validation complète de l’usage sur mobile ou de l’accessibilité. L’aide fermée avec Échap et le retour du focus sont contrôlés séparément dans la seconde séquence.

## 5. Conditions et portée des observations

| Élément | Condition de la séance |
|---|---|
| Enregistrement | 6 décembre 2026, de 22:48 à 22:49 UTC |
| Navigateur et automatisation | Firefox 155.0, Playwright 1.63 |
| Services | API et Qdrant réels ; Ollama indisponible ; budgets du profil conservés |
| Simulation des routes | Aucune interception de route |
| Contrôles | 14 contrôles réussis : import, original visible, zoom/rotation, échec visible, périmètre, quatre refus, aide/focus et quatre largeurs |
| Erreurs JavaScript | Aucune erreur de page relevée pendant les deux séquences enregistrées |
| Réseau du navigateur | Aucune requête externe observée pendant les deux séquences enregistrées ; acquisition des documents effectuée auparavant |
| Documents | Deux originaux publics W3C, identifiés par taille et SHA-256 |

Le statut réussi de ces contrôles signifie que les actions, états et refus attendus ont été observés. **L’ingestion, l’OCR, les figures, l’extraction de tableaux, les citations et la génération ne sont pas qualifiés par cette séance.** Aucune recette native I7, performance générale ou installation sur une autre plateforme n’en est déduite. Les [observations et identités de capture](../../RAG_Local_Agents/reports/artifacts/firefox-reprise-2026-12-06/recordings-report.json), le [manifeste des sources](../../RAG_Local_Agents/reports/artifacts/firefox-reprise-2026-12-06/capture-source-manifest.json) et le [manifeste de l’export](../../RAG_Local_Agents/reports/artifacts/firefox-reprise-2026-12-06/recorded-web-export.json) sont publiés. Ce dernier a été relevé après la capture, avant toute reconstruction, et le déclare explicitement. Les preuves et les incidents restent rattachés au [journal de reprise](../../RAG_Local_Agents/journal/2026-12-06.md).

## 6. Documents, provenance et licence

Les fichiers téléchargés le 6 décembre 2026 à 22:31 UTC sont des exemples publics W3C/WAI des techniques WCAG 2.2. Les copies ci-dessous conservent les octets des originaux. Les [métadonnées de provenance](../assets/demos/2026-12-06/sources.json) contiennent URL, date de récupération, taille, empreinte, attribution et licence.

| Document utilisé | Original officiel | Contexte officiel | Taille |
|---|---|---|---|
| [PDF du tableau complexe](../assets/demos/2026-12-06/documents/w3c-complex-table.pdf) | [complex-table.pdf](https://www.w3.org/WAI/WCAG22/working-examples/pdf-complex-table/complex-table.pdf) | [Technique PDF20](https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF20), exemple de structure de tableau | 132 046 octets |
| [DOCX avec ligne d’en-tête](../assets/demos/2026-12-06/documents/w3c-table-header-row.docx) | [table-example-header-row.docx](https://www.w3.org/WAI/WCAG22/working-examples/pdf-table-headers/table-example-header-row.docx) | [Technique PDF6](https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF6), exemple d’en-têtes de tableau | 14 182 octets |

Empreintes SHA-256 des originaux :

```text
w3c-complex-table.pdf
c0bd0fc65103f2528e2fd6ece4c2529cce9dbbbdc0d333dc0d7e538550cd46c7

w3c-table-header-row.docx
9dd91304d70c43b66c6acade15d29c32c38eebd0ed8414dfe59d5eb9c0db7b16
```

Les originaux et leur contenu visible dans les captures relèvent de la [licence documentaire W3C, version 2023](https://www.w3.org/copyright/document-license-2023/), consultée le 6 décembre 2026. Leur statut est celui d’exemples de travail accompagnant WCAG 2.2 ; leur emploi ici ne constitue pas une approbation de cette application par le W3C.

Copyright © 2023 W3C®. This software or document includes material copied from or derived from [complex-table.pdf](https://www.w3.org/WAI/WCAG22/working-examples/pdf-complex-table/complex-table.pdf) and [table-example-header-row.docx](https://www.w3.org/WAI/WCAG22/working-examples/pdf-table-headers/table-example-header-row.docx).
