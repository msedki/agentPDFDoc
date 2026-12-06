# Importer, indexer et reprendre un document

**Rôle :** procédure d’import et de suivi documentaire · **Propriétaire :** documentation utilisateur · **Statut :** Stabilisé · **Référence :** bibliothèque, travaux et contrats de `9930d5b`, relus le 6 décembre 2026 · **Mis à jour :** 2026-12-06 (UTC) · **Source de vérité :** `library-panel.tsx`, `jobs-panel.tsx`, `document-tools.tsx`, API et règles d’ingestion · **Remplace :** aucun document

## Prérequis et résultat attendu

Utiliser une session ouverte, des services prêts et des documents PDF, DOCX ou XLSX autorisés. Conserver les originaux de travail. Un document chiffré, endommagé ou d’un format différent peut être refusé ; renommer son extension ne convertit pas son format.

L’import doit aboutir à une version enregistrée, un traitement identifiable et un état de publication explicite. La présence d’un fichier dans la bibliothèque ne suffit pas à établir que toutes ses pages ont été lues ou que son index est complet.

## Importer

1. Dans la **Bibliothèque**, utiliser **Importer des documents**, ou déposer les fichiers dans cette zone. La sélection de dossier utilise l’action dédiée de l’import.
2. Attendre le résultat du transfert. Si plusieurs fichiers sont sélectionnés, lire aussi les refus individuels : le succès d’un fichier ne valide pas les autres.
3. Si la boîte de choix se ferme sans transmettre de fichier, utiliser le glisser-déposer depuis le gestionnaire de fichiers.
4. Ouvrir le **Suivi** et retrouver le nom du document.
5. Attendre l’extraction puis l’indexation, ou traiter l’état qui demande une action.

Un fichier identique peut être reconnu. Si le résultat propose une reprise, reprendre le traitement existant ; ne pas multiplier les imports en supposant qu’ils vont créer un index différent. L’import d’un dossier par commande est détaillé dans l’[exploitation](../exploitation/EXPLOITATION.md#6-conduire-les-travaux-dingestion).

## Lire l’état et la couverture

![De l’import à la publication](../assets/diagrams/ingestion.svg)

| État affiché | Signification et action |
|---|---|
| **En attente** | Travail enregistré mais pas encore exécuté ; vérifier les travaux précédents |
| **Extraction en cours** ou **OCR en cours** | Contenu en cours de lecture ; la couverture peut encore évoluer |
| **Indexation en cours** | Passages préparés et écriture de l’index en cours |
| **Prêt** | Une génération est publiée ; examiner néanmoins les avertissements du document |
| **Extraction partielle à publier** | Certaines informations manquent et la génération attend une décision explicite |
| **Extraction partielle** | Une extraction avec limites est publiée ou disponible selon le contexte ; lire la couverture et l’avertissement de publication |
| **En pause**, **Point de reprise enregistré** ou **Interrompu** | Reprise manuelle proposée dans le suivi |
| **Erreur** ou **Échec** | Traitement non terminé ; conserver le diagnostic et appliquer la correction indiquée |

Les libellés exacts et leur portée sont définis dans [les états de l’interface](../../apps/web/src/lib/status.ts). Le **Suivi** distingue une extraction terminée d’un travail remplacé par un traitement plus récent.

## Exemple filmé : lire un original non indexé

La [première vidéo](../demonstrations/README.md#1-regarder-les-vidéos) montre le transfert de deux fichiers publics PDF/DOCX, puis la lecture du PDF avec zoom et rotation. Le service accepte les originaux, mais le Suivi rapporte ensuite un échec de contrôle du runtime avant ingestion. Le document reste visible et non indexé ; aucune extraction ni publication réussie n’est démontrée.

![Le tableau du PDF original est lisible alors que les documents sont en erreur et que l’extraction n’est pas publiée](../assets/demos/2026-12-06/lecture-tableau.png)

*Capture réelle du 6 décembre 2026. La structure visible appartient à l’original ; sa présence à l’écran ne valide pas les cellules extraites. [Conditions de la démonstration](../demonstrations/README.md#5-conditions-et-portée-des-observations). Document : [source W3C](https://www.w3.org/WAI/WCAG22/working-examples/pdf-complex-table/complex-table.pdf), © 2023 W3C®, [licence 2023](https://www.w3.org/copyright/document-license-2023/).*

## Examiner une extraction partielle

1. Ouvrir le document et ses avertissements. Repérer les pages, régions ou unités non traitées.
2. Comparer la zone utile à l’original : en-têtes, valeurs, signes, unités, notes et légendes.
3. Si du contenu nécessaire manque, corriger la source ou la cause technique avant de relancer ; ne pas accepter la publication pour faire disparaître l’avertissement.
4. Si l’usage permet une recherche sur la seule partie disponible, choisir **Utiliser cette extraction partielle** dans le **Suivi**, puis vérifier son état de publication.
5. Après publication, conserver les limites dans l’interprétation des recherches et réponses. Une publication partielle ne rétablit pas le contenu manquant.

Les figures non interprétées peuvent être publiées avec un avertissement. Elles restent consultables comme images lorsqu’elles sont disponibles, sans être réputées comprises par le modèle.

## Reprendre ou réindexer

Pour un travail suspendu, utiliser **Reprendre l’indexation** dans le **Suivi**. Pour une version déjà prête, partielle ou en erreur, ouvrir **Actions et versions du document**, puis **Réindexer ce document** lorsque l’action est disponible. Si le résultat signale un traitement existant à reprendre, utiliser **Reprendre le traitement**.

La réindexation ne doit pas remplacer une ancienne citation par la révision courante. Après l’opération, vérifier la recherche sur le document puis ouvrir une citation enregistrée avant la réindexation. Si sa révision n’est pas disponible, l’interface doit l’indiquer ; ne pas assimiler le document courant à la preuve ancienne.

L’action **Annuler ce traitement** arrête le travail concerné. **Retirer de la bibliothèque** demande une confirmation distincte : le document ne sera plus recherché, ses travaux sont annulés et le retrait de l’index est programmé ; ses originaux et versions restent enregistrés. Ce retrait n’est pas une procédure d’effacement physique des données.

## Vérifier le résultat

- Le document et sa version sont consultables ; les limites sont visibles.
- L’état de publication correspond à la décision prise.
- Une recherche dans le document retrouve un passage effectivement présent.
- L’ouverture du passage conduit à la bonne page, au bon élément DOCX ou aux bonnes cellules XLSX.
- Les échecs et reprises restent identifiables dans le suivi.

Ces observations valident le parcours exécuté, pas la fidélité de l’ensemble du corpus. Les erreurs de lecture ou d’association de cellules demandent des contrôles documentaires spécifiques.

## Références

[Ingestion PDF et Office](../architecture/ARCHITECTURE.md#4-ingestion-des-pdf), [exploitation des travaux](../exploitation/EXPLOITATION.md#6-conduire-les-travaux-dingestion), [API](../interfaces/API.md), [bibliothèque](../../apps/web/src/components/library-panel.tsx), [suivi](../../apps/web/src/components/jobs-panel.tsx), [actions documentaires](../../apps/web/src/components/document-tools.tsx).
