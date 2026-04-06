#!/bin/bash
# Usage: ./run.sh [number_of_profiles]
# Default: 30 profiles

set -euo pipefail

N="${1:-3}"
DIR="$(cd "$(dirname "$0")" && pwd)"

echo "=== YC Cofounder Screener ==="
echo "Profiles to screen: $N"
echo "Results: ${DIR}/results.csv"
echo ""

for i in $(seq 1 "$N"); do
    if [ "$i" -eq 1 ]; then
        NAV="In Chrome, navigate to https://www.startupschool.org/cofounder-matching/candidate/next and read the profile currently shown."
    else
        NAV="In Chrome, navigate to https://www.startupschool.org/cofounder-matching/candidate/next and read the profile shown."
    fi

    echo "[$i/$N] Screening..."

    claude -p \
        --chrome \
        --dangerously-skip-permissions \
        --verbose \
        --output-format stream-json \
        --max-turns 8 \
        --append-system-prompt-file "${DIR}/rubric.md" \
        "${NAV} Score it according to your rubric instructions. Then run python ${DIR}/append_profile.py with the appropriate flags. Stop after the append script confirms."

    echo ""
done

echo "=== Done ==="
echo "Results: ${DIR}/results.csv"
