#!/usr/bin/env python3
"""Claude Code calls this to append a scored profile row to results.csv."""
import csv, sys, os, argparse

p = argparse.ArgumentParser()
p.add_argument("--name", required=True)
p.add_argument("--url", default="")
p.add_argument("--cofounder-fit", type=int, choices=range(1, 6), required=True)
p.add_argument("--idea-viability", type=int, choices=range(1, 6), required=True)
p.add_argument("--domain-expertise", type=int, choices=range(1, 6), required=True)
p.add_argument("--sf-bay-area", choices=["true", "false"], required=True)
p.add_argument("--red-flags", default="none")
p.add_argument("--summary", required=True)
p.add_argument("--pipeline-version", type=int, required=True)
p.add_argument("--file", default="results.csv")
args = p.parse_args()

HEADERS = ["name", "url", "cofounder_fit", "idea_viability", "domain_expertise",
           "sf_bay_area", "red_flags", "summary", "pipeline_version"]

# Check for duplicate URL before appending
existing_urls = set()
if os.path.exists(args.file) and os.path.getsize(args.file) > 0:
    with open(args.file, "r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            existing_urls.add(row.get("url", ""))

if args.url in existing_urls:
    print(f"[SKIP] Duplicate: {args.name} -- URL already in {args.file}")
    sys.exit(0)

write_header = not os.path.exists(args.file) or os.path.getsize(args.file) == 0
with open(args.file, "a", newline="") as f:
    w = csv.writer(f)
    if write_header:
        w.writerow(HEADERS)
    w.writerow([
        args.name,
        args.url,
        args.cofounder_fit,
        args.idea_viability,
        args.domain_expertise,
        args.sf_bay_area,
        args.red_flags,
        args.summary,
        args.pipeline_version,
    ])

print(f"[OK] Row added: {args.name} | fit={args.cofounder_fit} idea={args.idea_viability} domain={args.domain_expertise}")
