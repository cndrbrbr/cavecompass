# CaveCompass – lokale ADR-009-Adoption (Welle 1)

**Datum:** 20.12.2026 · **Status: AWAITING DEVELOPER APPROVAL (Gate 1)**  
Nur Implementierungsentwurf, keine wirksame Policy, Tests oder ausführbare Konfiguration. Gate 1 muss ausdrücklich diesen PR, seinen Entwurfs-Commit-SHA und den nachstehenden Umfang genehmigen. Gate 2 und der menschliche Adoptionsmerge bleiben separat. Keine Änderung von Repository-Einstellungen oder Schutzregeln.

## 1. Ausgangslage und Quellen

- Repository: `cndrbrbr/cavecompass`, Zielbranch `main`, geprüfter Baseline-Commit `f9ee25c71ea86cf8cd40489bce96b75e34f3d094`.
- Exakter Registertreffer im [akzeptierten zentralen ADR-009](https://github.com/cndrbrbr/dev-standards/blob/f2e60e2f0a11225deab6996c5f24a5afe690d12d/doxs/architecture/adr/README.md); zentraler [PR #8](https://github.com/cndrbrbr/dev-standards/pull/8) gemergt, SHA `f2e60e2f0a11225deab6996c5f24a5afe690d12d`. Dieser unveränderliche Commit ist der vorgeschlagene Policy-Pin für alle neuen Caller-Referenzen und Modelltests. Der zentrale Original-ADR wurde mit PR #7 angenommen. RoboFortress #7/#8 sind Prozessreferenz, keine Vorlage für Produktarchitektur oder zwei Maven-Projekte.
- Der vollständige Baseline-Dateibaum enthält keine lokale AGENTS.md, ADR, arc42, DEV-Standards-Profil, zentralen Caller oder Policy-Tests. README enthält bereits Spielerkommando, Konfiguration, Build und Testanleitung. Kein vorhandenes separates Admin- oder Benutzerhandbuch. Keine Profil-Ausnahme vorgesehen.
- Plugin: Spigot, Java-Bytecode 21, CI JDK 25; `CaveCompass` registriert Kommando und periodische `CompassUpdateTask`. `GiveCompassCommand` und `CompassSettings` beschreiben ziel-/radius-/clusterbezogene Bedienung; `CaveCompassItem` und `VerticalHint` übernehmen Kompassdarstellung. `CaveFinder`, `BlockLookup`, `BukkitWorldLookup`, `OpenCaveLookup`, `ClusterMatcher` und `BlockMatcher` trennen Suche/Weltzugriff/Filter. Bestehende fünf JUnit-Testklassen plus FakeWorld-Hilfsklasse (31 @Test-Annotationen im Basisbaum; Laufzahl separat ermitteln). Keine Behauptung über Live-Spielerverhalten oder Lastgrenzen jenseits der Quellen.
- Maven: Default Minecraft 1.21.11, Profile `mc-26.3` und `mc-26.4`, Surefire 3.2.5/JUnit 5.10.2. Vorhandenes `.github/workflows/build.yml` führt für Nicht-Tag-Pushes und PRs alle drei Builds via `mvn -B clean package` ohne Test-Skip aus und lädt JARs hoch. Tags sind separat mit Release-Funktion. README nennt veraltet zwei Varianten: korrigieren, keine funktionale Änderung.
- Historische [Build #17](https://github.com/cndrbrbr/cavecompass/actions/runs/48975724079) (main) und [#18](https://github.com/cndrbrbr/cavecompass/actions/runs/48975726511) (Versionsbranch) sind auf Baseline-SHA erfolgreich. Dies ist kein Nachweis für den künftigen Implementierungs-Head.
- GitHub-Branch-Metadaten `protected:false`, `protection.enabled:false`, keine sichtbaren required contexts, Repository-Rulesets API `[]`, Detailabfrage Branch Protection HTTP 403 (Resource not accessible by integration). Vollständig wirksame Regeln und deren Einhaltung damit nicht unabhängig verifiziert. Bei unbekannter Evidenz kein KI-Merge; keine Rechte-/Settings-Änderung zur Behebung. Aktuelle Rulesets/Branch-Regeln durch autorisierten Menschen lesend prüfen, falls ein vollständiger Nachweis für das Audit erforderlich ist.

## 2. Zielarchitektur und ADR (Proposed)

Vorgeschlagener lokaler ADR-0001: Übernahme des zentralen ADR-009 ausschließlich für den exakten registrierten Namen und erst nach menschlichem Adoptionsmerge auf der Zielbranch. Die Ausnahme hebt nur die Pflicht zu aktivem technischem Merge-Schutz auf. Sie entfernt oder umgeht keine vorhandene Regel und ändert weder die menschliche Entscheidung noch Tests oder CI. Die zu mergende PR-Version ist keine vertrauenswürdige Quelle der akzeptierten Policy oder Sollchecks.

Alternativen: zentral registriert bleiben ohne lokale Adoption; rein menschliches Merge-Verfahren; Pflichtschutz als bisheriger Standardpfad. Begründung: nachvollziehbarer gemeinsamer Standard, ohne unnötige administrative Pflichtaktivierung für dieses registrierte Projekt. Risiken: Textpolicy ist keine Zugriffssperre; menschliche Fehlmerges und Race Conditions bleiben möglich, CI kann durch PR-Code verändert werden. Bei fehlender unabhängiger Evidenz, Register-/Zweckänderung oder nicht akzeptierter lokaler Policy bleibt KI-Merge gesperrt. Keine neue App, Rechte, Secrets, automatische Merge- oder Deployment-Logik. Rücknahme nur durch gesondert genehmigten PR.

Gate 1: explizite menschliche Genehmigung gebunden an Repo, PR, Entwurfs-SHA und Umfang; wesentliche Abweichungen erneut genehmigen. Gate 2: unabhängige autorisierte tatsächliche menschliche GitHub-APPROVED-Review (nicht PR-Autor; letzter Pusher darf unabhängiger Reviewer sein) auf exakt finalem Head, aktuelle offene nicht-Draft mergeable PR, gelöste Diskussionen, keine blockierenden Reviews, vollständige nichtleere Sollcheckmenge aus akzeptierter lokaler Policy UND tatsächlichen Regeln, alle Pflichtchecks erfolgreich, alle vorhandenen Regeln eingehalten, kein Bypass. Nicht allein Kontozuordnung, PR-Text, synthetischer Test oder ein Chat-Kommentar als GitHub-Review-Evidenz. Änderungen am Head verlangen Neubewertung und aktuelle Review. Audit: Gate 1/2, Policy-Pin/Registertreffer, Review-URL, Head, echte Regel-/Check-Evidenz, Actor und Merge-SHA. Für diesen Adoptions-PR selbst ausschließlich menschlicher Merge nach vorher wirksamer Policy; keine KI-Ausführung nach erst vorgeschlagenem ADR. ADR als Proposed bis berechtigte menschliche Annahme dokumentiert, ggf. separater Annahme-/Auditnachtrag mit eigenen Gates.

## 3. Konkreter geplanter Dateiumfang nach Gate 1

| Pfad | Änderung |
|---|---|
| `AGENTS.md` (neu) | Zentralen Architecture First/Human in Control-Standard adaptieren, exakte ADR-009-Ausnahme mit Fail-closed, beiden Gates, vertrauenswürdiger Sollcheckliste, menschlicher Adoption und Audit. |
| `architektur/README.md` (neu) | Kompakte evidenzbasierte arc42-Grundstruktur mit allen 12 Kapiteln; Ist/Proposed trennen, Governance in Randbedingungen/Entscheidungen/Qualität/Risiken, bestehende README-Inhalte referenzieren statt erfinden. |
| `architektur/adr/0001-adr-009-minecraft-ausnahme.md` (neu) | Lokaler Proposed ADR gemäß Abschnitt 2. |
| `ADMIN_GUIDE.md` (neu) | Installation und Konfiguration nur nach vorhandenen README/POM/plugin.yml/config.yml; Governance, CI, Release-/Auditvorgaben. |
| `USER_GUIDE.md` (neu) | Bestehende Bedienung und Beispiele aus README konsistent dokumentieren, keine neue Funktion; README bleibt Einstiegsseite. |
| `README.md` | Drei tatsächlich gebaute Minecraft-Varianten und JDK 25/Bytecode 21 richtig beschreiben; Dokumentationslinks; keine Bedienungsänderung. |
| `.github/pull_request_template.md` (neu) | Umfang, Gate 1, Gate 2, Head, unabhängige CI-/Regel-Evidenz und Risiko-/Testnachweis. Text ist kein Enforcement. |
| `profiles/dev-standards.json` (neu) | V2, sechs Dokumentpfade (AGENTS, arc42, lokaler ADR, Admin, User, Testbericht), exceptions [], drei Java-Maven-Komponenten mit eindeutigen IDs `maven_mc12111`, `maven_mc263`, `maven_mc264`, jeweils Verzeichnis ., Java 25, ubuntu-latest, surefire. |
| `.github/workflows/dev-standards.yml` (neu) | PR-only read-only Caller, immutable zentraler Pin; drei Maven-Adapter mit korrektem Profilinput (leer, mc-26.3, mc-26.4), policy_tests mit isoliertem Checkout des exakt gepinnten Policy-Commits, documentation abhängig von policy_tests, quality mit if: always() und direktem needs aus den drei Maven-Komponenten und documentation; echtes toJSON(needs). Keine Secrets, Deployments, Tags/Release-Publishing. |
| `tests/test_dev_standards_policy.py` (neu) | Python unittest, statische und synthetische Positiv-/Negativtests, kein Live-Merge, kein Mock-Ergebnis als GitHub-Evidenz. |
| `architektur/vorschlaege/dev-standards-testbericht.md` (neu) | Teststrategie, Traceability, Sollchecks, tatsächlich ausgeführte/nicht ausgeführte Prüfungen, Ergebnisse, Einschränkungen. |
| `architektur/vorschlaege/adr-009-cavecompass-adoption.md` | Dieser Entwurf: nach Gate 1 Freigabe und Implementierungs-/Reviewnachweise fortschreiben. |

**Bewusste Entscheidung:** drei explizite zentrale Maven-Adapter statt nur Default-Build. Zusätzliche Runnerzeit und redundanter Build gegenüber bisherigem Workflow werden für separate Surefire-Reports pro Minecraft-Profil und ein vollständig prüfbares V2-Profil in Kauf genommen. Alle Adapter-Inputs und Pins an akzeptierte zentrale Schnittstelle koppeln. Bestehendes `.github/workflows/build.yml` unverändert (Trigger, Jobs, Berechtigungen, Tag-/Release-Verhalten, JAR-Artefakte); keine Änderung an POM, Java, bestehenden JUnit-Tests, Plugin-Ressourcen, Version, Releases, Tags, Deployments, zentralem Register oder anderen Repositories. Keine Schutzregel oder Repository-Einstellung ändern. Keine echte Serverinstallation oder produktive Tests.

## 4. Tests und Abnahmekriterien

| ID | Test / Abnahme |
|---|---|
| A1 | Exakter Registertreffer und synchroner SHA-Pin in Caller/Modelltests; alle sechs Profilpfade existieren; lokale ADR-/Policy-/README-Referenzen konsistent; explizit nur lokale Proposed-Adoption bis menschlicher Merge. |
| A2 | Synthetisches zentrales `merge-evidence.py` positiv für aktiven Schutz und vollständig bekannte akzeptierte Ausnahme; negativ für nicht registrierten/falschen Namen, falschen Owner/Whitespace, PR-behaupteten Kontext, fehlende lokale Annahme, unbekannten Schutz/Regeln, fehlenden trusted_exception, Bypass und verletzte Regeln. |
| A3 | Gate 2 negativ bei fehlenden Flags, Selbstreview, unklarer menschlicher Identität/Autorisierung, falschem/alten Head, Draft, nicht aktueller/mergeable PR, offenen Diskussionen, blockierenden Reviews, leeren/manipulierten Sollchecks, fehlenden/roten/skipped Checks oder fehlenden zusätzlichen Regelchecks. Positiver unabhängiger menschlicher Reviewer als letzter Pusher. Modell gewährt keine Berechtigungen und erhebt keine Live-Evidenz. |
| A4 | Caller- und V2-Profil-Vertrag prüfen: drei IDs und Maven-Profile, Java 25, exakter zentraler SHA bei allen uses/ref/policy-sha, read-only, needs konsistent, policy_tests vor docs, kein hardcodiertes Success, keine Secrets/Deployments. Alter Build-Workflow byteidentisch. Negativfixture für fehlende Dokumente/Komponentenergebnisse; zentralen Checker verwenden, keine lokale Absenkung. |
| A5 | Lokal nach Gate 1 mit exakt verifizierter Policy-Kopie: DEV_STANDARDS_POLICY=/pfad/zur/policy python3 -m unittest discover -s tests -p test_dev_standards_policy.py -v; python3 /pfad/zur/policy/scripts/check-standards.py --root . --profile profiles/dev-standards.json --policy-sha f2e60e2f0a11225deab6996c5f24a5afe690d12d. Exit 0; Doku-Links, Pfade, Produktkonsistenz prüfen. |
| A6 | Java 25: `mvn -B clean verify -DfailIfNoTests=true` jeweils default, `-Pmc-26.3`, `-Pmc-26.4`; alle Surefire-Reports nichtleer, keine Fehler/Skips. Fehlende lokale Runtime oder Abhängigkeiten ehrlich ausweisen; CI läuft in jedem Fall auf allen drei Profilen. |
| A7 | Finaler Head: vorhandener Build plus neuer vollständiger PR-Caller grün, JAR- und drei zentrale Surefire-Berichte plus Dokumentationsreport nachweisen (Check-Namen/IDs und tatsächliche weitere konfigurierte Sollchecks live abgleichen). Synthetisches Ergebnis ersetzt weder Live-Check noch menschliche Freigabe. |
| A8 | Diff-Whitelist gegen Ausgangsstand: nur Abschnitt 3; kein Java/POM/Ressourcen-/bestehender Workflow-Diff. Kein Live-Server, keine Release- oder Deploy-Aktion; Auswirkungen auf Spieler/Server unverändert, README und Handbücher mit vorhandener Implementierung abgleichen. |

Policy-Sollchecks (beabsichtigte Job-Identitäten; genaue Check-Suiten/Provider und SHA live verifizieren): `Build CaveCompass / build`, `dev-standards / maven_mc12111 / maven`, `dev-standards / maven_mc263 / maven`, `dev-standards / maven_mc264 / maven`, `dev-standards / policy_tests`, `dev-standards / documentation / docs`, `dev-standards / quality / quality-gate-v2` plus alle tatsächlich geltenden zusätzlichen Regel-/Policychecks. Kein bloßer Namensvergleich mit PR-Text. Keine Approval-/Merge-Funktion des Callers.

## 5. Freigabestatus

- [x] Baseline und zentrale akzeptierte Revision gelesen, Registertreffer und historischer CI-Stand verifiziert.
- [ ] Gate 1: ausdrückliches APPROVED FOR IMPLEMENTATION, Repo/PR/Entwurfs-SHA/Umfang.
- [ ] Nach Gate 1: Implementierung, Testbericht, CI auf finalem Head, Dokuprüfung.
- [ ] Gate 2: unabhängige autorisierte menschliche GitHub-Review auf finalem SHA und explizite Freigabe; keine Selbstfreigabe.
- [ ] Menschlicher Adoptionsmerge durch berechtigten Entwickler nach voriger Policy.
- [ ] Post-Merge-Audit: tatsächliche lokale Adoption, Policy-Pin und Nachweise auf main; ADR Accepted nur bei belegter menschlicher Annahme, ggf. eigener Nachtrags-PR.

Dieser Draft-Commit darf allein diesen Entwurf enthalten. Bestehende CI kann auf dem Entwurfsbranch regulär laufen; keine manuell ausgelösten Builds oder produktiven Aktionen in der Entwurfsphase. Gate 1 ist noch nicht erteilt.

## 6. Gate-1-Implementierungsnachtrag (20.12.2026)
Ausdrückliche Gate-1-Freigabe durch Nutzer für [CaveCompass #1](https://github.com/cndrbrbr/cavecompass/pull/1),
Entwurfs-SHA `5bd5077db1884d0ae3a1955970cd1650d0ddc58d`, dokumentierter Umfang inkl.
Pin, CI, Tests und Doku. Kein Merge ohne Gate 2, keine Einstellungsänderungen.
Die ursprüngliche Entwurfskennzeichnung oben ist historisch; Implementierung
auf demselben PR-Branch freigegeben, ADR weiterhin Proposed. Statische
Nachzählung: 30 statt 31 @Test-Annotationen; tatsächliche Laufzahlen aus CI.
Ergebnisse siehe [Testbericht](dev-standards-testbericht.md). Gate 2 und
menschlicher Merge bleiben offen.

## 7. Pin-Aktualisierung (20.12.2026)
Der erste CI-Lauf auf `bb7423cee5a5a52955153d39774ad5a68095547a` scheiterte für `mc-26.3` und `mc-26.4`: Der Maven-Adapter
am Pin `f2e60e2f0a11225deab6996c5f24a5afe690d12d` ließ keinen Punkt in Profilnamen zu. Behoben zentral mit
[dev-standards PR #9](https://github.com/cndrbrbr/dev-standards/pull/9), Merge-SHA
`b7f800cdd48fc32e1c7799bf7eb04c23cc0d77a4`. Gate 1 wurde am 20.12.2026 im Chat ausdrücklich für
CaveCompass #1, Stand `bb7423cee5a5a52955153d39774ad5a68095547a`, und die Pin-Aktualisierung auf diesen SHA erteilt.
Alle Caller-Referenzen, Policy-Tests, AGENTS.md, ADR-0001, arc42 und Adminhandbuch verwenden
den neuen Pin; Angaben zum alten Pin in den Abschnitten 1 bis 6 sind historisch.
Register, Ausnahmelogik und übriger Umfang unverändert. Gate 2 und menschlicher
Adoptionsmerge bleiben offen.
