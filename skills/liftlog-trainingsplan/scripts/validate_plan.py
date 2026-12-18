#!/usr/bin/env python3
"""Prüft eine LiftLog-Plan-Datei (liftlog-plan.json) auf das erwartete Format.

Aufruf: python3 validate_plan.py liftlog-plan.json
Exit-Code 0 = keine Fehler (Warnungen möglich), 1 = Fehler.
Nur Standardbibliothek.
"""
import json
import re
import sys

MODES = {"external", "assistance", "bodyweight", "none"}
DAY_TYPES = {"strength", "run", "rest"}
DAYS = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")

errors, warnings = [], []


def err(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def need(obj, key, types, where):
    if key not in obj:
        err(f"{where}: Feld '{key}' fehlt")
        return None
    if not isinstance(obj[key], types) or isinstance(obj[key], bool):
        err(f"{where}: Feld '{key}' hat falschen Typ ({type(obj[key]).__name__})")
        return None
    return obj[key]


def estimate_minutes(ex):
    if ex.get("kind") == "warmup":
        nums = [int(n) for n in re.findall(r"\d+", str(ex.get("reps", "")))]
        return (nums[0] if nums else 5) + 1
    nums = [int(n) for n in re.findall(r"\d+", str(ex.get("reps", "")))]
    mean_reps = sum(nums) / len(nums) if nums else 10
    sets = ex.get("sets", 0) or 0
    secs = sets * mean_reps * 4 + max(sets - 1, 0) * (ex.get("rest", 0) or 0)
    secs += (ex.get("warmup", 0) or 0) * (10 * 4 + 60) + 120
    return secs / 60


def check_exercise(ex, where, seen_ids):
    if not isinstance(ex, dict):
        err(f"{where}: keine Übung (Objekt erwartet)")
        return
    ex_id = need(ex, "id", str, where)
    if ex_id is not None:
        if not ID_RE.match(ex_id):
            err(f"{where}: id '{ex_id}' nur mit a-z, 0-9 und '-'")
        if ex_id in seen_ids:
            err(f"{where}: Übungs-id '{ex_id}' kommt mehrfach im Plan vor")
        seen_ids.add(ex_id)
    need(ex, "n", int, where)
    need(ex, "name", str, where)
    sets = need(ex, "sets", int, where)
    reps = need(ex, "reps", str, where)
    need(ex, "weightLabel", str, where)
    if "weight" not in ex:
        err(f"{where}: Feld 'weight' fehlt")
    elif not (ex["weight"] == "" or (isinstance(ex["weight"], (int, float)) and not isinstance(ex["weight"], bool))):
        err(f"{where}: 'weight' muss Zahl oder \"\" sein")
    mode = need(ex, "mode", str, where)
    if mode is not None and mode not in MODES:
        err(f"{where}: mode '{mode}' ungültig, erlaubt: {sorted(MODES)}")
    need(ex, "rest", int, where)
    need(ex, "duration", (int, float), where)
    need(ex, "progression", str, where)
    need(ex, "tips", str, where)
    need(ex, "warmup", int, where)

    is_warm = ex.get("kind") == "warmup"
    if "kind" in ex and ex["kind"] != "warmup":
        err(f"{where}: kind darf nur 'warmup' sein")
    if is_warm:
        if sets not in (0, None):
            err(f"{where}: Aufwärm-Eintrag muss sets = 0 haben")
        if mode not in ("none", None):
            warn(f"{where}: Aufwärm-Eintrag sollte mode 'none' haben")
    else:
        if sets is not None and sets < 1:
            err(f"{where}: Arbeitsübung braucht mindestens 1 Satz (oder kind 'warmup')")
        if reps is not None and not re.search(r"\d", reps):
            err(f"{where}: reps '{reps}' enthält keine Zahl")
        if reps is not None and "-" in reps:
            warn(f"{where}: reps '{reps}' mit Bindestrich, Halbgeviertstrich '–' verwenden")
        if mode == "external" and ex.get("weight") == "" and not str(ex.get("weightLabel", "")).startswith("Testen"):
            warn(f"{where}: kein Startgewicht und weightLabel beginnt nicht mit 'Testen'")
        rest = ex.get("rest")
        if isinstance(rest, int) and not (30 <= rest <= 300):
            warn(f"{where}: Pause {rest} s ungewöhnlich (empfohlen 60–180 s)")
    if isinstance(ex.get("duration"), (int, float)):
        est = estimate_minutes(ex)
        if abs(est - ex["duration"]) > max(2.0, est * 0.35):
            warn(f"{where}: duration {ex['duration']} min weicht von Schätzung {est:.1f} min ab")


def check_plan(plan):
    if not isinstance(plan, dict):
        err("Oberste Ebene muss ein Objekt sein")
        return
    if plan.get("liftlogPlan") != 1:
        err("Feld 'liftlogPlan' muss 1 sein")
    if "history" in plan:
        err("Datei enthält 'history' – das ist ein Backup, kein Plan")
    need(plan, "name", str, "Plan")
    need(plan, "description", str, "Plan")
    workouts = need(plan, "workouts", list, "Plan")
    seen_w, seen_ex = set(), set()
    if workouts is not None:
        if not workouts:
            err("Plan: 'workouts' ist leer")
        for i, w in enumerate(workouts):
            where = f"workouts[{i}]"
            if not isinstance(w, dict):
                err(f"{where}: Objekt erwartet")
                continue
            w_id = need(w, "id", str, where)
            if w_id is not None:
                if not ID_RE.match(w_id):
                    err(f"{where}: id '{w_id}' nur mit a-z, 0-9 und '-'")
                if w_id in seen_w:
                    err(f"{where}: Einheiten-id '{w_id}' doppelt")
                seen_w.add(w_id)
            where = f"Einheit '{w.get('name', i)}'"
            need(w, "name", str, where)
            need(w, "short", str, where)
            need(w, "description", str, where)
            dur = need(w, "duration", (int, float), where)
            total_sets = need(w, "sets", int, where)
            exercises = need(w, "exercises", list, where)
            if not exercises:
                err(f"{where}: keine Übungen")
                continue
            for j, ex in enumerate(exercises):
                check_exercise(ex, f"{where} / Übung {j + 1} ({ex.get('name', '?') if isinstance(ex, dict) else '?'})", seen_ex)
                if isinstance(ex, dict) and ex.get("n") not in (None, j + 1):
                    warn(f"{where}: Übung {j + 1} hat n = {ex.get('n')}")
            ex_ok = [e for e in exercises if isinstance(e, dict)]
            set_sum = sum(e.get("sets", 0) for e in ex_ok if isinstance(e.get("sets"), int))
            if total_sets is not None and total_sets != set_sum:
                err(f"{where}: sets = {total_sets}, Summe der Übungssätze = {set_sum}")
            dur_sum = sum(e.get("duration", 0) for e in ex_ok if isinstance(e.get("duration"), (int, float)))
            if dur is not None and abs(dur - dur_sum) > 3:
                warn(f"{where}: duration = {dur} min, Summe der Übungsdauern = {dur_sum:.1f} min")

    schedules = plan.get("schedules", [])
    if not isinstance(schedules, list):
        err("'schedules' muss ein Array sein")
        schedules = []
    seen_s = set()
    for i, s in enumerate(schedules):
        where = f"schedules[{i}]"
        if not isinstance(s, dict):
            err(f"{where}: Objekt erwartet")
            continue
        sid = need(s, "id", str, where)
        if sid in seen_s:
            err(f"{where}: id '{sid}' doppelt")
        seen_s.add(sid)
        need(s, "title", str, where)
        need(s, "subtitle", str, where)
        days = need(s, "days", list, where)
        if days is None:
            continue
        if [d.get("day") for d in days if isinstance(d, dict)] != DAYS:
            err(f"{where}: days muss genau Mo–So in dieser Reihenfolge enthalten")
        for d in days:
            if not isinstance(d, dict):
                err(f"{where}: Tag muss Objekt sein")
                continue
            if d.get("type") not in DAY_TYPES:
                err(f"{where} {d.get('day')}: type muss strength, run oder rest sein")
            if not isinstance(d.get("title"), str):
                err(f"{where} {d.get('day')}: title fehlt")
            m = d.get("min")
            if m is not None and (not isinstance(m, (int, float)) or isinstance(m, bool)):
                err(f"{where} {d.get('day')}: min muss Zahl oder null sein")

    for key in ("keyRule",):
        if key in plan and not (isinstance(plan[key], dict) and isinstance(plan[key].get("title"), str) and isinstance(plan[key].get("desc"), str)):
            err(f"'{key}' braucht title und desc als Text")
    rules = plan.get("rules", [])
    if not isinstance(rules, list) or not all(isinstance(r, dict) and isinstance(r.get("title"), str) and isinstance(r.get("desc"), str) for r in rules):
        err("'rules' muss ein Array aus {title, desc} sein")


def main():
    if len(sys.argv) != 2:
        print("Aufruf: python3 validate_plan.py liftlog-plan.json")
        return 2
    try:
        with open(sys.argv[1], encoding="utf-8") as f:
            plan = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"FEHLER: Datei nicht lesbar: {e}")
        return 1
    check_plan(plan)
    for w in warnings:
        print(f"WARNUNG: {w}")
    for e in errors:
        print(f"FEHLER: {e}")
    if errors:
        print(f"\n{len(errors)} Fehler, {len(warnings)} Warnungen – bitte korrigieren.")
        return 1
    n_w = len(plan["workouts"])
    n_ex = sum(len(w["exercises"]) for w in plan["workouts"])
    print(f"OK: {n_w} Einheiten, {n_ex} Übungen, {len(warnings)} Warnungen.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
