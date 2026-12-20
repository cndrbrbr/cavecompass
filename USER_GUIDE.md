# CaveCompass – Spielerhandbuch
CaveCompass zeigt mit der Kompassnadel zur nächsten geeigneten Höhle oder
zum nächsten passenden Block-Cluster, auch durch Gestein. Im Item-Tooltip
steht der Höhenunterschied; die Nadel allein zeigt keine Höhe.

## Benutzung
| Kommando | Bedeutung |
|---|---|
| /cavecompass | Höhle im Standardradius |
| /cavecompass cave 96 | Höhle bis Radius 96 (sofern Server erlaubt) |
| /cavecompass bee_nest 64 | Bienen-Nest-Cluster im Radius 64 |
| /cavecompass bee_nest 100 2 | Mindestens zwei passende Blöcke im Cluster |
| /cavecompass diamond_ore 32 1 | Nächstes einzelnes Diamanterz |

Halte einen CaveCompass in der Haupthand, um ihn neu zu konfigurieren;
ansonsten wird ein neuer Kompass ausgegeben, wenn Platz im Inventar ist.
Jeder Kompass speichert seine eigenen Einstellungen. Er wird beim Tragen
im Inventar (auch Nebenhand) periodisch aktualisiert. Tab-Vervollständigung
unterstützt Blocknamen. Serverkonfiguration begrenzt den Radius.

## Wenn kein Ziel gefunden wird
Der Tooltip meldet, dass im Radius nichts gefunden wurde. Die Nadel kann dann
noch in die letzte Richtung zeigen. Größerer Radius (soweit erlaubt) oder ein
anderes Ziel kann helfen. Verwende den Höhenhinweis nur bei gültigem Treffer.
Siehe [README mit Bildern](README.md) und [Adminhandbuch](ADMIN_GUIDE.md) für
Konfiguration. Die ADR-009-Adoption ändert keine Spielerfunktionen.
