# ADR-0001 – Lokale ADR-009-Minecraft-Ausnahme
Datum: 20.12.2026 · Status: **Proposed**

## Kontext
CaveCompass ist als exakter Name `cndrbrbr/cavecompass` im zentralen
[ADR-009](https://github.com/cndrbrbr/dev-standards/blob/b7f800cdd48fc32e1c7799bf7eb04c23cc0d77a4/doxs/architecture/adr/README.md)
registriert (akzeptierter zentraler Merge-SHA `b7f800cdd48fc32e1c7799bf7eb04c23cc0d77a4`).
Die bisherige Buildmatrix bleibt erhalten. Lokale Policy und CI werden im
Adoptions-PR vorgeschlagen und erst nach menschlicher Annahme auf main wirksam.

## Entscheidung
Nur die Pflicht zu aktivem technischem Merge-Schutz wird nach lokaler Adoption
für dieses registrierte Repository aufgehoben. Vorhandene Regeln dürfen weder
entfernt noch umgangen werden; Gate 1, Gate 2, vollständige nichtleere grüne
Sollprüfungen aus akzeptierter Policy und tatsächlichen Regeln, unabhängige
autorisierte menschliche APPROVED-Review auf exakt finalem Head (nicht PR-Autor),
gelöste Diskussionen, aktueller offener nicht-Draft mergeable PR und Audit
bleiben zwingend. Der letzte Pusher darf unabhängiger Reviewer sein.
Keine KI-Selbstfreigabe, keine eigenmächtige Annahme, kein direkter Push auf main.
Regel-/Review-/Check-Evidenz unabhängig verifizieren; Unbekanntes blockiert KI-Merge.
Der Adoptions-PR selbst wird ausschließlich durch einen Menschen nach bisheriger
Policy gemergt. Die explizite Gate-2-Freigabe ist separat erforderlich.

## Alternativen
Keine lokale Adoption; rein menschliches Merge-Verfahren; aktiven Pflichtschutz
als Standardpfad beibehalten. Kein Vorschlag, CI oder Reviews abzuschaffen.

## Begründung
Einheitliche, überprüfbare Governance ohne neue administrative Pflichtsperre,
mit unveränderlichem Pin und projektspezifischer vollständiger CI.

## Konsequenzen
Textpolicy ist keine technische Zugriffssperre. Menschliche Fehlmerges und Race
Conditions bleiben möglich. Branch-Schutzdetails sind derzeit nicht vollständig
lesbar; kein KI-Merge bei unbekannter Evidenz. Keine Änderungen an Schutzregeln,
Settings, Berechtigungen, Releases oder Produktverhalten. Bei Zweck-/Registeränderung
neu prüfen. Audit dokumentiert Gate 1/2, Policy-Pin, Review-URL, Head, tatsächliche
Regeln, vollständige Check-Ergebnisse, Actor und Merge-SHA. Status Accepted
erst nach belegter Annahme durch berechtigten Menschen, ggf. eigener Nachtrags-PR.
