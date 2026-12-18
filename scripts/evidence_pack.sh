#!/usr/bin/env bash
# Build SHA256SUMS.txt for an evidence folder.
# Usage: evidence_pack.sh [directory] [manifest-name]
set -euo pipefail

dir="${1:-.}"
out="${2:-SHA256SUMS.txt}"
cd "$dir"

files=()
for f in *; do
  [ -f "$f" ] || continue
  [ "$f" = "$out" ] && continue
  files+=("$f")
done

if [ "${#files[@]}" -eq 0 ]; then
  echo "no files to hash in $dir" >&2
  exit 1
fi

sha256sum "${files[@]}" > "$out"
cat "$out"
