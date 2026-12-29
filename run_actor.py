#!/usr/bin/env python3
"""Run a Ledgerline Data Actor and export its results to CSV.

Usage:
    python3 run_actor.py local-tenders
    python3 run_actor.py local-tenders --repeat-every-hours 24

Requires Python 3.9+ and an APIFY_TOKEN environment variable. No packages needed.
"""
import argparse
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.apify.com/v2"
HERE = Path(__file__).resolve().parent
TERMINAL = {"SUCCEEDED", "FAILED", "TIMED-OUT", "ABORTED"}

PRESETS = {
    "local-tenders": {
        "actor": "ledgerlinehq~uk-public-contracts-intel",
        "input": {"sources": ["contracts-finder", "find-a-tender"], "mode": "search",
                  "stages": ["planning", "tender"], "keyword": "", "minValueGbp": 0, "maxResults": 100},
        "dedupe": "noticeId",
    },
    "contract-awards": {
        "actor": "ledgerlinehq~uk-public-contracts-intel",
        "input": {"sources": ["contracts-finder", "find-a-tender"], "mode": "search",
                  "stages": ["award"], "keyword": "", "minValueGbp": 0, "maxResults": 100},
        "dedupe": "noticeId",
    },
    "new-tenders": {
        "actor": "ledgerlinehq~uk-public-contracts-intel",
        "input": {"sources": ["contracts-finder", "find-a-tender"], "mode": "new",
                  "stages": ["planning", "tender"], "keyword": "", "minValueGbp": 0,
                  "monitorId": "daily-tenders", "maxResults": 200},
    },
    "sponsor-search": {
        "actor": "ledgerlinehq~uk-visa-sponsor-register",
        "input": {"mode": "search", "keyword": "", "town": "Manchester", "county": "",
                  "route": "Skilled Worker", "rating": "", "monitorId": "default", "maxResults": 25},
    },
    "sponsor-changes": {
        "actor": "ledgerlinehq~uk-visa-sponsor-register",
        "input": {"mode": "changes", "keyword": "", "town": "Manchester", "county": "",
                  "route": "Skilled Worker", "rating": "", "monitorId": "manchester-skilled-worker",
                  "maxResults": 5000},
    },
    "food-hygiene": {
        "actor": "ledgerlinehq~uk-food-hygiene-leads",
        "input": {"address": "Brighton", "name": "", "businessType": "1", "minRating": 0,
                  "maxRating": 5, "maxResults": 25},
    },
    "tech-stack": {
        "actor": "ledgerlinehq~b2b-domain-intel-mcp",
        "input": {"domains": ["monzo.com", "octopus.energy"], "timeoutMs": 10000, "renderJs": False,
                  "checkDns": True, "includeEvidence": True, "outputMode": "full"},
    },
    "grants-search": {
        "actor": "ledgerlinehq~uk-eu-grants-monitor",
        "input": {"sources": ["find-a-grant", "ukri", "innovate-uk", "eu-funding"], "mode": "search",
                  "keyword": "", "openOnly": True, "monitorId": "default", "maxResults": 10},
    },
    "grants-new": {
        "actor": "ledgerlinehq~uk-eu-grants-monitor",
        "input": {"sources": ["find-a-grant", "ukri", "innovate-uk", "eu-funding"], "mode": "new",
                  "keyword": "", "openOnly": True, "monitorId": "weekly-grants", "maxResults": 100},
    },
}


def request(method, path, body=None):
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise SystemExit("Set the APIFY_TOKEN environment variable first.")
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(
        API + path, data=data, method=method,
        headers={"Authorization": "Bearer " + token, "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as response:
            return json.load(response)
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:500]
        raise RuntimeError(f"Apify API returned HTTP {exc.code}: {detail}") from None


def run(name):
    config = PRESETS[name]
    custom = HERE / "examples" / f"{name}.json"
    actor_input = json.loads(custom.read_text()) if custom.exists() else config["input"]
    actor = urllib.parse.quote(config["actor"], safe="~")
    current = request("POST", f"/acts/{actor}/runs", actor_input)["data"]
    run_id = current["id"]
    started = time.monotonic()
    while current["status"] not in TERMINAL:
        if time.monotonic() - started > 1800:
            raise RuntimeError(f"Stopped waiting for run {run_id}. Check it in Apify Console.")
        time.sleep(3)
        current = request("GET", f"/actor-runs/{run_id}")["data"]
    if current["status"] != "SUCCEEDED":
        raise RuntimeError(f"Run {run_id} ended with status {current['status']}.")

    rows = []
    offset = 0
    while True:
        page = request("GET", f"/datasets/{current['defaultDatasetId']}/items?clean=true&limit=1000&offset={offset}")
        rows.extend(page)
        if len(page) < 1000:
            break
        offset += len(page)
    return rows


def save(name, rows):
    config = PRESETS[name]
    out = HERE / "output"
    out.mkdir(exist_ok=True)
    state_path = out / f"{name}.seen.json"
    key = config.get("dedupe")
    seen = set(json.loads(state_path.read_text())) if key and state_path.exists() else set()
    selected = []
    for row in rows:
        if key:
            value = row.get(key)
            if value is not None:
                if value in seen:
                    continue
                seen.add(value)
        selected.append(row)

    if not selected:
        print(f"{name}: no new rows.")
        return
    path = out / f"{name}-{time.strftime('%Y%m%d-%H%M%S')}.csv"
    fields = list(dict.fromkeys(k for row in selected for k in row))
    with path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row in selected:
            clean = {}
            for field in fields:
                value = row.get(field)
                if isinstance(value, (list, dict)):
                    value = json.dumps(value, ensure_ascii=False)
                if isinstance(value, str) and value.startswith(("=", "+", "-", "@", "\t", "\r")):
                    value = "'" + value  # Prevent spreadsheet formula execution.
                clean[field] = "" if value is None else value
            writer.writerow(clean)
    if key:
        state_path.write_text(json.dumps(sorted(seen)))
    print(f"{name}: saved {len(selected)} rows to {path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("preset", choices=sorted(PRESETS))
    parser.add_argument("--repeat-every-hours", type=float, default=0,
                        help="Keep this process running and repeat at this interval.")
    parser.add_argument("--show-input", action="store_true", help="Print the input without running.")
    args = parser.parse_args()
    if args.show_input:
        custom = HERE / "examples" / f"{args.preset}.json"
        print(json.dumps(json.loads(custom.read_text()) if custom.exists() else PRESETS[args.preset]["input"], indent=2))
        return
    if args.repeat_every_hours < 0:
        parser.error("--repeat-every-hours cannot be negative")
    while True:
        try:
            save(args.preset, run(args.preset))
        except (RuntimeError, urllib.error.URLError, TimeoutError) as exc:
            print(f"Error: {exc}", file=sys.stderr)
            if not args.repeat_every_hours:
                raise SystemExit(1)
        if not args.repeat_every_hours:
            break
        time.sleep(args.repeat_every_hours * 3600)


if __name__ == "__main__":
    main()
