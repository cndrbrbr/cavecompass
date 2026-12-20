# CaveCompass – arc42

Ist-Stand: main `f9ee25c71ea86cf8cd40489bce96b75e34f3d094`.
Ziel: ausschließlich Governance-Adoption, keine Änderung der Plugin-Laufzeit.
Quellen: [README](../README.md), [POM](../pom.xml), [Plugin](../src/main/resources/plugin.yml),
[Konfiguration](../src/main/resources/config.yml), [Tests](../src/test/java/de/cndrbrbr/cavecompass).

## 1. Einführung und Ziele
Spieler erhalten einen Kompass zur nächsten geeigneten Höhle oder einem Block-Cluster,
mit horizontaler Richtung und Höhenhinweis. Betreiber konfigurieren Suchaufwand und
Grenzen. Entwickler erhalten ein überprüfbares Build- und Review-Verfahren.
## 2. Randbedingungen
Spigot 1.21.11, 26.3, 26.4 und 26.4.1; Java-Bytecode 21, Builds mit JDK 25.
Server-/API-Verhalten bestimmt die Integration. ADR-009 ist zentral akzeptiert am
Pin `b7f800cdd48fc32e1c7799bf7eb04c23cc0d77a4`; die lokale Adoption ist
angenommen (Accepted, siehe Kapitel 9). Keine
Änderung von Schutzregeln, Berechtigungen oder Server-Konfiguration.
## 3. Kontextabgrenzung
Spieler interagieren über /cavecompass, Inventar und Tooltip. Spigot liefert
Spieler, Welt und Material-/Item-API. Keine separate externe Datenbank im
geprüften Quellbaum. GitHub CI/Release gehört zur Entwicklungsumgebung.
## 4. Lösungsstrategie
Suchlogik von der Bukkit-Welt über BlockLookup trennen, Kandidaten nach
Distanz und Cave-Air-/Cluster-Eignung filtern, pro Spieler gleiche Einstellungen
innerhalb eines Tick-Laufs gemeinsam auswerten. Vorhandene Architektur bleibt.
## 5. Bausteinsicht
CaveCompass initialisiert Konfiguration, Kommando und Scheduler.
GiveCompassCommand/CompassSettings validieren Eingaben; CompassUpdateTask
koordiniert die Inventar-Aktualisierung. CaveFinder, BlockMatcher,
ClusterMatcher, OpenCaveLookup und BukkitWorldLookup bilden Suche und Adapter;
CaveCompassItem/VerticalHint stellen Ergebnis und Einstellungen dar.
## 6. Laufzeitsicht
Beim Enable wird Standardkonfiguration geladen und ein periodischer Task
registriert. Dieser scannt die Inventare der Online-Spieler, berechnet ab
Spielerposition pro Einstellung einen Treffer, setzt Lodestone-Koordinate und
Höhenhinweis oder meldet fehlenden Treffer. Kein Treffer behält die letzte
Nadelrichtung; Tooltip beachten.
## 7. Verteilungssicht
Maven erzeugt versionsklassifizierte JARs für den jeweiligen Spigot-Server.
Der bestehende Build produziert Artefakte und veröffentlicht bei passenden
Tags ein Release. Neu geplant: separater PR-Caller ohne Release-Funktion.
## 8. Querschnittliche Konzepte
Konfiguration in config.yml, Kompassmarker/Ziel/Radius/Clustergröße in
PersistentDataContainer am Item. Standardmäßig nur geladene Chunks. Keine
neue Persistenz, Rechteprüfung oder Netzwerkabhängigkeit im Plugin.
## 9. Architekturentscheidungen
[ADR-0001: lokale ADR-009-Adoption](adr/0001-adr-009-minecraft-ausnahme.md)
(Accepted). Ergänzt nur Entwicklungs-Governance; bisherige technische
Produktentscheidungen werden als Ist-Zustand beschrieben, nicht nachträglich
als angenommene ADRs erfunden.
## 10. Qualitätsanforderungen
Korrekte Suchgeometrie, Offenheits-/Clusterfilter, Eingabeprüfung und Höhenhinweis
sichern bestehende JUnit-Tests. Der neue PR-Caller verlangt nichtleere,
fehler- und skipfreie Surefire-Reports pro Profil sowie Policy- und Dokuprüfungen;
der bestehende Build bleibt erforderlich. Ein manueller Servertest mit simuliertem
Spieler ([integration-test](../integration-test/run.sh)) prüft Kommando, Nadelziel und
Höhenhinweis auf einem echten Spigot 26.4.1; er ist kein CI-Check. Gate 1 und Gate 2 bleiben getrennt,
unbekannter Regel-/Review-/Checkstatus blockiert KI-Merge. Siehe [Testbericht](vorschlaege/dev-standards-testbericht.md).
## 11. Risiken und technische Schulden
Große Radien/Cluster und viele Spieler erhöhen Suchaufwand; keine gemessenen
Lastgrenzen. API-Kompatibilität wird gebaut; nur 26.4.1 ist zusätzlich per Servertest
geprüft. Dieser nutzt Server-Interna und kann bei neuen Versionen Anpassungen brauchen. Ohne technische Sperre sind menschliche Fehlmerges und Race Conditions
möglich. Branch-Schutzdetailabfrage lieferte HTTP 403; kein Nachweis vollständiger
Regelabwesenheit. Unabhängige Live-Evidenz erforderlich; kein Regelabbau.
## 12. Glossar
CAVE_AIR: natürlicher Höhlenluftblock. Cluster: Mindestanzahl gleicher Blöcke
im Prüf-Würfel. Lodestone: Koordinatenziel der Kompassnadel. Gate 1:
Entwurfsfreigabe. Gate 2: unabhängige menschliche Review und Merge-Freigabe.
