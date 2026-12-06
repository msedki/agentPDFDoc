# Preuves Firefox du 6 décembre 2026

**Rôle :** provenance et reproduction des observations UI · **Propriétaire :** intégration · **Statut :** observations acquises dans le périmètre décrit · **Référence :** deux captures distinctes, aucune qualification native I7 · **Mis à jour :** 2026-12-06 (UTC) · **Source de vérité :** rapports, empreintes et médias liés ci-dessous

## Séance enregistrée

Les deux vidéos de [la documentation utilisateur](../../../../docs/demonstrations/README.md)
ont été enregistrées de 22:48 à 22:49 UTC. Le navigateur est Firefox 155.0,
piloté par Playwright 1.63. L’API et Qdrant 1.19.1 sont réellement exécutés ;
le moteur Ollama est indisponible. Aucun endpoint n’est intercepté et aucune
réponse documentaire n’est simulée.

- [Rapport des actions et réponses HTTP](recordings-report.json).
- [Identité des 608 fichiers de travail au démarrage](capture-source-manifest.json).
  Les 173 fichiers web correspondent à `9930d5b`. Le HEAD au moment de cette
  capture est `8b3a7946`, avec des modifications backend en développement ;
  ce HEAD n’est donc pas présenté comme l’identité complète de l’application.
- [Identité des fichiers de l’export servi](recorded-web-export.json), relevée
  après les vidéos et avant la reconstruction suivante. Le fichier le précise :
  il ne s’agit pas d’une mesure effectuée pendant la capture. La provenance de
  build enregistrée annonce des sources web conformes à `9930d5b`.
- [Arrêt des services](instance-stop.json) : API et Qdrant sortis avec code 0,
  sans arrêt forcé, ports 18875 et 16345 fermés.

Les 14 contrôles portent sur l’import, la lecture de l’original, l’exécution
des commandes de zoom/rotation, les états d’erreur, le périmètre, les refus
HTTP, l’aide clavier et l’absence de débordement horizontal à quatre largeurs.
Dans cette première séance, le zoom et la rotation sont filmés mais leurs
valeurs finales ne sont pas automatiquement assertées. La surveillance des
erreurs JavaScript et des requêtes externes concerne les deux contextes vidéo ;
elle ne couvrait pas le troisième contexte des captures de largeur.

Les quatre POST de recherche/questions rendent 409 `no_document_in_scope`.
Ce refus technique précède toute réponse documentaire : il ne valide ni la
recherche, ni les réponses sourcées, ni une abstention fondée sur des preuves.

## Reprise après correction d’affichage

À 23:07 UTC, une seconde instance réelle vérifie le changement CSS qui retire
la hauteur maximale des consignes d’état. L’ancienne capture à 390 pixels reste
conservée. Le [rapport de reprise](readiness-followup.json) mesure à cinq
largeurs (320, 390, 940, 1 366 et 1 920 pixels) un message entièrement visible,
sans débordement horizontal. Les erreurs JavaScript et requêtes externes sont
surveillées sur l’ensemble de ce contexte ; aucune n’est observée.

Cette reprise vérifie également le zoom affiché à 125 %, l’augmentation réelle
du canvas de 597 × 773 à 747 × 966, la rotation à 90° et son canvas de
597 × 461, puis le retour à 0° et 597 × 773. Ces assertions nouvelles ne sont
pas réattribuées à la première vidéo.

Les [sources](readiness-source-manifest.json), l’[export](readiness-web-export.json),
le [build](web-build-readiness.log) et l’[arrêt](readiness-instance-stop.json)
sont liés séparément. L’export contient le seul changement CSS non committé
au moment du build ; ce n’est pas un kit d’installation qualifié.

## Scripts et reproduction

Les scripts publiés sont les scripts effectivement exécutés :

- `start_demo.py` lance l’API et Qdrant dans une racine isolée avec les budgets
  du profil `enhanced-4b`, puis lance les tâches navigateur dans le même espace
  réseau que les services. Seuls les ports et emplacements de données changent.
- `record_firefox.mjs` effectue les interactions et écrit les WebM et SRT.
- `encode_videos.py` encode les MP4 H.264 sans coupe ni accélération, ajoute
  une bande de 96 pixels sous les images originales et y incruste les légendes.
- `readiness-start-demo.py` et `readiness-followup.mjs` exécutent la seconde QA.

Ils conservent les chemins de la séance, notamment le chemin de Node du runtime
de développement. Pour une autre machine, adapter explicitement ce chemin à
l’exécutable Node installé, sans changer les actions, assertions, modèles ou
budgets. Les dépendances Python/web, Firefox Playwright et le binaire Qdrant
verrouillé doivent être provisionnés. Les ports 18875, 16345 et 11478 doivent
être libres. Le moteur de réponse reste intentionnellement absent de cette
recette de situation dégradée.

Depuis la racine du dépôt, créer une racine `.runtime/qa/reprise-2026-12-06`
neuve, y copier les scripts, puis copier les deux originaux de
`docs/assets/demos/2026-12-06/documents/` vers son sous-dossier `documents/`.
Créer `browser_task.mjs` avec `await import('./record_firefox.mjs');`. Lancer
`start_demo.py` avec l’interpréteur du projet ; créer le fichier `run-browser`
dans cette racine déclenche la tâche. Après réception de `report.json`, créer
`stop-instance`, attendre la fin du lanceur et contrôler `instance-stop.json`.
Exécuter ensuite `encode_videos.py`. Les sorties existantes ne doivent pas être
réutilisées comme si elles provenaient d’une nouvelle séance.

Les sessions, jetons, bases de données, journaux privés et traces Playwright
contenant des cookies ne sont pas publiés. Les rapports publics conservent les
faits observés et remplacent les chemins absolus de la machine par `<repo>`.
Les documents originaux, leur licence W3C et leurs empreintes sont liés dans
la page des démonstrations. `SHA256SUMS` couvre les fichiers de preuve publics ;
`media-manifest.json` décrit les médias distribués.
