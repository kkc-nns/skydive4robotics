"""Recompute three separate simulation reports. Requires Python 3.9+ only."""
import argparse
import csv
import hashlib
import io
import json
import re
import statistics
import time
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def download(item):
    url = item["file"]
    require(re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+/blob/[a-f0-9]{40}/[\w./-]+", url),
            f"Expected pinned GitHub file, got {url}")
    raw = url.replace("github.com/", "raw.githubusercontent.com/").replace("/blob/", "/")
    for attempt in range(3):
        try:
            with urlopen(raw, timeout=25) as response:
                payload = response.read(2_000_000)
            break
        except OSError:
            if attempt == 2:
                raise
            time.sleep(1 + attempt)
    require(hashlib.sha256(payload).hexdigest() == item["sha256"], f"SHA-256 mismatch for {url}")
    return payload.decode("utf-8-sig")


def extract(files, manifest):
    def rows(name):
        return csv.DictReader(io.StringIO(files[name]))

    suite = json.loads(files["suite"])
    lifts, harness, servo = [], [], []
    for r in rows("lifts"):
        if r["run"] in ("Skydive-JSON", "Skydive-buttons"):
            lifts.append({"layout": int(r["layout"]), "object": r["object"],
                          "mode": r["run"].split("-")[1], "mm": float(r["final_lift_mm"]),
                          "pass": {"1": True, "0": False}[r["passed"]]})
    for r in rows("harness"):
        harness.append({"task": r["task"], "run": r["run"], "stage": r["stage"],
                        "selected": r["run"] == suite[r["task"]]["run"],
                        "pass": {"True": True, "False": False}[r["success"]],
                        "points": round(100 * float(r["score"]), 4)})
    for r in rows("servo"):
        servo.append({"group": int(r["group"]), "task": r["task"], "method": r["method"],
                      "status": r["live_reason"], "live": int(r["live_score"]),
                      "reviewed": int(r["reviewed_score"])})
    return {"sources": {k: v["file"] for k, v in manifest.items()},
            "lifts": lifts, "harness": harness, "servo": servo}


def check(trials):
    lifts, harness, servo = (trials[k] for k in ("lifts", "harness", "servo"))
    require(len(lifts) == 12, "Expected two sets of six lifts")
    objects = {}
    for mode, count in (("JSON", 2), ("buttons", 1)):
        runs = [r for r in lifts if r["mode"] == mode]
        require(sorted(r["layout"] for r in runs) == list(range(6)), "Bad layout coverage")
        for r in runs:
            require(objects.setdefault(r["layout"], r["object"]) == r["object"], "Object mismatch")
            require((r["mm"] >= 100) is r["pass"], "Final lift disagrees with evaluator")
        require(sum(r["pass"] for r in runs) == count, "Unexpected evaluator total")
        print(f"RoboParty {mode:7}   {count}/6 passed   "
              f"median final height change {statistics.median(r['mm'] for r in runs):.4f} mm")
        if mode == "JSON":
            print("  Hypothetical final heights only  " + "  ".join(
                f">= {t} mm {sum(r['mm'] >= t for r in runs)}/6" for t in (95, 99, 100)))

    require(len(harness) == len({r["run"] for r in harness}) == 21, "Run ID mismatch")
    tasks = {r["task"] for r in harness}
    require(len(tasks) == 10, "Expected ten tasks")
    first = [r for r in harness if r["stage"] == "first"]
    again = [r for r in harness if r["stage"] != "first"]
    chosen = [r for r in again if r["selected"]]
    require(not any(r["selected"] for r in first), "First attempt in retest suite")
    for batch in (first, chosen):
        require(len(batch) == 10 and {r["task"] for r in batch} == tasks, "Task selection mismatch")
    for group, runs, expected in (("first", first, 2), ("all retests", again, 7),
                                  ("suite retests", chosen, 7)):
        passed = sum(r["pass"] for r in runs)
        require(passed == expected, f"Unexpected {group} count")
        print(f"Harness {group:13} {passed}/{len(runs)} passed   "
              f"{sum(r['points'] for r in runs):g} points")
    require(sum(r["points"] for r in chosen) == 735, "Suite points mismatch")

    methods = {"Skydive JOG", "PD", "PD + FF", "CTC", "CTC + NDO"}
    require(len(servo) == 55 and {(r["group"], r["method"]) for r in servo}
            == {(i, m) for i in range(1, 12) for m in methods}, "Incomplete X5 archive")
    counts = Counter(r["status"] for r in servo)
    changed = sum(r["live"] != r["reviewed"] for r in servo)
    require(counts == {"success": 23, "timeout": 32} and changed == 9, "X5 counts changed")
    print(f"SuperServo archive    {counts['success']} live successes   "
          f"{counts['timeout']} timeouts   {changed} scores revised")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--upstream", action="store_true", help="download and compare all pinned source rows")
    parser.add_argument("--write", action="store_true", help="rebuild trials.json from verified files")
    args = parser.parse_args()
    path = DATA / "trials.json"
    manifest = read(DATA / "sources.json")
    if args.upstream or args.write:
        trials = extract({k: download(v) for k, v in manifest.items()}, manifest)
        check(trials)
        if args.write:
            path.write_text(json.dumps(trials, indent=2) + "\n", encoding="utf-8")
        else:
            require(trials == read(path), "Local rows differ from upstream")
            print("All four SHA-256 digests and all normalized rows match.")
    else:
        trials = read(path)
        require(trials["sources"] == {k: v["file"] for k, v in manifest.items()}, "Source mismatch")
        check(trials)


if __name__ == "__main__":
    main()
