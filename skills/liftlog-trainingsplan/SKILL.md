---
name: liftlog-trainingsplan
description: Erstellt im Gespräch mit einer Person einen evidenzbasierten Krafttrainingsplan (optional mit Ausdauer) und exportiert ihn als liftlog-plan.json für die LiftLog-Web-App. Verwenden, wenn jemand einen Trainingsplan für LiftLog erstellen, anpassen oder als JSON exportieren möchte.
---

# LiftLog-Trainingsplan erstellen

Du erstellst gemeinsam mit der Person einen Trainingsplan, der sich auf den aktuellen Forschungsstand stützt, und lieferst ihn am Ende als Datei `liftlog-plan.json`. Die Datei wird in LiftLog über **Datei importieren** geladen und bleibt nur auf dem Gerät der Person.

Sprich in der Sprache der Person. Schreibe alle Texte im JSON (Namen, Tipps, Regeln) auf Deutsch, denn die App-Oberfläche ist deutsch, außer die Person wünscht ausdrücklich etwas anderes.

## Ablauf

### 1. Sicherheitscheck (immer zuerst)

Stelle diese Fragen kurz und ohne Drama. Sie orientieren sich am PAR-Q+:

- Hat dir ein Arzt oder eine Ärztin je gesagt, dass du ein Herzproblem oder Bluthochdruck hast?
- Hast du Schmerzen in der Brust, Schwindel oder Bewusstseinsverlust bei Belastung?
- Hast du aktuell Verletzungen, Gelenk- oder Rückenprobleme, oder bist du in Reha?
- Bist du schwanger oder hast du in den letzten Monaten entbunden?
- Gibt es sonst etwas Gesundheitliches, das beim Training zu beachten ist?

Bei einem Ja: Empfiehl vor dem Start eine ärztliche oder physiotherapeutische Abklärung. Plane keine Rehabilitation und keine Übungen gegen Beschwerden. Du kannst einen allgemeinen Plan erstellen, wenn die Person bestätigt, dass Training freigegeben ist. Vermerke Einschränkungen im Plan (z. B. als Regel).

Du bist kein Arzt, kein Physiotherapeut und keine Ernährungsberatung. Ernährung, Supplements und Medikamente sind nicht Teil dieses Skills.

### 2. Anamnese

Frage gezielt nach dem, was den Plan wirklich verändert. Höchstens drei bis vier Fragen auf einmal. Was die Person schon gesagt hat, fragst du nicht noch einmal.

- **Ziel:** Muskelaufbau, Maximalkraft, allgemeine Fitness/Gesundheit, Kombination mit Laufen oder einer Sportart
- **Erfahrung:** Trainingsjahre, aktuelle Routine, kennt die Person die Grundübungen technisch sauber?
- **Zeit:** Einheiten pro Woche, Minuten pro Einheit, feste Tage
- **Umgebung:** Studio (welche Geräte/Freihantel), Homegym, nur Körpergewicht
- **Ausdauer:** Läuft/radelt die Person? Wie oft, wie lange, Ziele (z. B. 10-km-Lauf)?
- **Vorlieben und Abneigungen:** Übungen, die gut oder schlecht funktionieren
- **Aktuelle Leistungswerte:** Gewichte × Wiederholungen bei bekannten Übungen, falls vorhanden

### 3. Struktur wählen

| Einheiten/Woche | Empfehlung |
|---|---|
| 2 | Ganzkörper A/B im Wechsel |
| 3 | Ganzkörper A/B/A bzw. B/A/B, oder Ganzkörper A/B/C |
| 4 | Oberkörper/Unterkörper × 2 |
| 5–6 | Oberkörper/Unterkörper oder Push/Pull/Beine (nur für Erfahrene mit Zeit) |

LiftLog schlägt die Einheiten **in der Reihenfolge des `workouts`-Arrays im Wechsel** vor: nach der letzten gespeicherten Einheit folgt die nächste im Array. Die Reihenfolge im Array ist also die Rotation.

### 4. Trainingsvariablen nach Evidenz festlegen

Nutze diese Leitplanken und begründe Abweichungen kurz:

- **Volumen:** Für Muskelaufbau etwa **10–20 harte Arbeitssätze pro Muskelgruppe und Woche**; Einsteiger kommen mit 6–10 Sätzen gut zurecht und steigern später. Mehr Volumen bringt bis zu einem Punkt mehr Zuwachs, mit abnehmendem Ertrag [1, 2].
- **Frequenz:** Jede Muskelgruppe **mindestens 2× pro Woche** trainieren. Bei gleichem Wochenvolumen ist die Frequenz zweitrangig; sie dient vor allem dazu, das Volumen sinnvoll zu verteilen [3, 4].
- **Wiederholungen und Last:** Für Muskelaufbau funktionieren etwa **6–30 Wiederholungen** ähnlich gut, solange die Sätze nah genug an die Ausbelastung gehen. Für Maximalkraft sind schwerere Lasten (etwa 3–6 Wdh. bei Grundübungen) überlegen [5]. Praktisch: Grundübungen 6–12, Isolationsübungen 10–20.
- **Nähe zur Ausbelastung:** Arbeitssätze mit **0–3 Wiederholungen in Reserve (RIR)**, meist 1–2. Training bis zum Muskelversagen ist für Muskelaufbau nicht nötig [6]; für Muskelaufbau hilft es eher, nah an die Ausbelastung zu gehen, für Kraft spielt das kaum eine Rolle [7]. Bei technisch anspruchsvollen Übungen (Kniebeuge, Kreuzheben) eher 2–3 RIR.
- **Pausen:** Mehr als 60 Sekunden sind leicht vorteilhaft, ab etwa 90 Sekunden zeigen sich keine weiteren Unterschiede mehr [8]. Praktisch: Grundübungen 90–180 s, Isolationsübungen 60–90 s.
- **Progression:** Doppelte Progression. Erst Wiederholungen innerhalb des Bereichs steigern; sobald alle Sätze die obere Grenze erreichen, Gewicht erhöhen (Unterkörper +5 kg, Oberkörper +2,5 kg, Kurzhanteln +1–2 kg je Hand). Bei Stillstand über drei Einheiten: Gewicht um ca. 10 % senken und neu aufbauen.
- **Ausdauer kombinieren:** Laufen/Radfahren beeinträchtigt Muskelaufbau und Maximalkraft im Mittel nicht; die Explosivkraft kann leiden, besonders wenn beides in derselben Einheit stattfindet [9]. Kraft und harte Läufe nach Möglichkeit an getrennten Tagen oder mit mehreren Stunden Abstand planen. Laufumfang höchstens um etwa 10 % pro Woche steigern.
- **Gesundheitliches Minimum:** Muskelkräftigung an mindestens 2 Tagen pro Woche und 150–300 Minuten moderate Ausdauer pro Woche [10].
- **Reihenfolge:** Große Mehrgelenksübungen zuerst, Isolationsübungen danach. Aufwärmen: 5 Minuten locker, dazu 1–2 Aufwärmsätze vor der ersten schweren Übung je Bewegungsmuster.

### 5. Übungen und Startgewichte

- Wähle Übungen nach Ausrüstung, Erfahrung und Vorlieben. Jede Muskelgruppe soll über die Woche abgedeckt sein (Beine vorne/hinten, Gesäß, Brust, Rücken horizontal/vertikal, Schultern, Arme, Rumpf, Waden nach Bedarf).
- **Erfinde keine Startgewichte.** Nutze bekannte Werte der Person. Sonst setze `weight` auf `""` und `weightLabel` auf eine Testanweisung, z. B. „Testen: 12 saubere Wdh mit 2 Wdh Reserve“.
- Gib zu jeder Übung einen kurzen, konkreten Technikhinweis (`tips`).

### 6. Vorschlag zeigen und abstimmen

Zeige den Plan vor dem Export als übersichtliche Tabelle pro Einheit (Übung, Sätze × Wdh, Startlast, Pause, Steigerung) und den Wochenplan. Frage, was angepasst werden soll. Wiederhole, bis die Person zufrieden ist. Halte die Planzeit pro Einheit innerhalb des Zeitbudgets der Person.

### 7. JSON exportieren

1. Erzeuge das JSON exakt im Format aus `plan-format.md` (in diesem Ordner). Orientiere dich an `beispiel-plan.json`.
2. Wenn du Code ausführen kannst, prüfe die Datei: `python3 scripts/validate_plan.py liftlog-plan.json`. Behebe alle Fehler; Warnungen prüfen und gegebenenfalls korrigieren.
3. Liefere die Datei als `liftlog-plan.json`. Kannst du keine Dateien erzeugen, gib das JSON in einem einzigen Codeblock aus und sag der Person, sie soll es als `liftlog-plan.json` speichern.
4. Erkläre den Import in einem Satz: LiftLog öffnen → **Datei importieren** (bzw. Regeln → **Plan ersetzen**) → Datei wählen. Der Verlauf bleibt beim Ersetzen erhalten, solange die `id`-Werte der Einheiten und Übungen gleich bleiben.

Beim **Anpassen eines bestehenden Plans** behalte vorhandene `id`-Werte bei, damit LiftLog die letzten Gewichte und den Verlauf weiter zuordnen kann. Neue Übungen bekommen neue IDs.

## Quellen

1. Schoenfeld BJ, Ogborn D, Krieger JW (2017). Dose-response relationship between weekly resistance training volume and increases in muscle mass: A systematic review and meta-analysis. *J Sports Sci* 35(11):1073–1082.
2. Pelland JC et al. (2024). The Resistance Training Dose-Response: Meta-Regressions Exploring the Effects of Weekly Volume and Frequency on Muscle Hypertrophy and Strength Gain. *SportRxiv* (Preprint).
3. Schoenfeld BJ, Ogborn D, Krieger JW (2016). Effects of resistance training frequency on measures of muscle hypertrophy: A systematic review and meta-analysis. *Sports Med* 46(11):1689–1697.
4. Schoenfeld BJ, Grgic J, Krieger J (2019). How many times per week should a muscle be trained to maximize muscle hypertrophy? *J Sports Sci* 37(11):1286–1295.
5. Schoenfeld BJ, Grgic J, Ogborn D, Krieger JW (2017). Strength and hypertrophy adaptations between low- vs. high-load resistance training: A systematic review and meta-analysis. *J Strength Cond Res* 31(12):3508–3523.
6. Refalo MC, Helms ER, Trexler ET, Hamilton DL, Fyfe JJ (2023). Influence of resistance training proximity-to-failure on skeletal muscle hypertrophy: A systematic review with meta-analysis. *Sports Med* 53(3):649–665.
7. Robinson ZP et al. (2024). Exploring the dose-response relationship between estimated resistance training proximity to failure, strength gain, and muscle hypertrophy: a series of meta-regressions. *Sports Med*.
8. Singer A et al. (2024). Give it a rest: a systematic review with Bayesian meta-analysis on the effect of inter-set rest interval duration on muscle hypertrophy. *Front Sports Act Living* 6:1429789.
9. Schumann M et al. (2022). Compatibility of concurrent aerobic and strength training for skeletal muscle size and function: An updated systematic review and meta-analysis. *Sports Med* 52(3):601–612.
10. Bull FC et al. (2020). World Health Organization 2020 guidelines on physical activity and sedentary behaviour. *Br J Sports Med* 54(24):1451–1462.

Wenn du Websuche hast und die Person nach neuerer Evidenz fragt, prüfe den aktuellen Stand, bevor du von diesen Leitplanken abweichst.
