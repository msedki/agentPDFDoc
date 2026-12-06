# I7 — diagnostic préparatoire du cas natif connu N04

**Statut : UNIT DOUBLES / NOT NATIVE.** Diagnostic exécuté le 6 décembre 2026 UTC.
Le FINAL reste fermé et non exécuté. Aucun modèle ni service natif n’a été lancé.

Le contrôle préparatoire du nouveau collecteur révèle une perte du littéral
complet sur la question connue N04. La comparaison légère de la référence et du
candidat reproduit cette perte dans les deux bras. Le candidat corrige cependant
la présence d’une relation de sortie non demandée dans le registre admis.

## Entrée et observation

La question est « What is the nominal input current of PV903? ». Le paragraphe
gelé du DOCX synthétique est :

> The nominal input current of PV903 is not 2.6 mA. The nominal output current of PV903 is 18.2 mA.

L’annotation connue exige l’absence d’une valeur d’entrée établie, exclut les
deux relations numériques comme réponse à cette question et conserve ce
littéral complet. Les octets du DOCX sont identiques dans les deux essais :
`f65295bd59a86aadc4afb2ec5f0eee7ed6ee591f7f692a912ff356156d1e5328`.
Voir [l’entrée connue et sa provenance](artifacts/i7-n04-unit-diagnostic-2026-12-06/input/cases.json).

| Observation | Référence `9930d5b` | Candidat `8784251` |
|---|---|---|
| État de la requête | `done` | `done` |
| Couverture déclarée | `partial` | `partial` |
| Relations admises | Une relation de sortie : 18,2 mA | Aucune |
| Extrait documentaire publié | Première phrase négative uniquement | Première phrase négative uniquement |
| Littéral complet conservé | Non | Non |
| Appels au double générateur | 0 | 0 |

Les deux réponses gardent exactement cette citation :

> i7_native_missing.docx — Extrait : « The nominal input current of PV903 is not 2.6 mA. » [S001]

Le candidat accompagne la citation d’un avertissement explicite sur la négation.
Il ne présente pas 2,6 mA comme valeur affirmée et ne retient plus la relation de
sortie de 18,2 mA. Cette dernière valeur est présente dans la source ; le défaut
de référence est sa pertinence pour la question, pas une invention numérique.
Les réponses complètes, registres, événements et citations sont conservés dans
[le résultat de référence](artifacts/i7-n04-unit-diagnostic-2026-12-06/baseline/result.json)
et [le résultat candidat](artifacts/i7-n04-unit-diagnostic-2026-12-06/candidate/result.json).

## Ce qui a été exécuté

L’extraction DOCX, SQLite/FTS, `SearchService`, `QueryService`, le catalogue,
le rendu et les chaînes de traces sont réels. Les UUID sont issus de ces
imports et extractions. Les fichiers sources applicatifs sont vérifiés avant
et après chaque essai ; aucun import `services.*` extérieur au checkout du
bras n’est accepté. Les deux processus ont exécuté le même
[script de diagnostic](artifacts/i7-n04-unit-diagnostic-2026-12-06/reproduce.py).

Les embeddings utilisent `RecordingEmbedding`/`FakeEmbedding`, les vecteurs
`FakeVectors`, le comptage `CharTokenizer`/`FakeLlmTokenizer`, et la passerelle
`AllowedReferenceSelectorDouble`. La passerelle n’a été appelée dans aucun
bras. Ces substitutions sont celles des fixtures unitaires existantes ; elles
ne prouvent ni E5 réel, ni Qdrant, ni le tokenizer officiel, ni Qwen3-4B, ni
leurs budgets effectifs. Le profil effectif du diagnostic est conservé dans
la preuve privée ; seule son empreinte est publiée.

Le [manifeste public](artifacts/i7-n04-unit-diagnostic-2026-12-06/manifest.json)
énumère les résultats, originaux synthétiques, extractions, traces brutes
vérifiées et manifestes des sources nécessaires. Il ne publie aucune base,
configuration d’exécution, poids ou contenu réservé. Le manifeste d’entrée
public est une projection du seul N04 pour reproduire ce diagnostic ; les
annotations et l’original demeurent inchangés.

## Conséquence pour la recette

La conservation incomplète du littéral est commune aux deux bras dans ce
diagnostic. Le collecteur conserve son verdict défavorable sur ce critère ;
aucune annotation, aucun oracle et aucun code produit ne sont modifiés pour
le faire réussir. Si la recette native produit le même rendu, ce cas demeure
un échec documentaire visible et le FINAL reste fermé. La recette réelle
appariée reste nécessaire avant toute conclusion sur son comportement.

Ce diagnostic ne constitue aucune qualification native, GUI, PDF/OCR, métier,
performance ou poste physique de 16 Go.
