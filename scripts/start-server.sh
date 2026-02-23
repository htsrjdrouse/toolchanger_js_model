#!/bin/bash
# Quick start script for production mode

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"

cd "$PROJECT_DIR/dist" || exit 1

echo "Starting Rister Toolchanger 3D Viewer..."
echo ""
echo "Access the viewer at:"
echo "  - Local:   http://localhost:3010"
if command -v hostname &> /dev/null; then
    IP=$(hostname -I 2>/dev/null | awk '{print $1}')
    if [ -z "$IP" ]; then
        IP=$(ipconfig getifaddr en0 2>/dev/null)
    fi
    if [ -n "$IP" ]; then
        echo "  - Network: http://$IP:3010"
    fi
fi
echo ""
echo "Press Ctrl+C to stop"
echo ""

python3 -m http.server 3010
