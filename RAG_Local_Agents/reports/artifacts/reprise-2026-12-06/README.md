# Preuves de reprise du 6 décembre 2026

Ces fichiers conservent les essais portables antérieurs, leurs échecs et le
précontrôle local. Les logs publiés remplacent le préfixe de travail par
`<repo>` et retirent les espaces finaux ; les sorties runtime originales
sont conservées. Les 3 premiers passages sont distincts : 5 624 PASS/1 FAIL,
5 623 PASS/8 FAIL, puis 5 628 PASS/3 FAIL. Les causes et reprises sont dans
[le bilan](../../reprise-validation-2026-12-06.md). Les seuils sont inchangés.

Le quatrième passage conforme et les 41 contrôles ciblés sont conservés
séparément dans [leur reçu](../i7-ci-local-gates-2026-12-06/gate-receipt.json).
Les contrôles documentaires après régénération du brief figurent ici :
105 tests, 11 contrôles de pack et 7 contrôles de documentation. Ils ne
qualifient ni le système documentaire ni une plateforme.

Le précontrôle native-preflight.json décrit le poste local pendant les
tests, pas le runner GitHub ni une inférence. Les résultats CI ont leurs
propres artefacts et dénominateurs.

Les deux JUnit des passages en échec sont compressés sans perte (`.xml.gz`)
pour conserver leurs espaces de diagnostic et limiter la taille du dépôt.
[junit-compression.json](junit-compression.json) enregistre les empreintes
et tailles avant compression ; les octets XML se retrouvent exactement
par décompression. Les copies publiques avaient déjà remplacé le préfixe
de travail, comme les journaux ; les originaux runtime sont conservés.
