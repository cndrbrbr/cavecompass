# CaveCompass – Administratorhandbuch
## Installation und Build
Das passende versionsklassifizierte CaveCompass-JAR aus dem bestehenden Build
für den jeweiligen Spigot-Server auswählen, im Plugin-Verzeichnis installieren
und den Server gemäß dessen Betriebsverfahren neu starten. Build mit JDK 25,
Bytecode-Ziel Java 21. Siehe [README](README.md) und [POM](pom.xml).
Die erstmalige Aktivierung speichert die Standardkonfiguration.
Kein Deployment ist Teil der Governance-Adoption.

## Konfiguration und Betrieb
Die verbindlichen Defaults stehen in [config.yml](src/main/resources/config.yml).
| Schlüssel | Default | Zweck |
|---|---:|---|
| update-interval-ticks | 40 | Aktualisierungsintervall |
| search-radius | 48 | Standardradius pro Achse |
| max-search-radius | 128 | maximal wählbarer Radius |
| only-loaded-chunks | true | nur geladene Chunks berücksichtigen |
| min-open-blocks | 20 | Höhlen-Offenheitsgrenze |
| openness-check-radius | 2 | Radius des Offenheitswürfels |
| cluster-check-radius | 8 | Radius des Clusterwürfels |
| default-cluster-size | 3 | Standard-Mindestanzahl für Blocksuche |

Ein größerer Radius kann die Suchlast erhöhen; konkrete Lastgrenzen sind nicht
gemessen. Änderungen der Konfiguration werden beim Enable gelesen; keine
Hot-Reload-Funktion voraussetzen. Bei ausbleibendem Treffer Radius, Chunk-Ladung,
Offenheits-/Clustergrenzen prüfen. Bedienung siehe [Spielerhandbuch](USER_GUIDE.md).

## Governance und CI
Zentraler ADR-009-Pin: `f2e60e2f0a11225deab6996c5f24a5afe690d12d`.
Die [lokale Entscheidung](architektur/adr/0001-adr-009-minecraft-ausnahme.md) bleibt
bis zur menschlichen Annahme Proposed. Der bestehende Build und Tag-Release
bleiben unverändert. PR-CI ergänzt drei profilbezogene Maven-/Surefire-Jobs,
Policy-Tests, Dokumentationsprüfung und Quality Gate. Vollständige Sollchecks
und unabhängige GitHub-Evidenz gemäß [AGENTS.md](AGENTS.md) prüfen; G1/G2 getrennt,
keine Regeländerung oder Umgehung, kein Agenten-Adoptionsmerge.
[Testbericht](architektur/vorschlaege/dev-standards-testbericht.md) und PR
enthalten die Auditnachweise. Branch-Schutzdetails aktuell nicht komplett
lesbar; ein grüner Modelltest ist keine Live-Autorisierung.
