# I7 — Revue des défauts du garde portable CI, 7 décembre 2026

**Statut : correction du défaut d’inventaire des imports vérifiée localement ; nouvelle exécution CI encore nécessaire.**
Cette section porte uniquement sur le test de dérivation des profils Linux. La recette native et le FINAL n’ont pas été
exécutés pour cette revue. Aucun service, modèle, oracle, budget ou harnais natif n’a été modifié par cette correction.

## Défaut import — frontière entre sources applicatives et interpréteur

### Observation et contrat

La deuxième tentative CI s’arrête au garde portable : **5 654 tests réussis, 2 échecs, 24 ignorés et 48 désélectionnés**.
L’un des échecs est
`tests/unit/test_dist_linux_install.py::test_the_files_verified_before_the_copy_cover_what_the_derivation_loads`.
Le journal reçu est conservé dans
`.runtime/qa/reprise-2026-12-06/ci-attempt2/public/portable-pytest.log` ; son SHA-256 est
`0820b994d47419eb01f8f8add61e6118300add70955d84b4b29375ec708382d6`.
La présente section ne conclut pas sur le second échec.

Le test exécute réellement `linux_profiles.py derive --check` dans un sous-processus Python isolé (`-B -I`). Il vérifie
que les sources applicatives chargées appartiennent à `PRE_COPY_FILES`. Dans
[linux_install.py](../../tools/dist/linux_install.py), cette liste désigne les fichiers **du nouveau kit** exécutés avant
sa copie, par l’environnement **de la version déjà installée**. La bibliothèque standard et les dépendances de cet
environnement ne sont pas des sources du nouveau kit. Leur contrôle relève des autres vérifications de l’installateur,
qui restent inchangées.

L’ancienne sonde retenait tout `module.__file__` situé sous la racine du dépôt, sauf les chemins contenant littéralement
`/.venv/`. Le bootstrap CI installe CPython 3.12.14 sous `.runtime/python/…` dans cette même racine. La sonde assimilait
alors ses imports de bibliothèque standard, notamment `json`, `pathlib` et `encodings`, à des fichiers applicatifs qui
auraient dû figurer dans `PRE_COPY_FILES`. Le défaut est dans la délimitation du test.

### Sources et décision

La documentation officielle Python 3.12 décrit les chemins d’installation `stdlib`, `platstdlib`, `purelib` et `platlib`
et leur accès par `sysconfig.get_path()` :
[sysconfig — Installation paths](https://docs.python.org/3.12/library/sysconfig.html#installation-paths).
Le schéma dépend de l’interpréteur et de son environnement virtuel. La documentation de
[l’initialisation de sys.path](https://docs.python.org/3.12/library/sys_path_init.html) explique aussi la recherche de
`lib/pythonX.Y/os.py` depuis l’exécutable et le rôle de `pyvenv.cfg`. Sources consultées le 7 décembre 2026, documentation
de la branche 3.12 ; elles justifient la frontière, sans constituer une preuve d’exécution du produit.

La sonde relève désormais les quatre chemins dans **le sous-processus qui exécute la dérivation**, avant de lancer le
script. L’inventaire retire uniquement les bibliothèques ainsi identifiées. Il ne se fonde ni sur les noms des modules,
ni sur un préfixe `.runtime` ou `.venv` complet, ni sur la liste attendue `PRE_COPY_FILES`. Un import applicatif inconnu
reste donc soumis à la même assertion de couverture.

La comparaison conserve les chemins applicatifs demandés et vérifie aussi les chemins résolus. Elle reconnaît un alias
de bibliothèque sans ignorer un lien qui en sort vers une source applicative. Un alias de racine ou une source du dépôt
chargée par un lien extérieur reste visible. Deux imports positifs (`artifacts.py` et `profile_schema.py`) doivent être
présents : un inventaire vide ne peut pas réussir. Le retour du sous-processus est également contrôlé avant la lecture
de son JSON.

| Cas de régression | Résultat exigé et observé |
| --- | --- |
| Bibliothèques Python à l’extérieur du dépôt | Bibliothèques retirées, imports applicatifs conservés |
| Bibliothèques Python sous `.runtime/python` dans le dépôt | Même séparation |
| Fichier applicatif nommé `services/json.py` | Conservé, bien que `json` soit aussi un nom de stdlib |
| Code ajouté dans `.runtime`, `.venv` ou un dossier voisin du chemin de stdlib | Conservé, aucun préfixe de dossier entier ignoré |
| Chemin sysconfig et racine du dépôt atteints par des liens | Bibliothèques reconnues, sources applicatives conservées |
| Lien d’une bibliothèque vers une source applicative ou lien extérieur vers cette source | Source conservée dans l’inventaire |
| Chemin applicatif du dépôt pointant vers un fichier de stdlib | Chemin applicatif conservé, sans lui attribuer implicitement la confiance du runtime |

Ce contrôle reste un inventaire des imports observés de cette commande. Il ne remplace pas les contrôles du kit sur les
fichiers ajoutés, les liens, le bytecode et les empreintes, et n’élargit pas leurs exclusions.

### Reproduction réelle avec CPython dans le dépôt

La reproduction locale utilise le véritable **CPython 3.12.16 Linux x86-64** déjà disponible, sans téléchargement.
Son exécutable et sa bibliothèque standard ont été copiés sous un dossier temporaire appartenant à cette expérience,
dans `.runtime/qa/reprise-2026-12-06/import-boundary-…/.runtime/python/relocated-cpython`. Un environnement virtuel neuf a
été créé par cet interpréteur avec `venv --without-pip`. Ses dépendances proviennent des paquets locaux existants, atteints
par un lien de `site-packages` ; aucune installation de dépendances ni modification de leurs fichiers n’a été effectuée.

Le runtime temporaire représente **47 187 693 octets**. Les identités `sys.prefix`, `sys.base_prefix`, le chemin `stdlib`
de `sysconfig` et les origines de PyYAML/Pydantic ont été vérifiés dans le sous-processus. L’exécutable source a pour
SHA-256 `23bc148d2b48964b621c5561ff2b81c1d9c7b717967a7491efbf12f4304882b5`.

Le test original a été extrait par AST du fichier au commit
`eda2b24f04877593f5db914a10d5a36d4ce3bdf1`, sans réécrire l’arbre de travail. Le test original, puis le test corrigé ont
été appelés avec le même interpréteur relocalisé et deux dossiers de profils distincts :

```text
BEFORE_FIX: EXPECTED_FAILURE — 140 fichiers sous le dépôt, dont 135 fichiers du runtime
AFTER_FIX: PASS — même interpréteur, fermeture applicative contrôlée
TEMPORARY_RUNTIME_REMOVED: True
NATIVE: NOT_RUN
FINAL: NOT_RUN
```

Une première préparation, limitée à PyYAML pour les dépendances tierces, ne produisait pas le JSON de la sonde et faisait
échouer le lecteur du test original (`IndexError`). Elle n’est pas comptée comme preuve. La reproduction ci-dessus emploie
l’environnement complet requis par la dérivation, notamment Pydantic. Le dossier temporaire et l’interpréteur copié ont
été supprimés après les deux appels. Le changement de version mineure de maintenance, 3.12.14 en CI contre 3.12.16 ici,
est déclaré ; une réussite CI sur le bootstrap exact reste à obtenir.

### Vérifications ciblées

Les cinq contrôles de frontière seuls réussissent : **5 PASS, 300 désélectionnés, 1,61 s**.
La sélection incluant les contrôles adjacents d’intégrité du kit réussit : **12 PASS, 293 désélectionnés, 3,12 s** :

```bash
.venv/bin/python -m pytest tests/unit/test_dist_linux_install.py -q \
  -k 'files_verified_before_the_copy or derivation_import_inventory or update_verifies_the_files_it_runs or a_module_added_at_the_root or bytecode_added_to_a_new_kit or update_refuses_a_package_folder_added'
.venv/bin/python -m ruff check tests/unit/test_dist_linux_install.py
```

Ruff : **PASS**. La sélection confirme notamment les refus avant dérivation pour un fichier altéré ou un paquet ajouté,
ainsi que l’absence de lecture d’un module ajouté à la racine et d’un bytecode injecté. Les tests de copie utilisent leurs
doubles explicitement nommés ; les sondes de dérivation et la relocalisation CPython ci-dessus exécutent le vrai Python et
le vrai script de profils. Aucun de ces résultats ne qualifie le pipeline documentaire natif.

Fichier corrigé : [test_dist_linux_install.py](../../tests/unit/test_dist_linux_install.py).
SHA-256 après correction : `138b0488727e28c9198f9bfa43185f329c958a4d7fc5374757b7ed79f3871f6c`.

Le [reçu de reproduction](artifacts/i7-ci-attempt2-2026-12-07/import-reproduction-receipt.json)
accompagne le script exact et la sortie complète visible, transcrits depuis
l’historique de l’outil après l’expérience. Aucun journal brut indépendant
n’avait été écrit pendant cette reproduction ; la transcription ne remplace
pas cette distinction. Le commit et le fichier de travail utilisés sont précisés.
