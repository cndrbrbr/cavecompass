# ADR-009 – Testbericht CaveCompass #1

Gate 1 wurde ausdrücklich für Entwurfs-SHA `5bd5077db1884d0ae3a1955970cd1650d0ddc58d`,
PR [#1](https://github.com/cndrbrbr/cavecompass/pull/1) und den dokumentierten
Umfang samt Pin, CI, Tests und Doku erteilt. Gate 2 nicht erteilt.
Zentraler Pin: `f2e60e2f0a11225deab6996c5f24a5afe690d12d`.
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
- A7: PR-CI für Implementierungs-Head noch nicht gelaufen; tatsächliche Resultate
  und Artefakte vor Bereitstellung zur Review prüfen.
- A8: vorhandener Build-Workflow byteidentisch (Git-Blob
  `fac9e6e4b1a8eafa6b940f758eb1eb1dc4a90ce9`); freigegebene Diff-Liste
  vor Push gegen Basis prüfen. Keine Produktänderung, kein Deployment.

Historischer
[Build #17](https://github.com/cndrbrbr/cavecompass/actions/runs/48975724079)
ist nur Baseline-Evidenz, nicht finaler PR-Nachweis.
Gate 2, menschlicher Merge und Post-Merge-Audit bleiben ausstehend.
Die Schutzregel-Detailabfrage ergab HTTP 403; fehlende Live-Evidenz blockiert KI-Merge.
