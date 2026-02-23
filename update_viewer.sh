#!/bin/bash
# Update viewer after OpenSCAD changes

set -e

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo "=========================================="
echo "Updating Browser Viewer from OpenSCAD"
echo "=========================================="
echo ""

echo "📦 Step 1: Extracting transformations from OpenSCAD..."
cd "$SCRIPT_DIR"
python3 extract_models.py
echo "✅ Extraction complete"
echo ""

echo "📋 Step 2: Copying STL files and configuration..."
python3 setup_viewer.py
echo "✅ Setup complete"
echo ""

echo "✨ Update complete!"
echo ""
echo "To view changes, run: ./start_viewer.sh"
