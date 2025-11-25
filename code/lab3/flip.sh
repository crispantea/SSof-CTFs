#!/bin/bash

SYMLINK="/tmp/cris_nome_esquesito/test_symlink"
FILE="/tmp/cris_nome_esquesito/test.txt"
TARGET="/challenge/flag"

while true; do
    ln -sf "$FILE" "$SYMLINK"
    ln -sf "$TARGET" "$SYMLINK"
done
