# Prendre en main l’atelier

**Rôle :** repères de navigation pour une première utilisation · **Propriétaire :** documentation utilisateur · **Statut :** Stabilisé · **Référence :** interface et contrats de `9930d5b`, relus le 6 décembre 2026 · **Mis à jour :** 2026-12-06 (UTC) · **Source de vérité :** composants `workspace`, `library-panel`, `scope-control`, `analysis-panel` et `help-menu` du projet web · **Remplace :** aucun document

## Préparer la session

L’atelier doit être installé et ses services démarrés. Depuis le dossier du programme, utiliser `.\rag.ps1 open` sous Windows ou `./rag.sh open` sous Linux, avec le profil de l’instance. Cette commande ouvre une session locale. Si la session expire, relancer `open` ; ne pas partager son lien d’ouverture.

L’[exploitation](../exploitation/EXPLOITATION.md#3-démarrer-et-ouvrir-latelier) décrit le démarrage. Le présent guide décrit les commandes de l’interface à la révision indiquée ; les essais exécutés et leurs limites restent dans le [journal](../../RAG_Local_Agents/journal/README.md).

Les [démonstrations filmées](../demonstrations/README.md#1-regarder-les-vidéos) montrent un import réel, la lecture d’un original et les refus d’une instance dont le moteur de réponse est absent. Elles sont sous-titrées en français ; leur [portée exacte](../demonstrations/README.md#5-conditions-et-portée-des-observations) est distincte du parcours nominal décrit ci-dessous.

## Se repérer

| Zone | Utilisation |
|---|---|
| **Bibliothèque** | Importer, filtrer les noms, parcourir les dossiers, cocher les documents et ouvrir un document |
| Lecteur central | Lire le document ouvert, changer de page ou d’unité, examiner les avertissements, retrouver un passage cité |
| **Périmètre** | Définir les documents ou passages sur lesquels porteront les prochaines questions et recherches |
| Panneau **Analyse** | Poser une question, retrouver un passage, demander une critique ou comparer des documents |
| **Suivi** | Examiner l’avancement, les limites et les actions disponibles des imports et réindexations |
| **Aide** | Consulter les raccourcis et la version affichée de l’interface |

Ouvrir un document ne le sélectionne pas automatiquement comme périmètre de question. De même, ouvrir une citation ne change pas le périmètre actif. Lire ce périmètre avant chaque envoi, particulièrement après avoir parcouru plusieurs documents.

![Bibliothèque à gauche, lecteur du PDF original au centre et panneau Analyse à droite, dans l’atelier à 1920 pixels](../assets/demos/2026-12-06/atelier-1920.png)

*Capture réelle du 6 décembre 2026 à 1 920 × 1 080. L’avertissement de préparation et les états d’erreur restent visibles ; cette image ne montre pas une ingestion réussie. [Autres largeurs et vidéos](../demonstrations/README.md). Document visible : [source W3C](https://www.w3.org/WAI/WCAG22/working-examples/pdf-complex-table/complex-table.pdf), © 2023 W3C®, [licence 2023](https://www.w3.org/copyright/document-license-2023/).*

## Effectuer un premier parcours

1. Dans la **Bibliothèque**, importer un document dont l’utilisation est autorisée. Le dépôt par glisser-déposer est aussi disponible.
2. Ouvrir le **Suivi**. Attendre la fin du traitement et examiner les limites ; le fichier peut être consultable avant que son contenu soit interrogeable.
3. Ouvrir le document. Vérifier qu’il s’agit de la bonne version et que les informations utiles ont été extraites.
4. Cocher le document dans la bibliothèque. Dans **Périmètre**, choisir **Documents sélectionnés**, puis **Appliquer**.
5. Dans **Recherche**, saisir une expression réellement présente ou une référence technique, puis **Rechercher**. Ouvrir un passage retrouvé.
6. Dans **Question**, demander une information précise sur ce périmètre, puis **Envoyer**.
7. Lire le statut final et les éventuelles réserves. Ouvrir chaque citation utile et contrôler la source avant d’utiliser la réponse.

Un essai sans résultat ne prouve pas que l’information est absente : l’index peut être incomplet, l’extraction limitée ou le périmètre trop étroit. Le [MODOP des limites](../modop/LIMITES-ET-REPRISE.md) distingue ces situations.

## Choisir le mode

| Onglet | Usage | Limite à garder à l’esprit |
|---|---|---|
| **Recherche** | Retrouver une expression, un identifiant ou une notion et ouvrir les passages | Aucun modèle de réponse n’est appelé ; l’index peut ne pas couvrir tout le document |
| **Question** | Demander un fait ou une explication à partir des sources du périmètre | La présence d’une citation n’est pas une garantie de bonne interprétation |
| **Critique** | Examiner les sources retrouvées en fonction de la demande formulée | Ce mode n’effectue pas une vérification exhaustive du document et ne recalcule aucune formule XLSX |
| **Comparer** | Comparer des informations présentes dans deux à quatre documents sélectionnés | Des conditions différentes ou des données absentes peuvent empêcher une comparaison complète |

Le [MODOP d’interrogation](../modop/INTERROGER-ET-VERIFIER.md) détaille les périmètres, questions complexes, tableaux, figures et citations.

## Utiliser les raccourcis

| Raccourci | Action |
|---|---|
| `Ctrl+B` ou `⌘+B` | Replier, masquer ou afficher la bibliothèque ; ouvre ou ferme son panneau sur un écran étroit. Sans effet pendant la saisie d’une question |
| `Ctrl+Entrée` ou `⌘+Entrée` | Envoyer depuis la zone de saisie |
| Flèches, `Début`, `Fin` sur les onglets d’analyse | Déplacer le choix entre les onglets |
| Flèches sur un séparateur | Ajuster la largeur d’un panneau |
| `Échap` | Fermer le panneau ou la boîte de dialogue active |

Les raccourcis du lecteur PDF sont précisés dans le menu **Aide**. Leur disponibilité dépend de l’élément qui possède le focus.

## Retrouver une question et quitter

Dans **Anciennes questions**, choisir une question enregistrée. Son affichage conserve les informations disponibles de cette question ; il ne remplace pas le périmètre actif des prochains envois. Une référence ancienne doit rester liée à sa version et sa révision.

Pour arrêter les services, utiliser la commande `down` avec le même profil que `up`. Fermer seulement l’onglet navigateur ne signifie pas que les services sont arrêtés. La fermeture de l’instance conserve les documents et l’état enregistré des travaux.

## Références

- [Interface utilisateur](../../apps/web/src/components/workspace.tsx), [périmètre](../../apps/web/src/components/scope-control.tsx), [modes et questions](../../apps/web/src/components/analysis-panel.tsx), [raccourcis](../../apps/web/src/components/help-menu.tsx).
- [Importer et indexer](../modop/IMPORTER-ET-INDEXER.md), [interroger et vérifier](../modop/INTERROGER-ET-VERIFIER.md), [limites et reprise](../modop/LIMITES-ET-REPRISE.md).
