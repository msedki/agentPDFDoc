# Interroger les documents et vérifier les preuves

**Rôle :** procédure de recherche, question, comparaison et lecture des citations · **Propriétaire :** documentation utilisateur · **Statut :** Stabilisé · **Référence :** interface, périmètres et contrats de `9930d5b`, relus le 6 décembre 2026 · **Mis à jour :** 2026-12-06 (UTC) · **Source de vérité :** `scope-control.tsx`, `analysis-panel.tsx`, contrats API et règles de restitution · **Remplace :** aucun document

## Prérequis

Ouvrir une session et vérifier que les documents utiles disposent d’une extraction publiée. Lire les éventuelles limites d’ingestion. Une question porte sur le périmètre choisi au moment de son envoi ; l’ouverture d’un autre document ou d’une citation ne modifie pas ce périmètre.

Le résultat attendu est une réponse dont les informations utiles peuvent être contrôlées dans les sources, ou une limite expliquée quand les preuves ne suffisent pas. L’absence de réponse complète n’autorise pas à compléter les valeurs de mémoire.

## Définir le périmètre

1. Dans la barre supérieure, ouvrir **Périmètre**.
2. Choisir la portée adaptée ci-dessous et renseigner ses éléments.
3. Cliquer sur **Appliquer**.
4. Relire **Périmètre actif** dans le panneau **Analyse** avant l’envoi.

| Portée | Préparation |
|---|---|
| **Toute la bibliothèque** | Aucun document particulier à cocher |
| **Dossier et ses sous-dossiers** | Choisir un dossier existant |
| **Documents sélectionnés** | Cocher les documents dans la bibliothèque |
| **Pages du document ouvert** | Ouvrir un PDF et saisir les pages de début et de fin affichées |
| **Section du document ouvert** | Choisir une section extraite disponible dans la révision |
| **Texte sélectionné dans le document** | Sélectionner du texte qui correspond aux blocs extraits ; une sélection purement visuelle non reliée à l’extraction ne suffit pas |
| **Feuille du classeur ouvert** | Ouvrir le XLSX puis choisir une feuille disponible |
| **Plage de cellules** | Choisir la feuille et une plage A1, par exemple `B2:D12` |

Les feuilles masquées peuvent être accessibles. Une plage trop grande peut être refusée ; réduire explicitement le périmètre. L’application ne doit pas l’élargir silencieusement pour trouver une réponse.

## Retrouver un passage

1. Ouvrir l’onglet **Recherche**.
2. Saisir une expression, un identifiant ou une notion du document.
3. Cliquer sur **Rechercher** ou utiliser `Ctrl+Entrée`.
4. Examiner les cartes de résultat, leur localisation, leur version et la méthode d’extraction indiquée.
5. Cliquer sur **Ouvrir le passage** pour vérifier le contexte.

La recherche utilise l’index sans appeler le modèle de réponse. **Aucun passage retrouvé** ne prouve pas que l’information n’existe pas. Vérifier le périmètre et le **Suivi**, puis reformuler ou élargir explicitement la recherche.

## Poser une question simple ou composée

Choisir **Question** et formuler la propriété attendue avec son objet : par exemple « Quelle est la plage de tension d’entrée de cet équipement, et sous quelles conditions ? ». Cet exemple décrit une forme de question ; il ne préjuge ni des valeurs présentes dans votre document ni de la réponse du produit.

Pour une question composée, nommer les obligations séparément : grandeur, unité, condition, exception, période ou variante. Vérifier ensuite chacune dans les citations. Si une partie manque, une réponse partielle doit rester partielle ; une valeur de sortie ne justifie pas une valeur d’entrée et une limite maximale n’est pas une valeur nominale.

Pendant l’exécution, distinguer **Recherche des passages**, **Préparation des preuves**, **Rédaction en cours** et **En attente de mémoire disponible**. **Annuler** demande l’arrêt de la question ; attendre son état final. La réussite de l’envoi n’est pas encore une réponse terminée.

## Comparer et demander une critique

Pour **Comparer**, cocher entre deux et quatre documents puis appliquer **Documents sélectionnés**. Formuler le critère commun et les conditions à rapprocher. Une comparaison valable exige des propriétés comparables et des sources attribuées à chaque document. Si l’une manque ou utilise une autre condition, garder cette différence explicite.

L’onglet **Critique** examine les sources retrouvées dans le périmètre actif. Il n’effectue pas une revue exhaustive du document et ne recalcule pas les formules d’un classeur. Utiliser ses observations comme points de vérification reliés aux preuves.

## Relire une citation

1. Cliquer sur l’identifiant de source dans la réponse, ou sur **Ouvrir le passage**.
2. Vérifier le document et la version affichés.
3. Contrôler la localisation : page et passage PDF, élément DOCX, feuille et cellules XLSX.
4. Comparer l’extrait à l’original, en tenant compte des avertissements d’extraction.
5. Vérifier la relation complète : objet, propriété, valeur, unité, rôle et condition.

| Source | Points à contrôler |
|---|---|
| Tableau PDF ou DOCX | En-têtes de lignes et colonnes, cellules fusionnées, rôle minimum/typique/maximum, notes communes et exceptions |
| XLSX | Feuille, coordonnées, type de cellule, formule et cache ; une valeur de cache ne prouve pas qu’un recalcul a eu lieu |
| Figure ou schéma | Légende, axes, unités et renvois ; l’affichage de l’image ne prouve pas que son contenu a été interprété |
| Texte OCR | Signes, décimales, indices, unités et zones non résolues |
| Passage comparatif | Sujet de chaque valeur et conditions réellement communes ; ne pas déduire une équivalence du seul voisinage des nombres |

Une citation peut conserver une phrase entière comprenant des informations contextuelles non demandées. La fidélité de cet extrait et la pertinence des relations utilisées pour répondre sont deux contrôles distincts.

## Traiter l’incertitude

Si le statut ou le texte indique **Précision nécessaire**, préciser l’objet ou la condition. En cas de **Preuves insuffisantes**, vérifier l’index et le périmètre avant de reformuler. En cas de contradiction, ouvrir les sources concernées et comparer leurs versions et conditions ; ne choisir ni la valeur la plus récente ni la plus plausible sans preuve.

Le [MODOP des limites et reprises](LIMITES-ET-REPRISE.md) détaille les actions possibles. Les [principes et limites de la chaîne de preuves](../architecture/PREUVES-ET-LIMITES.md) expliquent pourquoi un contrôle technique de citation ne certifie pas à lui seul une réponse.

## Exemple filmé : un document sélectionné mais non indexé

La [seconde vidéo](../demonstrations/README.md#1-regarder-les-vidéos) montre un périmètre explicite, puis une recherche, une question simple, une question composée et une comparaison. Les quatre envois sont refusés avec `no_document_in_scope` : les documents importés n’ont pas d’index publié. Le message « Aucun document demandé n’est indexé et autorisé. » décrit ce prérequis manquant ; il n’est ni une réponse sur le contenu ni une abstention documentaire.

![Le PDF est sélectionné comme périmètre, mais le panneau Analyse refuse la question car aucun document demandé n’est indexé et autorisé](../assets/demos/2026-12-06/question-non-indexee.png)

*Capture réelle du 6 décembre 2026. Le moteur de réponse est absent de cette séance ; aucune génération, citation ou comparaison documentaire n’est qualifiée. [Saisies et portée des refus](../demonstrations/README.md#3-comprendre-le-refus-dune-question). Document : [source W3C](https://www.w3.org/WAI/WCAG22/working-examples/pdf-complex-table/complex-table.pdf), © 2023 W3C®, [licence 2023](https://www.w3.org/copyright/document-license-2023/).*

## Références

[Périmètres de l’interface](../../apps/web/src/components/scope-control.tsx), [modes, historique et citations](../../apps/web/src/components/analysis-panel.tsx), [statuts](../../apps/web/src/lib/status.ts), [référence API](../interfaces/API.md), [protocole de qualification](../../RAG_Local_Agents/QUALIFICATION.md).
