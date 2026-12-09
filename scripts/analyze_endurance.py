#!/usr/bin/env python3
"""Audit Turtle Hunter text logs without a ROS installation."""
import argparse
import collections
import csv
import hashlib
import json
import re
import statistics
from pathlib import Path


def analyze(path):
    raw = Path(path).read_bytes()
    log = raw.decode("utf-8")
    stamp = r"\[(\d+\.\d+)\]"
    start = float(re.search(stamp + r" \[turtle_spawner\]: Turtle Spawner Node", log).group(1))
    end = max(map(float, re.findall(stamp, log)))
    elapsed = end - start

    def events(node, message):
        return [(float(t), n) for t, n in re.findall(stamp + rf" \[{node}\]: " + message, log)]

    spawned = events("turtle_spawner", r"Spawned a turtle named: (turtle_\d+)")
    captured = events("turtle_spawner", r"Turtle (turtle_\d+) has been captured")
    accepted = events("turtle_controller", r"Capture request accepted for (turtle_\d+)")
    sm, cm, am = ({n: t for t, n in group} for group in (spawned, captured, accepted))
    observed = [int(a or b) for a, b in re.findall(
        r"Total alive turtles: (\d+)|Received (\d+) alive turtles", log)]
    reports = re.findall(r"Operating time: ([\d.]+) s\n.*Total spawned: (\d+)\n"
                         r".*Total captured: (\d+)\n.*Active targets: (\d+)", log)
    controller = re.findall(r"Completed hunts: (\d+)\n.*Total distance: ([\d.]+) units\n"
                            r".*Average hunting time: ([\d.]+) s\n.*Fastest hunt: ([\d.]+) s", log)
    latency = [(cm[n] - am[n]) * 1000 for n in cm.keys() & am.keys()]
    wait = [cm[n] - sm[n] for n in cm.keys() & sm.keys()]
    summary = {
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "elapsed_s": round(elapsed, 6),
        "spawn_events": len(spawned), "capture_events": len(captured), "accepted_events": len(accepted),
        "unique_spawned": len(sm), "unique_captured": len(cm),
        "duplicate_spawn_events": len(spawned) - len(sm),
        "duplicate_capture_events": len(captured) - len(cm),
        "accepted_without_confirmation": sorted(am.keys() - cm.keys()),
        "confirmed_without_acceptance": sorted(cm.keys() - am.keys()),
        "unknown_captures": sorted(cm.keys() - sm.keys()),
        "remaining_targets": len(sm.keys() - cm.keys()),
        "max_observed_active": max(observed, default=0),
        "captures_per_min": round(len(captured) * 60 / elapsed, 2) if elapsed else None,
        "capture_ratio_pct": round(100 * len(captured) / len(spawned), 2) if spawned else None,
        "spawner_reports": len(reports), "controller_reports": len(controller),
        "spawner_accounting_inconsistencies": sum(int(s) - int(c) != int(a) for _, s, c, a in reports),
        "log_error_warning_traceback_matches": len(re.findall(r"\[(?:ERROR|FATAL|WARN|WARNING)\]|Traceback", log)),
        "mean_accept_to_confirm_ms": round(statistics.mean(latency), 2) if latency else None,
        "median_spawn_to_capture_s": round(statistics.median(wait), 2) if wait else None,
        "max_spawn_to_capture_s": round(max(wait), 2) if wait else None,
        "last_controller_report": controller[-1] if controller else None,
        "clean_exit_messages": log.count("process has finished cleanly"),
    }
    bins = collections.Counter(int((t - start) // 60) + 1 for t, _ in captured)
    rows, total = [], 0
    for i in range(1, int(elapsed // 60) + 2):
        seconds = min(60.0, elapsed - (i - 1) * 60)
        if seconds <= 0:
            continue
        count = bins[i]
        total += count
        rows.append((i, round(seconds, 3), count, total, round(count * 60 / seconds, 2)))
    return summary, rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log", type=Path)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    summary, rows = analyze(args.log)
    print(json.dumps(summary, indent=2))
    if args.csv:
        with args.csv.open("w", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow(["minute", "interval_seconds", "captures",
                             "cumulative_captures", "rate_per_min"])
            writer.writerows(rows)


if __name__ == "__main__":
    main()
