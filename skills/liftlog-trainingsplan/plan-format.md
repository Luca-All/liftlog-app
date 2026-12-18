# Format der Plan-Datei (`liftlog-plan.json`)

UTF-8-kodiertes JSON. Felder mit * sind Pflicht.

## Oberste Ebene

| Feld | Typ | Bedeutung |
|---|---|---|
| `liftlogPlan`* | Zahl | Formatversion, immer `1` |
| `name`* | Text | Kurzname des Plans, z. B. `"Ganzkörper A/B"` |
| `description`* | Text | Ein Satz, z. B. `"Zwei Ganzkörpereinheiten im Wechsel"` |
| `workouts`* | Array | Krafteinheiten **in Rotationsreihenfolge** (siehe unten) |
| `schedules` | Array | Wochenplan-Varianten (siehe unten); leer lassen, wenn keine |
| `keyRule` | Objekt | `{ "title": Text, "desc": Text }` – die wichtigste Regel, groß hervorgehoben |
| `rules` | Array | `[{ "title": Text, "desc": Text }]` – weitere Trainingsregeln |
| `durationNote` | Text | Erklärung, wie die Planzeiten berechnet wurden |

## Einheit (`workouts[]`)

| Feld | Typ | Bedeutung |
|---|---|---|
| `id`* | Text | Eindeutig im Plan, nur `a-z0-9-`, z. B. `"ganzkoerper-a"`. Beim Anpassen nicht ändern. |
| `name`* | Text | z. B. `"Tag 1 · Ganzkörper A"` |
| `short`* | Text | Kurzname für Umschalter, z. B. `"Ganzkörper A"` |
| `description`* | Text | Ein Satz zum Schwerpunkt |
| `duration`* | Zahl | Planzeit in Minuten (ganzzahlig gerundet), Summe der Übungsdauern |
| `sets`* | Zahl | Summe der Arbeitssätze aller Übungen (ohne Aufwärmsätze) |
| `exercises`* | Array | Übungen in Ausführungsreihenfolge |

## Übung (`exercises[]`)

| Feld | Typ | Bedeutung |
|---|---|---|
| `id`* | Text | Eindeutig im **gesamten** Plan, z. B. `"a-kniebeuge"`. Beim Anpassen nicht ändern. |
| `n`* | Zahl | Laufende Nummer in der Einheit, ab 1 |
| `name`* | Text | Übungsname, ggf. mit Gerät in Klammern |
| `sets`* | Zahl | Arbeitssätze; `0` bei Aufwärm-Einträgen |
| `reps`* | Text | Bereich mit Halbgeviertstrich `"8–12"`, feste Zahl `"12"` oder bei Aufwärmen `"5 min"` |
| `weightLabel`* | Text | Anzeige der Startlast, z. B. `"40 kg"`, `"16 kg je Hand"`, `"Testen: …"`, `"Körpergewicht"`, `"–"` |
| `weight`* | Zahl oder `""` | Startlast in kg zum Vorbelegen; `""` wenn unbekannt oder Körpergewicht |
| `mode`* | Text | `"external"` (Zusatzlast), `"assistance"` (Unterstützung, weniger = schwerer), `"bodyweight"` (kein Gewichtsfeld), `"none"` (Aufwärmen) |
| `rest`* | Zahl | Pause zwischen den Sätzen in Sekunden; `0` bei Aufwärmen |
| `duration`* | Zahl | Geschätzte Dauer der Übung in Minuten (eine Nachkommastelle reicht) |
| `progression`* | Text | Steigerungsregel, z. B. `"+2,5 kg, wenn 3×12"`; `"–"` bei Aufwärmen |
| `tips`* | Text | Kurzer Technikhinweis |
| `warmup`* | Zahl | Anzahl Aufwärmsätze vor den Arbeitssätzen (meist 0–2) |
| `kind` | Text | `"warmup"` für reine Aufwärm-Einträge (z. B. Crosstrainer), sonst weglassen |
| `volumeMultiplier` | Zahl | `2` bei Gewicht „je Hand“, damit das Volumen stimmt; sonst weglassen |
| `unitLabel` | Text | z. B. `"je Hand"`; nur zur Information |

LiftLog erkennt das Steigerungsziel aus der **höchsten Zahl in `reps`**: Erreicht die Person in allen Sätzen diese Zahl, zeigt die App „Ziel erreicht – jetzt steigern“.

### Dauer schätzen

Pro Übung in Sekunden, danach durch 60 teilen:

```
Sätze × mittlere Wdh × 4 s
+ (Sätze − 1) × Pause
+ Aufwärmsätze × (10 Wdh × 4 s + 60 s)
+ ca. 120 s für Einstellen und Wechsel
```

Aufwärm-Einträge (`kind: "warmup"`): angegebene Minuten + 1 Minute Wechsel.

## Wochenplan (`schedules[]`)

| Feld | Typ | Bedeutung |
|---|---|---|
| `id`* | Text | z. B. `"A"` |
| `title`* | Text | z. B. `"Variante A"` |
| `subtitle`* | Text | z. B. `"2× Kraft + 2× Laufen"` |
| `duration` | Text | Wochensumme, z. B. `"3 h 45 min"` |
| `hours` | Text | Wochensumme als Dezimal, z. B. `"3,75 h"` |
| `note` | Text | Kurzbeschreibung der Woche |
| `extraNote` | Text | Zusätzlicher Hinweis |
| `days`* | Array | Genau 7 Einträge Mo–So |

Tag (`days[]`): `day` (`"Mo"` … `"So"`), `type` (`"strength"`, `"run"` oder `"rest"`), `title`, `min` (Minuten oder `null`), `note`.
