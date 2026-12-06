# I7 — paquet réservé d'évaluation

**Rôle :** conserver les données, l'oracle et les preuves de préparation pour la
reprise de la qualification I7.
**Propriétaire :** évaluation indépendante.
**Statut :** FINAL `NOT_RUN` ; recette native `PREPARED_NOT_RUN` ; aucun reçu
d'ouverture inclus.
**Référence :** `9930d5b434ad23c9f6b2b3e16ce36fda7f0c417c`.
**Date :** 6 décembre 2026 (UTC).

## Contenu et état

L'[archive](i7-evaluation-2026-12-06.tar.gz) contient vingt fichiers : gel,
seize cas réservés annotés, générateur, oracle figé avec ses tests, quatre
positions natives connues et trois DOCX synthétiques, procédure de reprise,
sources et preuves de validation. Le [manifeste](manifest.json) expose les
empreintes et les comptes sans dévoiler les questions ni les annotations.

| Élément | État prouvé |
|---|---|
| Jeu réservé | 16 cas : 8 positifs, 8 limites ; 8 FR, 8 EN ; gel indépendant avant exécution |
| Contrôles statiques | Schéma, identités et offsets vérifiés ; aucune exécution du final |
| Tests du lanceur | 25 PASS ; contrôle de la référence contre les blobs Git et refus des répertoires confondus |
| Tests de l'oracle figé | 41 PASS sur ses anciens exemples de développement |
| Ruff et Mypy | PASS sur le lanceur ; périmètre exact dans `launcher-validation-v3.json` |
| Recette native I7 | Préparée ; non exécutée dans ce paquet |
| Résultat final I7 | `NOT_RUN` |
| Conservation | Deux constructions de l'archive identiques octet pour octet ; vingt empreintes de membres vérifiées |

Les premiers échecs d'environnement et les validations antérieures restent
conservés séparément. Les DOCX sont des originaux synthétiques de qualification ;
ils ne constituent pas des spécifications constructeur ou un corpus métier.

**SHA-256 de l'archive :**

```text
8bd7aa3cbf2d9fca1cace28a9e6b87e2514ad4c1474b69cb2ce970b9ed8522b8
```

Taille : **145 969 octets**. Empreinte du jeu réservé :
`0055dc2d8a7836fb0614f9c449ee3d031433068b638e68bb21ff1e5d8e4b2fdd`.

## Conditions avant ouverture

Le [protocole I7](../../trust-i7-property-protocol-2026-11-10.md) reste applicable.
L'ouverture par l'évaluateur indépendant exige :

1. Un candidat figé et les contrôles de développement terminés.
2. Deux répertoires de travail distincts, avec une référence dont les fichiers
   Python `services/` correspondent exactement au commit figé, y compris
   l'inventaire des fichiers ajoutés ou supprimés.
3. Quatre positions natives exécutées dans chaque bras, avec le modèle réel
   lorsque la route l'appelle, les mêmes paramètres et originaux.
4. Les réponses, citations et registres de support conservés, puis l'arrêt
   vérifié des processus et des listeners possédés.
5. Les identités exactes du produit et des preuves, et un reçu d'ouverture
   explicite délivré par l'intégrateur après examen de ces preuves.

Les fichiers `heldout/` et `prepare_holdout.py` restent réservés à l'évaluateur
avant cette ouverture. Le répertoire `native/` contient les scénarios connus
et peut être utilisé pour préparer la recette. Aucun booléen d'attestation
ne remplace l'exécution et ses preuves. Si la recette native est bloquée,
le statut du final demeure `NOT_RUN`.

## Vérification et extraction pour l'évaluateur

Depuis la racine du dépôt, vérifier les empreintes avant extraction :

```bash
i7_artifact_dir=RAG_Local_Agents/reports/artifacts/i7-evaluation-2026-12-06
(cd "$i7_artifact_dir" && sha256sum -c SHA256SUMS)
i7_restore_dir=$(mktemp -d)
tar -xzf "$i7_artifact_dir/i7-evaluation-2026-12-06.tar.gz" -C "$i7_restore_dir"
```

La racine extraite est `i7-evaluation-2026-12-06/`. La procédure détaillée
`README_EVALUATION.md` décrit le reçu et le lancement avec
[`tools/qualification/i7_evaluation.py`](../../../../tools/qualification/i7_evaluation.py).
L'extraction ne vaut pas autorisation d'utiliser les oracles pour développer
ou ajuster le produit.

## Reconstruction reproductible de l'archive

Le [constructeur](build_archive.py) vérifie chaque membre contre le manifeste,
puis emploie un ordre lexical, des dates nulles, des identités de propriétaire
nulles, un mode `0644` et un en-tête gzip sans nom d'origine. Il refuse
d'écraser une archive déjà présente.

```bash
python "$i7_artifact_dir/build_archive.py" \
  --source "$i7_restore_dir/i7-evaluation-2026-12-06" \
  --manifest "$i7_artifact_dir/manifest.json" \
  --output "$i7_restore_dir/reconstruction.tar.gz"
sha256sum "$i7_restore_dir/reconstruction.tar.gz"
```

L'empreinte attendue est celle de l'archive ci-dessus. Ces contrôles portent
sur les octets et la reprise, sans produire de résultat documentaire.

## Portée de l'évaluation

Le banc contractuel emploie le véritable catalogue et rendu, avec un compteur
de caractères et une sélection de toutes les références autorisées déclarés
comme doubles. Il ne mesure ni extraction, ni recherche, ni embeddings, ni
inférence. Les erreurs restent au dénominateur ; le premier essai est primaire
et les trois répétitions ne sont pas des observations indépendantes.

Les références méthodologiques sont les publications originales
[ConjNLI](https://aclanthology.org/2020.emnlp-main.661/) et
[FActScore](https://aclanthology.org/2023.emnlp-main.741/), avec leurs apports
et limites consignés dans `sources.json`. Aucun score de ces publications
n'est attribué au produit. Le résultat historique I6 et les qualifications
globales restent inchangés ; leur suivi est dans le [plan](../../../PLAN.md).
