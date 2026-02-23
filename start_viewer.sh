#!/bin/bash
# Quick start script for the browser CAD viewer

set -e

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
BASE_DIR="$(dirname "$(dirname "$SCRIPT_DIR")")"

echo "=========================================="
echo "Rister Toolchanger Browser Viewer Setup"
echo "=========================================="
echo ""

# Check if we need to extract models
if [ ! -f "$BASE_DIR/rister-toolchanger/model_config.json" ]; then
    echo "📦 Extracting model transformations from OpenSCAD..."
    cd "$SCRIPT_DIR"
    python3 extract_models.py
    echo "✅ Extraction complete"
    echo ""
fi

# Check if we need to copy files
if [ ! -f "$SCRIPT_DIR/public/models/model_config.json" ]; then
    echo "📋 Copying STL files and configuration..."
    cd "$SCRIPT_DIR"
    python3 setup_viewer.py
    echo "✅ Setup complete"
    echo ""
fi

# Check if node_modules exists
if [ ! -d "$SCRIPT_DIR/node_modules" ]; then
    echo "📦 Installing npm dependencies..."
    cd "$SCRIPT_DIR"
    npm install
    echo "✅ Dependencies installed"
    echo ""
fi

echo "🚀 Starting development server..."
echo ""
echo "The viewer will open at: http://localhost:5173"
echo "Press Ctrl+C to stop the server"
echo ""

cd "$SCRIPT_DIR"
npm run dev
