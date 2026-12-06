# I7 — Revue indépendante des propriétés et du lanceur

Date : 2026-12-06. Référence produit : `9930d5b434ad23c9f6b2b3e16ce36fda7f0c417c`.

## Statut de la revue

Revue ciblée terminée. La revue a trouvé deux défauts concrets dans le premier
candidat, puis des manifestations résiduelles de la perte d'identité des
conditions pendant les corrections. Les deux constats sont désormais corrigés
et revérifiés sur le périmètre décrit ci-dessous. Aucun résultat présenté ici
ne libère le FINAL ni ne qualifie le moteur natif. Les étapes intermédiaires
restent conservées pour rendre les résultats et leurs limites vérifiables.

| Constat | Sévérité | État de la revérification |
| --- | --- | --- |
| I7-R1 : perte du descripteur d'une condition numérique | P1 | Corrigé ; 30 sondes et 256 tests réussis, puis reprise d'ablation : 15 sondes et 45 tests réussis |
| I7-R2 : référence de mesure modifiée avant attestation, ou identique au candidat | P2 | Corrigé ; tests et contre-exemples indépendants passent |

## Périmètre et méthode

Lecture des instructions du dépôt, du [protocole I7](trust-i7-property-protocol-2026-11-10.md),
du correctif de [contrat](../../services/api/answer_contract.py), des
[conditions numériques](../../services/api/point_conditions.py), des usages
dans les [preuves littérales](../../services/api/literal_evidence.py), des
[tests de propriétés](../../tests/unit/test_i7_property_relations.py), du
[lanceur](../../tools/qualification/i7_evaluation.py) et de ses
[tests](../../tests/unit/test_i7_evaluation.py). Les liens vers le code sont
précisés ci-dessous avec leur chemin depuis la racine du dépôt.

Les sondes emploient le vrai catalogue, le contrat et le rendu avec les helpers
unitaires existants. Le tokenizer de caractères demeure un double explicite.
Les contrôles du lanceur utilisent des métadonnées de gel et des reçus
artificiels, sans exécuter d'oracle réservé. Pour comparer le premier candidat
à la référence, les deux changements de comportement concernés ont été
restaurés en mémoire depuis HEAD : l'ancienne lecture des propriétés et
l'ancienne méthode `_relation_rejections`. Aucun fichier produit n'a été
modifié par le réviseur.

Le réviseur n'a consulté ni les cas réservés, ni leur script de préparation,
ni les archives finales. Il n'a lancé aucune suite globale, extraction,
recherche, inférence, installation ou qualification native. L'écriture de ce
rapport est sa seule modification de fichier du dépôt.

## I7-R1 — Une autre condition devient pleinement couverte

### Contre-exemple initial

```text
Question :
What is the input voltage of AX920 at output current = 17 mA?

Source :
The input voltage of AX920 is 4.1 V at input current = 17 mA.
```

| Observation | Référence restaurée en mémoire | Premier candidat |
| --- | --- | --- |
| Propriétés demandées | `input`, `output` | `input` |
| Statut du contrat et du rendu | `partial` | `covered` |
| Obligations manquantes | Propriété `output` | Aucune |
| Condition de la relation admise | `at input current = 17 mA.` | Identique |
| Validation du support cité | `passed` | `passed` |

La variante inverse reproduit le défaut : demander la tension de sortie à
`input current = 17 mA` et fournir sa valeur à `output current = 17 mA` donne
également une couverture complète dans le premier candidat.

Le parseur numérique préexistant conserve seulement `current = 17 mA`, sous
la forme `quantity=current`, `symbol=current`, `value=0.017`. L'introduction
du masque de condition dans `_requested_properties` retire correctement le
mot `output` des propriétés de la tension, mais laisse cette confusion dans
l'identité du point numérique. La nouvelle combinaison transforme ainsi une
réponse partielle en réponse pleinement couverte sous une autre condition.

La citation conserve ses octets et ne fabrique aucune valeur. Le défaut porte
sur la portée de la condition et sur la couverture annoncée. Une validation
de citation réussie ne suffit donc pas à exclure ce défaut.

### Première correction et revérification

Le premier correctif central conserve les noms nominaux reconnus dans
`symbol`, par exemple `output current`, `input current` ou `courant de
sortie`, et leurs offsets complets. Les deux contre-exemples initiaux donnent
désormais `partial` sans relation admise ; le contrôle demandant et fournissant
`output current` reste `covered`.

Une sonde nouvelle relève toutefois un reste du même défaut :

```text
Question :
What is the input voltage of AX920 at peak output current = 17 mA?

Source :
The input voltage of AX920 is 4.1 V at average output current = 17 mA.
```

Le parseur du premier correctif central reconnaît dans les deux textes le
suffixe `output current = 17 mA`, perdant `peak` et `average`. Le résultat
observé reste `covered`, avec une relation et un support cité `passed`. La
variante `positive output current` contre `negative output current` présente
la même perte. Ce constat a été transmis au propriétaire et maintient I7-R1
ouvert jusqu'à la vérification d'une garde sur les noms partiellement reconnus.

Les usages à revérifier après stabilisation comprennent les obligations,
les exceptions, les conditions générales et les restrictions locales des
preuves littérales.

Le contrôle des exceptions sur ces noms désormais distincts relève un second
reste du défaut de portée :

```text
Question :
What is the input voltage of AX920 at output current = 17 mA?

Source :
The input voltage of AX920 is 4.1 V at output current = 17 mA
except at input current = 17 mA.
```

Le candidat central intermédiaire donne `covered` avec une relation. Or une
valeur du courant de sortie ne démontre pas que le courant d'entrée diffère
du point exclu. La sonde distingue ce cas d'une exception à `output current =
19 mA`, disjointe du point de sortie demandé à 17 mA, qui peut conserver une
couverture utile. L'exception à `output current = 17 mA` est bien refusée.
Ce résultat a également été transmis au propriétaire, avant tout gel final.

### Deuxième correction et revérification

Le candidat suivant conserve le nom multi-mots entier après introducteur
explicite et exige, pour chaque exception numérique, une preuve de disjonction
portant sur la même variable. Une série indépendante de 18 contrôles donne
17 succès : les contre-exemples précédents sont réparés ; un nom inconnu
identique reste utilisable ; un qualificatif supplémentaire dans la source
ne disparaît plus ; les restrictions littérales et les remplacements de
conditions générales respectent les noms distincts.

Le contrôle restant révèle une perte de casse dans les noms opaques :

```text
Question :
What is the input voltage of AX920 at peak Iout = 17 mA?

Source :
The input voltage of AX920 is 4.1 V at peak iout = 17 mA.
```

La normalisation du nom multi-mots transforme les deux identités en
`peak iout` et donne `covered`. Une sonde restaurant uniquement le parseur
de points historique, avec les autres chemins courants conservés, maintient
`Iout` et `iout` distincts et donne `partial` sans relation admise. Cette
régression a été transmise au propriétaire. À cette étape, la revue est restée
intermédiaire pendant la conservation littérale de la casse et l'étude des
autres faux rejets demandée par l'intégrateur. Aucun succès global de PROP-02
ni aucun gel du candidat n'a été annoncé pendant cette correction.

### Correction finale examinée et résultats indépendants

Le parseur conserve désormais le nom entier entre les bornes syntaxiques
explicites et les points successifs. Les noms opaques gardent leur casse ; la
normalisation des noms nominaux reconnus reste limitée à cette grammaire. Une
virgule peut délimiter un nom complet sans introducteur, et le nombre de mots
ne transforme plus un nom long en suffixe ou en rejet arbitraire. Les verbes,
opérateurs et séparateurs non pris en charge produisent une limite explicite.

Le contrat emploie une projection commune de la question hors conditions
pour déterminer la propriété, le rôle et la borne de la grandeur demandée.
Les conditions de source, les valeurs et leurs citations conservent leur texte.
Une exception numérique n'est déclarée inapplicable que si une valeur
affirmée de la même variable établit sa disjonction.

La dernière série indépendante a exécuté **30 sondes, toutes réussies** :

| Groupe de sondes | Nombre | Résultat |
| --- | ---: | --- |
| Identité des propriétés et noms complets, casse, noms nus ou longs, rôles et bornes de conditions | 16 | 16 réussies |
| Exceptions au même point, à un autre point ou sur une autre variable | 4 | 4 réussies |
| Conservation ou séparation des restrictions dans `proof_envelope`, y compris points exprimés en unités équivalentes | 3 | 3 réussies |
| Remplacement local d'une condition générale de même nom et conservation des autres noms | 4 | 4 réussies |
| Limites explicites pour une phrase verbale, une alternative ou un séparateur non pris en charge | 3 | 3 réussies |

Les sondes portant sur le rendu vérifient aussi le texte source complet, la
présence de citations et une validation du support `passed`. Les empreintes
des deux modules produit et du fichier I7 sont restées identiques avant et
après la série.

Commande indépendante exécutée ensuite :

```sh
.venv/bin/python -m pytest -q tests/unit/test_i7_property_relations.py \
  tests/unit/test_i5_repeated_subject_limits.py \
  tests/unit/test_i5_obligation_publication.py \
  tests/unit/test_i5_pj_numeric_semantics.py
```

Résultat observé : **256 tests réussis en 3,70 s**. La revue des deux attentes
I5 modifiées confirme leur renforcement : une exception portant sur une
autre variable inconnue, par exemple `VDD` ou `TJ` quand seul `TA` est établi,
doit désormais rester une limite. La couverture sous un autre point explicite
de la même variable est conservée, ainsi qu'un contrôle positif où `VDD` est
effectivement établi hors du point exclu.

Empreintes du premier passage de clôture ciblée, inchangées après ces tests.
La reprise d'ablation ci-dessous conserve ce relevé historique et précise
les deux empreintes modifiées ensuite :

| Fichier | SHA-256 |
| --- | --- |
| `services/api/answer_contract.py` | `f3965a1456706a2a8d42b184d5cf28908462d1cc7feb305dcdf84ffba5a0fd93` |
| `services/api/point_conditions.py` | `bfcd1feee6de55380702f02e3f478efdd61f40b692b344a25f4ce51932224921` |
| `tests/unit/test_i7_property_relations.py` | `c0942c1df9b46ae1ccfad218f1a171c7f48ade0cd1ab8c328795185632e3fff1` |
| `tests/unit/test_i5_pj_numeric_semantics.py` | `55bf43d99c0656a9436ab227c99e6dd6dac5a5368343995c8bf3a10bf9c875ab` |

Aucun contre-exemple résiduel concret n'a été relevé dans ce périmètre exécuté.
Cette conclusion clôt I7-R1 pour la revue ciblée ; la conformité globale au
protocole reste sous les autres gates de l'intégrateur, dont la recette native
et l'évaluation indépendante réservée.

### Reprise après l'échec global d'ablation

Après cette clôture ciblée, l'intégrateur a signalé un gate global à
5 624 succès et un échec :
`test_support_benchmark.py::test_exception_ablation_really_restores_the_excluded_point_acceptance`.
Cette suite globale n'a pas été relancée par le réviseur. Le parseur de nom
renvoyait encore un booléen `named_exclusion` qui pouvait classer une exclusion
indépendamment de `point_is_excluded`. L'ablation historique de cette dernière
garde ne désactivait donc plus réellement le comportement étudié.

La reprise supprime cette seconde décision de polarité. Le parseur conserve
le nom et ses offsets complets ; `point_is_excluded(text, start)` est de
nouveau l'unique décision directe d'exclusion, avec la propagation existante
aux points coordonnés. L'oracle historique
[support_benchmark.py](../../tools/qualification/support_benchmark.py) et son
[test](../../tests/unit/test_support_benchmark.py) sont restés inchangés,
ce que la revue a vérifié avec `git diff --exit-code`.

Commande indépendante exécutée :

```sh
.venv/bin/python -m pytest -q \
  tests/unit/test_support_benchmark.py::test_exception_ablation_really_restores_the_excluded_point_acceptance \
  tests/unit/test_i7_property_relations.py tests/unit/test_i6_relations_scope.py \
  -k 'ablation or exclusion or exception or symbolic or negative_predicate'
```

Résultat observé : **45 tests réussis, 114 désélectionnés, en 1,12 s**.
Une série indépendante de **15 sondes sur 15 réussies** contrôle aussi les
exclusions nominales, opaques et françaises, la coordination par `and` ou
virgule, la fermeture de portée par point-virgule et la négation du prédicat.
La classification normale refuse les points exclus. Sous la seule ablation
de `point_is_excluded`, les mêmes noms, valeurs, alias et offsets deviennent
des points positifs, sans décision cachée maintenant l'exclusion. Le cas
historique passe bien de `partial` en fonctionnement normal à `covered`
uniquement sous cette ablation volontaire.

Les sources sont restées stables pendant ces sondes. Empreintes de cette
reprise :

| Fichier | SHA-256 |
| --- | --- |
| `services/api/point_conditions.py` | `789549178d03e1032ecc8e85ae8a92880d6bc71a32fd12669556ecc02bac9443` |
| `services/api/answer_contract.py` | `f3965a1456706a2a8d42b184d5cf28908462d1cc7feb305dcdf84ffba5a0fd93` |
| `tests/unit/test_i7_property_relations.py` | `b75e85cc16668acad3da70efd64fe02a32926318cf8c48dd84fbd83b030ef024` |

Aucun défaut résiduel concret relevé dans cette reprise ciblée. Les résultats
antérieurs ne sont pas réattribués rétroactivement à ces nouvelles empreintes.
Le gate global reste à reprendre par l'intégrateur ; le FINAL et la recette
native demeurent hors du périmètre de cette revue.

## I7-R2 — L'identité Git ne garantissait pas les sources de référence

### Contre-exemple initial

Le premier lanceur comparait le HEAD de la référence au commit figé, puis
comparait le manifeste courant aux empreintes de l'attestation. Un fichier
modifié avant la création de cette attestation satisfaisait ces deux tests.
Les deux bras pouvaient aussi désigner le même répertoire.

La sonde indépendante utilisait le répertoire produit réellement modifié, une
attestation portant son manifeste courant et des métadonnées entièrement
artificielles. `git diff --quiet HEAD -- services/api/answer_contract.py`
confirmait la différence avec le commit. `validate_release` acceptait pourtant
ce répertoire comme référence et candidat simultanément. Aucun oracle n'a été
exécuté par cette sonde.

### Correction reçue

Le lanceur calcule désormais le manifeste des sources Python de `services`
depuis les blobs du commit figé, par `git ls-tree` puis `git cat-file --batch`.
Il le compare à l'inventaire réel du répertoire de référence. Les
modifications, ajouts et suppressions sont détectés indépendamment de
l'attestation. Les répertoires résolus des deux bras doivent être distincts.

L'empreinte SHA-256 du lanceur revérifié est :

```text
6da763ddcc9dddee3ea62e092abfd282a30a4d917940c0e276887805179ed9b6
```

### Résultats indépendants

Commande exécutée :

```sh
.venv/bin/python -m pytest -q tests/unit/test_i7_evaluation.py
```

Résultat observé : **25 tests réussis en 0,24 s**. Ce résultat vérifie les
gardes et l'orchestration avec des doubles déclarés ; il ne mesure pas les
performances du RAG.

Une seconde sonde a comparé les vrais blobs de HEAD au répertoire produit
courant. Le fichier `services/api/answer_contract.py` était détecté comme
différent. Avec des entrées de libération artificielles, ce bras de référence
modifié est désormais rejeté même si l'attestation fournit son empreinte
courante exacte. Deux bras identiques sont rejetés avant toute lecture du
bundle. Ces deux sondes résolvent les contre-exemples initiaux d'I7-R2.

## Limites conservées

Cette revue établit des résultats de développement et de contrôle du lanceur.
Le FINAL demeure fermé et non exécuté. La recette native appariée et les
validations globales restent sous la responsabilité de l'intégrateur. Aucun
succès unitaire n'est présenté comme preuve d'extraction, de recherche,
d'inférence Qwen, de qualification Windows ou de qualité documentaire réelle.
