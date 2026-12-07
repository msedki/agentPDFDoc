# Troisième tentative CI I7 — preuves du 7 décembre 2026

**Statut :** gate portable en échec sur un contrôle documentaire ; aucun provisionnement natif, aucune position native exécutée, FINAL fermé.

Le [rapport d’analyse](../../trust-i7-ci-history-2026-12-07.md) distingue le
résultat de cette tentative, la cause liée à l’historique Git tronqué et la
correction de préparation du checkout. Le [reçu](receipt.json) lie le run
`47721933829`, le job `146311329934`, l’artefact `16018133168` et le candidat
`b8c3d03ef2e58ea899a01c4bab18dc554e8e263f`.

## Conservation des originaux

- [github-artifact.zip](github-artifact.zip) est l’archive GitHub exacte,
  234 783 octets, SHA-256
  `4810d5d4ecffeb386258ce2b9e2a2f4839473eaa03997e13d4b1ec1d23b7f80b`.
  Les treize membres passent le contrôle CRC ; les onze membres du manifeste
  de `native-proof.json` passent les contrôles de taille et de SHA-256.
- Les deux autres membres sont `native-proof.json` et `release-template.json`.
  Le reçu contenu dans ce dernier pointe vers l’empreinte exacte du premier.
  Les treize fichiers de la copie privée extraite concordent avec le ZIP.
- Les trois DOCX synthétiques et leurs annotations natives restent dans le ZIP.
  Leur présence ne signifie pas qu’un bras natif a été exécuté. Aucun jeu FINAL
  n’est contenu dans cette archive de sortie.
- [portable-junit.xml.gz](portable-junit.xml.gz) compresse le JUnit sans perte,
  avec un horodatage gzip fixé à zéro. Après décompression, ses 942 569 octets
  correspondent au membre original, SHA-256
  `cd83090b174f0eb51632daab477b2e1e9c465ec90c3edc59d25d2f003de82682`.

## Copies lisibles et empreintes

[portable-pytest.log](portable-pytest.log) et [github-job.log](github-job.log)
retirent seulement les séquences de décoration ANSI et les espaces,
tabulations ou retours chariot de fin de ligne ; CRLF devient LF. Aucune ligne,
assertion ni trace d’échec n’est supprimée. Les empreintes et tailles avant et
après transformation figurent dans le reçu. Le journal pytest original reste
dans le ZIP ; le journal GitHub brut reste dans l’acquisition privée.

Les autres JSON et les journaux Ruff/Mypy sont des copies exactes.
[history-reproduction.json](history-reproduction.json) est la copie exacte du
relevé Git de l’intégrateur comparant historique complet et clone de profondeur
un. Il ne constitue pas un nouveau résultat pytest.

[SHA256SUMS](SHA256SUMS) couvre les fichiers de ce répertoire, hors lui-même.
`native-proof.json` décrit les octets originaux dans l’archive ; le reçu et
`SHA256SUMS` décrivent les copies distribuées ici, notamment les dérivés lisibles
et le JUnit compressé. Les chemins du runner conservés dans les preuves ne sont
pas des chemins à réutiliser sur une autre machine.

## Résultat conservé

**5 663 PASS, 1 FAIL, 24 SKIP, 48 désélections**, en **335,44 s** selon le
résumé pytest. Le JUnit contient 5 688 cas, une failure et zéro error ; sa
durée interne est 335,367 s. Les deux anciens échecs d’import et de récolte
des processus sont réussis dans ce run, sans additionner un dénominateur séparé.

Le contrôleur portable récolte 531 enfants adoptés terminés pendant l’attente.
Ses trois étapes déclarent `driver_forced_stop=false`, aucun processus restant
et aucun ciblage de secours. Les codes observés des enfants comprennent 528
retours à zéro et trois retours `-9` ; cette observation ne permet pas d’affirmer
qu’aucun processus des tests n’a reçu de signal. Aucun arrêt de service natif
n’est qualifié par ces contrôles portables.
