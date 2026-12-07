# Deuxième tentative CI I7 — preuves du 7 décembre 2026

**Statut :** échec portable ; aucune exécution native et FINAL fermé.

L’archive GitHub originale est conservée intégralement et vérifiée par le SHA256
renvoyé par Actions. Les onze membres du manifeste interne sont vérifiés avant
publication. `native-proof.json` décrit les chemins et octets **dans cette archive**.
Les trois DOCX et leurs annotations inchangées restent également dans le ZIP.

Le JUnit est fourni sous compression gzip sans perte. Les deux journaux lisibles
ont seulement perdu la décoration ANSI et les espaces en fin de ligne ; les
empreintes des originaux figurent dans `receipt.json`. Les autres JSON/logs
sont des copies exactes. Le bilan complet est 5 654 PASS, 2 FAIL, 24 SKIP,
48 désélections ; les deux échecs et leur trace ne sont pas supprimés.

Les pièces `process-*` documentent le défaut du sous-reaper avant/après correction
avec le même test réel et la suite ciblée. Elles n’exécutent aucun moteur natif.
La vérification du bootstrap et de la suite complète appartient au run distant.
