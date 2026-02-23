#!/bin/bash
# Regenerate list.json from STL files in public/models

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
MODELS_DIR="$PROJECT_DIR/public/models"

cd "$MODELS_DIR" || exit 1

echo "Regenerating list.json..."
ls *.stl 2>/dev/null | python3 -c "import json, sys; d=[l.strip() for l in sys.stdin if l.strip()]; json.dump(d, open('list.json', 'w'), indent=2)"

if [ -f "list.json" ]; then
    COUNT=$(cat list.json | python3 -c "import json, sys; print(len(json.load(sys.stdin)))")
    echo "✓ Generated list.json with $COUNT STL files"
else
    echo "✗ Failed to generate list.json"
    exit 1
fi
