# ADR-009 – Testbericht CaveCompass #1

Gate 1 wurde ausdrücklich für Entwurfs-SHA `5bd5077db1884d0ae3a1955970cd1650d0ddc58d`,
PR [#1](https://github.com/cndrbrbr/cavecompass/pull/1) und den dokumentierten
Umfang samt Pin, CI, Tests und Doku erteilt. Gate 2 nicht erteilt.
Zentraler Pin: `b7f800cdd48fc32e1c7799bf7eb04c23cc0d77a4`.
[Entwurf und Abnahmekriterien A1–A8](adr-009-cavecompass-adoption.md).

## Teststrategie
Policy-Modell ausschließlich synthetisch, kein Live-Merge, keine Rechte/Secrets,
keine Serverinstallation. Vorhandene fünf Java-Testklassen (30 @Test-Annotationen,
korrigierte statische Zählung gegenüber Entwurf; keine Aussage über Laufanzahl).
Drei Java-25-Maven-Profile mit nichtleeren, fehler- und skipfreien Surefire-Reports.
Vorhandene Build-/Release-CI unverändert.

## Traceability
| IDs | Prüfung |
|---|---|
| A1 | Register, Pin, lokale Policy/ADR, V2-Pfade |
| A2–A3 | Positive und negative Modellfixtures; keine Live-Autorisierung |
| A4 | Caller, drei Adapter, Needs, unveränderter Build, Fehlfixtures |
| A5 | Lokale Python-Tests und zentraler Dokumentationschecker |
| A6 | Drei Maven-Verify-Läufe, Surefire-Berichte |
| A7 | CI auf finalem Head, vorhandener Build plus neuer Caller, Artefakte |
| A8 | Diff-Whitelist, Dokumentation, keine Produkt-/Einstellungsänderung |

## Ausführungsstatus
20.12.2026 – lokal vor Push:
- A1–A5: 9 Python-unittest-Testmethoden bestanden (inklusive parametrisierter Negativfixtures).
- Zentraler Checker: sechs Dokumentprüfungen passed, keine Fehler, keine Warnungen;
  Policy-Pin und Blob-SHAs der verwendeten zentralen Skripte/Workflows/ADR verifiziert.
- A6: Maven lokal nicht ausgeführt (Maven nicht installiert; JDK 21 statt 25).
  Drei Java-25-Verify-/Surefire-Jobs auf GitHub zwingend, kein Test-Skip.
- A7: erster PR-CI-Lauf auf `bb7423cee5a5a52955153d39774ad5a68095547a`
  ([Run](https://github.com/cndrbrbr/cavecompass/actions/runs/50621026214)): `policy_tests`,
  `documentation` und `maven_mc12111` erfolgreich; `maven_mc263` und `maven_mc264` in der
  Parameterprüfung vor Maven fehlgeschlagen, `quality` als Folge fehlgeschlagen.
  Bestehender Build erfolgreich.
- A8: vorhandener Build-Workflow byteidentisch (Git-Blob
  `fac9e6e4b1a8eafa6b940f758eb1eb1dc4a90ce9`); freigegebene Diff-Liste
  vor Push gegen Basis prüfen. Keine Produktänderung, kein Deployment.

Historischer
[Build #17](https://github.com/cndrbrbr/cavecompass/actions/runs/48975724079)
ist nur Baseline-Evidenz, nicht finaler PR-Nachweis.
Gate 2, menschlicher Merge und Post-Merge-Audit bleiben ausstehend.
Die Schutzregel-Detailabfrage ergab HTTP 403; fehlende Live-Evidenz blockiert KI-Merge.

## Pin-Aktualisierung, 20.12.2026
Pin auf `b7f800cdd48fc32e1c7799bf7eb04c23cc0d77a4` gesetzt
([dev-standards PR #9](https://github.com/cndrbrbr/dev-standards/pull/9), erlaubt Punkte in Profilnamen).
- Lokal mit exakt diesem Policy-Stand: 9 Policy-Testmethoden erfolgreich, zentraler Checker Exit 0.
- Maven lokal nicht ausgeführt (nicht installiert).
- CI auf dem Head mit neuem Pin bei Erstellung dieses Berichts ausstehend; Ergebnis im PR dokumentiert.

## Minecraft 26.4.1, 20.12.2026
Eigener Folge-PR auf Basis von CaveCompass #1: Maven-Profil `mc-26.4.1` (Spigot-API
`26.4.1-R0.1-SNAPSHOT`, `api-version` 26.4), vierter Maven-Job `maven_mc2641`, Build- und
Release-Matrix erweitert. Der geprüfte Blob von `build.yml` ist damit `c8ee87fe53fe9e6b45c06683f795a5f3b3418f55`.
Kein Java-Code geändert.
- Lokal: 9 Policy-Testmethoden und zentraler Checker erfolgreich; Maven nicht installiert.
- Nicht ausgeführt: Ladetest auf einem Spigot-Server 26.4.1.
- CI-Ergebnis im PR dokumentiert.

## Servertest mit simuliertem Spieler, 20.12.2026
`integration-test/run.sh` auf Spigot 26.4.1 (Build 4680, SHA-256
`31af910fd8e490ce3dc9f1d488708751cc9e2ba50f06b008fe171ffaba03d871`), Java 25, Container ohne Netz.
Geprüftes JAR: `CaveCompass-0.10.1-mc26.4.1.jar` aus dem
[Build auf main](https://github.com/cndrbrbr/cavecompass/actions/runs/50644576069), SHA-256
`5d983fcb675ee4f0285d709e8110ea15e86aeef1c14f93b7cc417013c110b5de`.
- 28 von 28 Prüfungen erfolgreich: Laden, Kompassvergabe, Höhlen- und Blocksuche, Höhenhinweis,
  ungültige Eingaben, kein Treffer, Aktualisierung nach Ortswechsel, Beenden.
- Gegenprobe: JAR mit unerfüllbarer Höhlengröße und JAR mit fehlender Klasse schlagen beide fehl.
- Nicht geprüft: Darstellung im echten Minecraft-Client, natürlich erzeugte Höhlen, Last, andere Versionen.
