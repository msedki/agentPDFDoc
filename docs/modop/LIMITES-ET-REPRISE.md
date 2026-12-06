# Comprendre une limite et reprendre le travail

**Rôle :** procédure de diagnostic utilisateur pour imports, recherches et réponses · **Propriétaire :** documentation utilisateur · **Statut :** Stabilisé · **Référence :** messages et actions de `9930d5b`, relus le 6 décembre 2026 · **Mis à jour :** 2026-12-06 (UTC) · **Source de vérité :** états web, composants de session, bibliothèque, suivi et analyse ; référence API · **Remplace :** aucun document

## Distinguer les situations

Une extraction incomplète, une recherche sans résultat, une réponse partielle et un service indisponible n’ont pas la même cause. Relever le message exact et, lorsqu’il apparaît, l’identifiant de requête. Conserver les documents et l’état existant pendant le diagnostic.

| Observation | Vérification | Action |
|---|---|---|
| **Service local injoignable** | L’instance est-elle démarrée avec le profil attendu ? | Consulter `status`, puis le [dépannage](../exploitation/DEPANNAGE.md) ; rouvrir la session après rétablissement |
| Session expirée ou fermée | Les services sont-ils toujours disponibles ? | Relancer `open` avec le même profil ; ne pas réutiliser un ancien lien à usage unique |
| Aucun fichier transmis par la boîte de choix | Le navigateur a-t-il réellement remis les fichiers ? | Glisser-déposer les fichiers dans la bibliothèque |
| Refus d’un document | Format réel, chiffrement, dommage, volume ou quota indiqué | Corriger la cause précise ; conserver le résultat des autres fichiers du lot |
| **Index incomplet** | Quels documents sont encore en attente, partiels ou en erreur ? | Ouvrir le **Suivi**, traiter leurs états, puis relancer la recherche |
| **Aucun document demandé n’est indexé et autorisé** | Le périmètre choisi contient-il une version dont l’index est publié ? | Ouvrir le **Suivi**, corriger l’échec d’ingestion ou attendre la publication ; le refus ne prouve pas l’absence d’information dans l’original |
| **Aucun passage retrouvé** | Périmètre, termes recherchés et couverture de l’extraction | Reformuler ou élargir explicitement le périmètre ; ne pas conclure à l’absence documentaire |
| **Preuves insuffisantes** | La propriété demandée figure-t-elle dans les passages accessibles ? | Rechercher et ouvrir les sources ; compléter le corpus ou accepter une réponse partielle justifiée |
| **Précision nécessaire** | Objet, version, condition ou unité ambigus | Préciser la question en conservant le périmètre voulu |
| Sources contradictoires | Documents, versions et conditions de chaque valeur | Ouvrir toutes les sources concernées ; conserver la contradiction si elle ne peut pas être résolue |
| **En attente de mémoire disponible** | Autres travaux lourds actifs, diagnostic mémoire de l’instance | Laisser l’admission bornée se terminer ou annuler ; fermer les applications non nécessaires avant une nouvelle tentative |
| **Réponse interrompue**, annulée ou limitée par la longueur | Statut final et contenu effectivement reçu | Ne pas considérer le texte incomplet comme une réponse entière ; relancer une demande bornée après diagnostic |
| Citation impossible à ouvrir | Référence enregistrée et révision disponible | Conserver le diagnostic ; ne pas remplacer manuellement la preuve par une autre version |

## Reprendre une ingestion

1. Dans le **Suivi**, identifier le document, le traitement et son état.
2. Corriger la cause technique signalée, s’il y en a une.
3. Pour un état suspendu qui le permet, choisir **Reprendre l’indexation**.
4. Attendre le résultat et contrôler la couverture puis la publication.
5. Refaire une recherche bornée et ouvrir un passage pour vérifier le résultat.

Une reprise réutilise seulement les points que le produit considère valides. Elle ne doit pas être remplacée par l’effacement des extractions, de la base ou du stockage Qdrant. La [procédure d’incident](../exploitation/EXPLOITATION.md#8-reprendre-après-un-incident) concerne les cas qui dépassent les actions de l’interface.

## Exemple observé : échec avant ingestion

Dans la [démonstration réelle](../demonstrations/README.md#2-lire-un-original-avant-indexation), le Suivi affiche « Impossible de contrôler le runtime local avant ingestion. » pour les deux fichiers importés. L’API et Qdrant répondent, mais Ollama est absent. Les originaux restent conservés ; les recherches et questions sont ensuite refusées faute d’index publié.

![Le panneau Suivi des traitements affiche les deux échecs de contrôle du runtime local avant ingestion](../assets/demos/2026-12-06/erreur-ingestion.png)

*Capture du 6 décembre 2026. La vidéo montre le diagnostic et les refus ; elle ne montre pas une reprise aboutie. [Conditions et limites](../demonstrations/README.md#5-conditions-et-portée-des-observations). Document visible : [source W3C](https://www.w3.org/WAI/WCAG22/working-examples/pdf-complex-table/complex-table.pdf), © 2023 W3C®, [licence 2023](https://www.w3.org/copyright/document-license-2023/).*

Rétablir le service indiqué par le diagnostic, puis reprendre le traitement et vérifier sa publication avant de reposer la question. Une réponse refusée avant traitement ne permet pas de conclure sur la qualité du contenu documentaire.

## Reprendre une question

Si le flux d’événements se déconnecte, attendre l’état de connexion et consulter la question enregistrée ; une coupure d’affichage ne prouve pas que le calcul s’est arrêté. Éviter d’envoyer plusieurs fois la même demande pendant qu’elle demeure active.

Après une erreur définitive, relever le diagnostic, corriger la cause puis soumettre de nouveau. Une nouvelle tentative constitue une exécution distincte : son succès n’efface pas l’échec précédent. Pour une question trop large, décomposer les obligations et vérifier chacune dans les sources.

## Préparer un signalement utile

Indiquer l’action, le format de document, le périmètre, le message exact, l’état final et le résultat attendu. Ajouter l’identifiant de requête et la version de l’interface si disponibles. Pour partager une capture ou un journal, retirer les jetons de session, chemins privés et contenu documentaire non autorisé. Garder un document de reproduction public ou synthétique lorsque le document réel ne peut pas être diffusé.

## Vérifier la reprise

Le succès attendu doit correspondre à l’incident : connexion rétablie pour une session, index publié pour une ingestion, réponse terminée pour une question, et preuve ouverte pour une citation. Aucun de ces contrôles isolés ne qualifie la fidélité de toutes les réponses.

## Références

[Dépannage technique](../exploitation/DEPANNAGE.md), [exploitation](../exploitation/EXPLOITATION.md), [sauvegarde et restauration](../exploitation/SAUVEGARDE-RESTAURATION.md), [états affichés](../../apps/web/src/lib/status.ts), [messages API](../interfaces/API.md), [interrogation et vérification](INTERROGER-ET-VERIFIER.md).
