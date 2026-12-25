#!/bin/bash
# Sube un video a la rama youtube-videos (una sola confirmacion, se reemplaza) e imprime su URL publica
set -e
cd "$(dirname "$0")"; R=$(git rev-parse --show-toplevel); D=$(mktemp -d); cp "$1" "$D/$2"
B=$(git -C "$R" hash-object -w "$D/$2"); T=$(printf '100644 blob %s\t%s\n' "$B" "$2" | git -C "$R" mktree)
K=$(git -C "$R" commit-tree "$T" -m "Video $2"); git -C "$R" push -q -f origin "$K:refs/heads/youtube-videos"
U="https://raw.githubusercontent.com/Josssszzzz/pixelia-ig/$K/$2"
for i in 1 2 3 4 5 6; do [ "$(curl -sL -o /dev/null -w '%{http_code}' "$U")" = 200 ] && echo "$U" && exit 0; sleep 5; done
echo "no responde: $U" >&2; exit 1
