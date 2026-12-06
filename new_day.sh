#!/usr/bin/env bash
# Usage: ./new_day.sh [year] [day]   (defaults to today's date)
set -euo pipefail

cd "$(dirname "$0")"
year="${1:-$(date +%Y)}"
day=$(printf "%02d" "$((10#${2:-$(date +%d)}))")
dir="$year/day$day"

if [ -e "$dir/solution.py" ]; then
  echo "$dir/solution.py already exists" >&2
  exit 1
fi

mkdir -p "$dir"
cp template/solution.py "$dir/solution.py"
touch "$dir/example.txt"
echo "Created $dir"
