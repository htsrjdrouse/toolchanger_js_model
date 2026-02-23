# Rister Toolchanger Browser CAD Viewer

Browser-based 3D visualization tool for the Rister 4-dispenser toolchanger system with automatic transformation extraction from OpenSCAD.

## Prerequisites

This viewer requires the OpenSCAD source files from the main toolchanger repository:

**OpenSCAD Source Repository:** https://github.com/htsrjdrouse/rister-toolchanger/tree/4dispenser

### Setup

Clone the main toolchanger repository (contains OpenSCAD files):

```bash
git clone https://github.com/htsrjdrouse/rister-toolchanger.git -b 4dispenser

# Directory structure:
# parent/
#   └── rister-toolchanger/
#       ├── openscad/                    # OpenSCAD source files & STLs
#       │   ├── organized_openscad.scad
#       │   ├── includes/
#       │   └── stls/
#       └── toolchanger_js_model/        # Browser viewer (this directory)
#           ├── extract_models.py        # Extraction script
#           ├── setup_viewer.py          # Setup script
#           ├── start_viewer.sh          # Startup script
#           ├── update_viewer.sh         # Update script
#           ├── README.md                # This file
#           ├── src/                     # Viewer source code
#           └── public/                  # Static assets
```

The `toolchanger_js_model` directory should be placed inside the `rister-toolchanger` repository.

## Quick Start

**From the `toolchanger_js_model` directory:**

```bash
cd rister-toolchanger/toolchanger_js_model
./start_viewer.sh
```

Then open http://localhost:5173

## Features

- **Automatic Extraction**: Transforms extracted from OpenSCAD `organized_openscad.scad`
- **Proper Positioning**: All 369+ models positioned using `translate()` and `rotate()`
- **Interactive 3D View**: Rotate, pan, zoom with Three.js
- **Category Organization**: 25 categories matching OpenSCAD structure
- **Search & Filter**: Find models by filename
- **Show/Hide Controls**: Toggle individual models or entire categories

## Workflow

### After Modifying OpenSCAD

**Run these commands from the `toolchanger_js_model` directory:**

```bash
# 1. Update the OpenSCAD files
cd ../openscad
# ... make your changes to organized_openscad.scad or includes/ ...

# 2. Extract new transformations and update viewer
cd ../toolchanger_js_model
./update_viewer.sh

# 3. View changes
./start_viewer.sh
```

## Scripts

**Location:** All scripts are in the `toolchanger_js_model` directory

| Script | Purpose |
|--------|---------|
| `extract_models.py` | Parse OpenSCAD includes and extract transformations |
| `setup_viewer.py` | Copy STL files and configuration to viewer |
| `start_viewer.sh` | One-command startup (checks dependencies) |
| `update_viewer.sh` | Update viewer after OpenSCAD changes |

## Documentation

- **[QUICK_START.md](QUICK_START.md)** - Quick reference guide
- **[INDEX.md](INDEX.md)** - Documentation index
- **[toolchanger_js_model/README.md](toolchanger_js_model/README.md)** - Complete viewer documentation
- **[toolchanger_js_model/TRANSFORMATIONS.md](toolchanger_js_model/TRANSFORMATIONS.md)** - Transformation system guide

## How It Works

1. **OpenSCAD Source** (`rister-toolchanger/openscad/organized_openscad.scad`)
   - Main assembly with component includes
   - Each include file has STL imports with `translate()` transforms

2. **Extraction** (`extract_models.py`)
   - Parses all include files
   - Extracts import statements with nested transforms
   - Flattens transformations and applies global offset
   - Outputs `model_config.json`

3. **Setup** (`setup_viewer.py`)
   - Copies STL files from OpenSCAD directory
   - Copies configuration to viewer's public directory

4. **Viewer** (`toolchanger_js_model/`)
   - React + Three.js application
   - Loads models with proper position/rotation
   - Interactive 3D visualization

## Statistics

- **369 models** extracted from OpenSCAD
- **25 categories** organized
- **100% automatic** extraction
- **All transformations** preserved

## Requirements

- Python 3.6+
- Node.js 16+
- npm or yarn
- OpenSCAD source files (from main repo)

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Requires WebGL 2.0

## License

[Add your license information here]

## Related Repositories

- **Main Toolchanger Repo**: https://github.com/htsrjdrouse/rister-toolchanger/tree/4dispenser
  - Contains OpenSCAD source files
  - STL files
  - Klipper configuration
  - Hardware documentation

## Contact

Project maintained by: Richard (HTS Resources LLC)

---

*Last updated: 2025-02-23*
