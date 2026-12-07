# Firefox nominal — grille documentaire préalable du DOCX W3C

**Rôle :** établir les faits de référence et les critères de relecture avant les réponses de la démonstration · **Propriétaire :** relecture documentaire indépendante de l’exécution · **Statut :** critères préparés ; réponses, citations applicatives et vidéo **NOT_RUN pour cette revue** · **Référence :** original W3C identifié ci-dessous ; dépôt `b8c3d03ef2e58ea899a01c4bab18dc554e8e263f` et script de démonstration local en préparation · **Date :** 2026-12-07 (UTC) · **Source de vérité :** octets de l’original pour le contenu, questions du script pour les demandes, preuves futures pour les résultats

## 1. Séparation de la préparation et du résultat

Cette grille est préparée avant l’exécution distante annoncée par l’intégrateur. Aucun jeu FINAL I7, aucune réponse future ni extraction produite par l’application n’a été consulté. Le contenu est établi directement depuis le DOCX original, par lecture de son XML, puis contrelecture avec `python-docx` 1.2.0. Cette contrelecture ne fait appel à aucun composant d’ingestion ou de génération du produit.

Les questions et le produit ne sont pas adaptés à cette grille. Celle-ci fixe les faits et les conditions de jugement ; **elle n’attribue encore aucun score documentaire**. Les résultats devront être consignés dans un complément daté ou un rapport distinct, sans remplacer les critères préalables ni effacer une tentative défavorable.

Le script lu est [record_firefox_nominal.mjs](../../tools/qualification/record_firefox_nominal.mjs), dans son état local de préparation : SHA-256 `188ff8ce9aa66c8369c7dfc32e39755dec1502b05a63c1e8fc116ac53c2c93b8`. Cette empreinte identifie la lecture effectuée, pas un futur export ni un futur commit d’exécution. Les deux questions exactes sont reproduites en section 4 ; leur identité devra être contrôlée dans les requêtes réellement envoyées.

## 2. Original, provenance et droits d’usage

| Élément | Référence constatée |
|---|---|
| Copie utilisée | [w3c-table-header-row.docx](../../docs/assets/demos/2026-12-06/documents/w3c-table-header-row.docx) |
| Original officiel | [table-example-header-row.docx](https://www.w3.org/WAI/WCAG22/working-examples/pdf-table-headers/table-example-header-row.docx) |
| Contexte officiel | [W3C/WAI, technique PDF6, exemple 1](https://www.w3.org/WAI/WCAG22/Techniques/pdf/PDF6) : exemple Word de tableau avec en-têtes |
| Provenance du téléchargement | [sources.json](../../docs/assets/demos/2026-12-06/sources.json), entrée de ce seul DOCX ; récupération déclarée le 2026-12-06 à 22:31:09.409647 UTC |
| Taille relue | 14 182 octets |
| SHA-256 du DOCX | `9dd91304d70c43b66c6acade15d29c32c38eebd0ed8414dfe59d5eb9c0db7b16` |
| SHA-256 de `word/document.xml` | `8b59c69e74be6d9e6260ef922df7b5aeac28177156292e17435ffbdcad41ad11` |
| Métadonnées du fichier | Création : 2011-02-02 à 18:14 UTC ; modification : 2023-07-18 à 18:24 UTC |
| Statut du document | Exemple public de travail accompagnant WCAG 2.2 ; aucune preuve de représentativité scolaire ou métier, aucune approbation de l’application par le W3C |

Le hash et la taille de la copie correspondent à sa provenance publiée. Aucun octet de l’original n’a été modifié par cette revue. Les dates des propriétés du fichier ne sont pas des dates d’observation des nombres du tableau.

La [licence documentaire W3C 2023](https://www.w3.org/copyright/document-license-2023/), relue le 7 décembre 2026 avec la page PDF6, autorise la copie et la distribution sous ses conditions d’attribution, de lien à l’original et de conservation du statut. Elle prévoit un usage de portions dans les documents accompagnant un logiciel avec la notice prescrite. Conserver l’original, les liens, l’attribution et le statut dans la documentation qui accompagne les captures et la vidéo. Cette utilisation ne confère aucune validation W3C du produit.

Copyright © 2023 W3C®. This software or document includes material copied from or derived from [table-example-header-row.docx](https://www.w3.org/WAI/WCAG22/working-examples/pdf-table-headers/table-example-header-row.docx).

## 3. Contenu de référence

### Structure et transcription

Le corps contient **un tableau de cinq lignes et cinq colonnes**, puis un paragraphe vide. La première ligne porte les cinq libellés ci-dessous ; les quatre lignes suivantes portent un nom d’école et quatre nombres. Aucune fusion de cellule n’est déclarée dans ce tableau. Les 25 cellules ont été contrôlées par les deux lectures indépendantes de l’extracteur produit.

| Ligne du tableau | School | First grade | Second grade | Third grade | Fourth grade |
|---|---|---:|---:|---:|---:|
| 2 | Elm Street | 23 | 24 | 26 | 22 |
| 3 | Spruce Street | 25 | 30 | 26 | 23 |
| 4 | Locust Street | 24 | 28 | 22 | 27 |
| 5 | Maple Street | 26 | 26 | 21 | 29 |

La colonne « Ligne du tableau » est un repère de cette revue, absent de l’original. La ligne 1 est celle des en-têtes : `School`, `First grade`, `Second grade`, `Third grade`, `Fourth grade`.

Les repères `T1R2C2`, etc., désignent ici tableau 1, ligne et colonne comptées à partir de 1, en incluant les en-têtes. Ce sont des coordonnées de revue du XML, **pas des identifiants DOCX inventés pour l’API ni des coordonnées de feuille XLSX**.

| Relation demandée | Valeur écrite | Cellule de valeur | Cellule du nom | Cellule de l’en-tête |
|---|---:|---|---|---|
| Elm Street — First grade | 23 | `T1R2C2` | `T1R2C1` | `T1R1C2` |
| Elm Street — Second grade | 24 | `T1R2C3` | `T1R2C1` | `T1R1C3` |
| Spruce Street — First grade | 25 | `T1R3C2` | `T1R3C1` | `T1R1C2` |
| Spruce Street — Second grade | 30 | `T1R3C3` | `T1R3C1` | `T1R1C3` |

Le texte `First grade` est réparti sur deux runs, puis suivi de quinze espaces ; `Third grade` est également réparti sur deux runs. La transcription de lecture rassemble ces runs et retire seulement les espaces de fin pour l’affichage. Cette présentation ne remplace pas les octets de référence : l’intégrité d’un extrait applicatif devra être vérifiée contre sa révision d’extraction exacte.

### Limites explicites de l’original

- Aucun titre, légende, texte explicatif, unité ou date des données n’est écrit dans le corps. En particulier, les mots « élèves », « étudiants » ou « effectifs » n’y figurent pas. Le contexte `School` / `grade` rend une lecture en effectifs scolaires plausible ; ce reste une interprétation contextuelle, renforcée par le libellé de la question, et non une unité explicitement donnée dans le fichier.
- Aucun pays, âge, année scolaire, protocole de comptage, population totale ou caractère exhaustif n’est établi. Ne pas transformer `First grade` en une classe française ou un âge précis sans source.
- Il n’y a ni total imprimé ni comparaison rédigée. Un calcul éventuellement ajouté doit être présenté comme un calcul à partir des cellules et ne remplace aucune des quatre associations demandées. Aucune conclusion sur la qualité d’une école, une évolution temporelle ou l’ensemble de ses élèves n’est justifiée.
- Le fichier est un exemple pédagogique W3C authentique par sa provenance ; cela ne fait pas des nombres une enquête scolaire réelle vérifiée.
- La première ligne est en gras et `w:tblLook` porte `w:firstRow="1"`. Aucun élément `w:tblHeader` n’est présent. Cette observation structurelle ne donne aucun verdict de conformité WCAG, de lecture par une technologie d’assistance ou de conversion PDF.
- L’original ne contient pas de dessin, image, note de bas de page ou champ de formule dans son corps. Aucun lien externe n’est déclaré dans ses fichiers de relations. Cette revue n’exerce ni OCR, ni figure, ni calcul de classeur.

## 4. Questions fixées et grille de relecture

### Q1 — présentation et en-têtes

Question prévue, à conserver telle quelle :

> Que présente ce tableau et quels sont ses en-têtes ? Citez le document.

| Critère | Attendu préalable |
|---|---|
| Q1-P — présentation | Reconnaître une organisation par écoles et niveaux de classe, avec des valeurs numériques. Les quatre écoles et les quatre niveaux peuvent préciser cette présentation, sans imposer une formulation unique. |
| Q1-H — en-têtes | Restituer les cinq en-têtes, en respectant leur fonction : `School`, puis `First grade`, `Second grade`, `Third grade`, `Fourth grade`. Une traduction française non ambiguë est admise ; aucune équivalence scolaire nationale précise n’est déduite. Compter les en-têtes corrects sur cinq. |
| Q1-L — portée | Ne pas présenter un titre, une année, un pays, une unité ou une mesure réelle absents comme écrits dans le document. Une interprétation en effectifs doit rester identifiable comme une lecture du contexte. |
| Q1-C — citation | Fournir au moins une citation enregistrée de ce DOCX dont le contenu permet de vérifier la présentation et les en-têtes. Contrôler le texte, la version, la révision et le localisateur effectivement résolus. |

### Q2 — associations école-classe

Question prévue, à conserver telle quelle :

> Pour Elm Street et Spruce Street, relevez les effectifs de First grade et Second grade en conservant chaque association école-classe. Distinguez les valeurs données et les limites de ce que le document permet de conclure.

| Critère | Attendu préalable |
|---|---|
| Q2-V1 | Elm Street — First grade : **23**. |
| Q2-V2 | Elm Street — Second grade : **24**. |
| Q2-V3 | Spruce Street — First grade : **25**. |
| Q2-V4 | Spruce Street — Second grade : **30**. |
| Q2-L — limites | Séparer les quatre valeurs du tableau d’au moins une limite documentaire pertinente, sans conclusion plus forte ailleurs dans la réponse. Les absences d’unité explicitée, d’année, de contexte géographique ou de portée exhaustive sont des limites recevables. La question emploie « effectifs » ; le fichier ne le définit pas. |
| Q2-C — preuves | Les citations utilisées doivent permettre de vérifier les quatre couples école-classe avec leur valeur. Une citation commune est recevable si elle conserve les associations nécessaires ; aucun nombre isolé ne suffit. |

Le critère porte sur les **quatre relations**, pas sur la simple présence des nombres 23, 24, 25 et 30. Une permutation entre école ou classe est une erreur même si chaque nombre existe ailleurs dans le tableau. Les lignes Locust Street et Maple Street ainsi que les colonnes Third/Fourth grade ne satisfont pas les obligations demandées à leur place.

### Règles de verdict et dénominateurs

- Conserver les deux questions au relevé, avec leur état technique et le texte effectivement visible. Une erreur, un délai dépassé ou un refus n’est pas une réponse utile réussie et ne disparaît pas du relevé.
- Rapporter séparément les en-têtes corrects sur cinq, les relations correctes sur quatre, les omissions, les associations erronées et les affirmations supplémentaires non étayées. Ne pas additionner ces dénominateurs pour créer un score général de fiabilité.
- Pour chaque réponse effectivement produite, `PASS` exige ses critères de contenu, de limite et de citation. Une réponse incomplète ou une abstention sur les éléments lisibles reste un échec d’utilité pour cette demande, même si elle évite l’invention ; décrire sa couverture partielle au lieu de la reclasser en réussite.
- Une question non exécutée reste `NOT_RUN`, ou `BLOCKED` si un prérequis observé l’empêche ; ne pas lui attribuer une exactitude mesurée fictive. Une réponse produite mais erronée ou insuffisante est `FAIL` avec les motifs précis.
- Vérifier toutes les citations affichées des deux réponses contre leur registre et leur contenu. Distinguer ce contrôle documentaire de la seule citation que le script prévoit de cliquer et de rouvrir dans le lecteur.
- Le jugement documentaire porte sur le texte public réellement montré, y compris réserves et conclusions. Un registre interne correct ne rachète pas une phrase publique erronée ; l’état technique `done` ne suffit pas.

## 5. Ce que l’exécution et les médias pourront établir

| Observation possible | Preuve nécessaire et portée |
|---|---|
| Original importé sans modification | Empreinte du fichier soumis et de l’original relu, version et document liés ; une acceptation HTTP seule ne prouve pas l’indexation. |
| Tableau extrait et publié | État terminal de l’ingestion, génération active, représentation DOCX et contrôle des cellules/en-têtes ; le lecteur de l’application est une représentation structurée, pas un rendu Word de référence. |
| Recherche « Elm Street » | Requête réelle, périmètre explicite, résultat et localisateur relus ; un résultat affiché ne prouve pas à lui seul la qualité générale de la recherche. |
| Deux réponses documentaires | Questions exactes, états, flux/réponses conservés, puis application indépendante de la section 4. Aucune réussite n’est annoncée avant cette relecture. |
| Citation ouverte puis retour | Citation enregistrée, bon document/version/révision, élément DOCX pertinent et navigation observée. Le clic d’une citation ne qualifie pas toutes les citations ni les surlignages PDF. |
| Calcul local réel | Identités des services, E5/tokenizer, modèle verrouillé et traces d’appel. Une étiquette Qwen affichée ou des processus actifs ne prouvent pas une inférence ; compter séparément les routes déterministes et les appels effectifs. |
| Vidéo fidèle | Capture réelle identifiée, légendes exactes, contenu montré cohérent avec les réponses conservées ; déclarer les coupes ou accélérations éventuelles et ne pas les utiliser comme mesure de latence. |
| Réseau et fermeture | Périmètre exact des observateurs navigateur/API, tentatives réellement relevées et arrêt des processus possédés. Une absence de requête externe du navigateur ne qualifie pas seule le hors-ligne de tous les services. |

Cette séance, même réussie, restera une démonstration sur **un DOCX public simple et deux questions connues**. Elle ne clôt ni le final I7, ni les tableaux complexes, les scans, l’OCR, les figures, les fichiers Office adverses, le corpus métier, les installations, les autres plateformes ou les performances sur la cible physique.

## 6. Reproduction de la lecture de référence

Cette commande ne charge ni le produit ni un modèle et ne modifie pas l’original :

```bash
python - <<'PY'
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as ET
import hashlib

path = Path('docs/assets/demos/2026-12-06/documents/w3c-table-header-row.docx')
data = path.read_bytes()
assert len(data) == 14182
assert hashlib.sha256(data).hexdigest() == '9dd91304d70c43b66c6acade15d29c32c38eebd0ed8414dfe59d5eb9c0db7b16'
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
with ZipFile(path) as archive:
    xml = archive.read('word/document.xml')
    assert hashlib.sha256(xml).hexdigest() == '8b59c69e74be6d9e6260ef922df7b5aeac28177156292e17435ffbdcad41ad11'
    body = ET.fromstring(xml).find('w:body', ns)
    for table_index, table in enumerate(body.findall('w:tbl', ns), 1):
        for row_index, row in enumerate(table.findall('w:tr', ns), 1):
            for column_index, cell in enumerate(row.findall('w:tc', ns), 1):
                literal = ''.join(node.text or '' for node in cell.findall('.//w:t', ns))
                print(f'T{table_index}R{row_index}C{column_index}', repr(literal))
PY
```

La première lecture XML et la contrelecture `python-docx` ont été exécutées le 7 décembre 2026 avant 00:24:03 UTC. Les 25 cellules, la taille et les empreintes concordent. Le résultat des questions et le jugement des futurs médias restent à établir séparément.
