# Revue indépendante de la recette Firefox nominale — 7 décembre 2026

## Avis et périmètre

**Avis favorable au gel et au workflow proposé sur les cinq fichiers identifiés
ci-dessous.** Les trois défauts observés au cours de la revue sont corrigés.
Aucun autre défaut bloquant concret n'a été identifié dans les chemins examinés.

La revue porte sur le [contrôleur Python](../../tools/qualification/firefox_nominal_ci.py),
l'[enregistreur Firefox](../../tools/qualification/record_firefox_nominal.mjs),
les [tests du harnais](../../tests/unit/test_firefox_nominal_ci.py), le
[rapport de préparation](firefox-nominal-ci-2026-12-06.md) et le
[workflow proposé](../../.github/workflows/firefox-nominal-demo.yml).
Le réviseur n'a modifié aucun de ces fichiers.

## Défauts observés puis fermés

| Défaut | Observation initiale | Correction et vérification |
| --- | --- | --- |
| Liaison entre les traces et le parcours filmé | Le collecteur acceptait la validité d'une chaîne sans la relier aux questions, événements SSE, réponses persistées, profil et source observés. Les listes de requêtes et réponses Ollama étaient examinées séparément. | `query_trace_evidence()` lie les identités, le snapshot, le profil, les événements et le terminal exacts ; compare API/SSE à SQLite ; apparie les échanges Ollama et contrôle leurs identités, leur corps transmis et les métriques CPU. Les traces étrangères, incomplètes ou incohérentes sont refusées. |
| Médias absents ou altérés | La copie ignorait les fichiers absents et le prédicat de succès n'exigeait pas la présence des vidéos, des sous-titres ou des captures. | `media_evidence()` exige WebM, MP4, SRT, reçus navigateur et vidéo, ainsi que les sept captures. Les empreintes des médias, du SRT et du reçu navigateur doivent concorder avec le reçu vidéo ; les durées doivent être cohérentes. Les cas manquants ou altérés restent incomplets. |
| Formes différentes du périmètre `Scope` | Le nouveau vérificateur comparait directement le périmètre minimal du navigateur aux formes enrichies par les valeurs par défaut du produit et au snapshot utilisant `exclude_none=True`. Cette égalité rejetait un parcours cohérent. | La comparaison entre formes utilise le vrai modèle `Scope`. L'égalité exacte API/SQLite et trace/snapshot est conservée. Les fixtures utilisent désormais les vrais producteurs pour vérifier cette compatibilité. |

La première sonde de développement du prédicat de collecte obtenait un code
zéro et un statut nominal complet sans événements de début ou de fin de requête,
sans SSE et sans média. Elle utilisait des doubles explicites du lecteur de
traces, de l'identité et de la preuve d'index ; elle ne représentait aucune
exécution native. Les tests de refus ajoutés ferment les deux premières lacunes.

## Contrôles indépendants exécutés

Le dernier passage a été exécuté une seule fois sur les fichiers gelés :

```sh
.venv/bin/python -m pytest -q tests/unit/test_firefox_nominal_ci.py
```

**Résultat observé : 44 PASS en 8,09 s.** Le résultat a été lu dans le retour
d'exécution ; aucun fichier de stdout brut distinct n'a été conservé par le
réviseur. La rédaction de ce rapport n'a entraîné aucune réexécution.

Les cas couvrent notamment les traces étrangères ou incomplètes, les médias
manquants ou modifiés, les refus de chemins et de fichiers publics dangereux,
les quotas, les signaux, les orphelins dans une autre session et la récolte
des zombies pendant l'attente. Les fixtures de provenance utilisent
`Database`, `ScopeResolver`, `QueryService` et `OllamaGateway` réels, ainsi que
la véritable écriture et relecture de la chaîne `ExecutionTrace`. Le transport
HTTP Ollama et son contenu restent synthétiques, explicites et fermés aux
seules réponses de développement prévues. Aucun modèle n'est chargé.

Une sonde indépendante supplémentaire du contrat HTTP, avec un serveur local
de développement répondant 503, a confirmé que `wait_http(timeout=0.05)` lève
`TimeoutError` ; la boucle de disponibilité reprend donc bien cette expiration.
Elle n'a démarré aucun service du produit.

## Workflow examiné

La lecture et les contrôles statiques YAML confirment : permissions
`contents: read`, actions épinglées, checkout du SHA demandé sans persistance
des identifiants, sortie dédiée sous `/tmp`, lancement du parcours avec `exec`,
collecte et upload sous `always()`, publication limitée au répertoire `public/`.
Le groupe `agentpdfdoc-native-validation` est commun à I7, avec
`cancel-in-progress: false`. Aucune invocation de la recette I7 ni ouverture
de son corpus réservé n'est présente dans les commandes de ce workflow.

Cet avis est une revue de la proposition. Il ne constitue ni un lancement
du workflow ni une attestation du comportement du runner réel.

## Identité des cinq fichiers gelés

Les empreintes ont été recalculées lors du dernier passage indépendant.

| Fichier depuis la racine du dépôt | SHA-256 |
| --- | --- |
| `tools/qualification/firefox_nominal_ci.py` | `ab345793a05b8822595585eca718e9b58873ea9d6c9261f562b00081fde65854` |
| `tools/qualification/record_firefox_nominal.mjs` | `188ff8ce9aa66c8369c7dfc32e39755dec1502b05a63c1e8fc116ac53c2c93b8` |
| `tests/unit/test_firefox_nominal_ci.py` | `151879bf260e6dbdd63f6025c9e8cb68b2c6606d3e788c1c80303454a229ef1c` |
| `RAG_Local_Agents/reports/firefox-nominal-ci-2026-12-06.md` | `cc5f6e091aa0f58b3956f59819e487c26cdc6eac6a10112990a55d7d0b9c342b` |
| `.github/workflows/firefox-nominal-demo.yml` | `f790a069680a65751050413073c26a451e1faa5ef10ef66c9c2e207dc4e78a04` |

## Limites et relecture documentaire

**Aucun Firefox, modèle natif ou FINAL n'a été exécuté ou consulté par cette
revue.** Aucun produit, oracle ou annotation n'a été modifié. Les tests du
harnais ne prouvent ni l'ingestion native, ni la qualité documentaire des
réponses, ni une qualification I7 ou PDF/OCR.

La relecture des réponses reste indépendante des contrôles techniques.
Ses [critères documentaires](firefox-nominal-document-review-2026-12-07.md)
ont été rédigés séparément par l'agent de documentation ; selon l'intégrateur,
ils étaient établis à 00:26:29 UTC, avant le lancement de la démonstration.
La vidéo réelle, les reçus natifs et l'application de ces critères restent
des preuves à produire.
