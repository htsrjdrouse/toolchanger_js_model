# Project Summary: Browser CAD Viewer v2

## What Was Created

A new browser-based CAD viewer that properly positions STL models using transformations extracted from your OpenSCAD assembly.

## Directory Structure

```
/Users/richard/Documents/voron/Trident/lineux_toolchanger/rister-toolchanger-4dispenser/
├── toolchanger_js_model_v2/          # NEW: Updated browser viewer
│   ├── src/
│   │   └── App.tsx                   # Updated with transformation support
│   ├── public/
│   │   └── models/                   # 377 STL files + config
│   │       ├── model_config.json     # Model positions and rotations
│   │       ├── LiquidDispenserTool0/
│   │       ├── Carriage/
│   │       └── ...
│   ├── README.md                     # Complete documentation
│   └── TRANSFORMATIONS.md            # Transformation guide
│
├── extract_models.py                 # NEW: Extract transforms from OpenSCAD
├── setup_viewer.py                   # NEW: Copy STLs and setup viewer
└── rister-toolchanger/
    └── openscad/
        ├── organized_openscad.scad   # Your updated OpenSCAD file
        ├── includes/                 # Component modules
        └── stls/                     # Source STL files
```

## Key Features

### 1. Transformation Support

Models are positioned using `translate()` and `rotate()` from OpenSCAD:

```json
{
  "file": "dock_body.stl",
  "path": "LiquidDispenserTool0/dock_body.stl",
  "category": "LIQUID_DISPENSER",
  "translate": [0, -1, 5],
  "rotate": [0, 0, 0],
  "module": "liquid_dispenser"
}
```

### 2. Automatic Extraction

The `extract_models.py` script:
- ✅ Parses all 25 include files in `openscad/includes/`
- ✅ Extracts `import()` statements with their transformations
- ✅ Handles nested `translate()` blocks
- ✅ Evaluates arithmetic expressions (e.g., `19-28`)
- ✅ Applies global FREECAD_OFFSET
- ✅ Categorizes models automatically
- ✅ Outputs JSON configuration

### 3. Updated Viewer

The `App.tsx` component:
- ✅ Loads model configuration from JSON
- ✅ Applies `position` and `rotation` to each mesh
- ✅ Converts rotation from degrees to radians
- ✅ Maintains category organization
- ✅ Supports show/hide and search

### 4. Easy Updates

When you modify the OpenSCAD design:

```bash
# 1. Extract new transformations
python3 extract_models.py

# 2. Copy STLs and config
python3 setup_viewer.py

# 3. View in browser
cd toolchanger_js_model_v2
npm run dev
```

## Statistics

- **377 models** extracted from OpenSCAD
- **25 categories** (X_AXIS, Y_AXIS, tools, etc.)
- **100% automatic** extraction from include files
- **All transformations** preserved from OpenSCAD

### Models by Category

```
BED_ASSEMBLY: 9
BELT_TENSIONERS: 6
CABLING: 11
CAMERA_TOOL: 10
EXTRUDER_TOOL0: 44
EXTRUDER_TOOL1: 43
EXTRUSIONS_HFSB5: 14
EXTRUSIONS_HGSB5: 8
FRAME_CORNERS: 4
KLICKY_PROBE: 3
LIQUID_DISPENSER: 22
LUERLOCK_NOZZLE: 15
MICROFLUIDICS: 15
MOTOR_MOUNT_A: 19
MOTOR_MOUNT_B: 19
PANELS_SKIRTS: 8
PEEK_NOZZLE: 11
SYRINGE_PUMP: 64
TIP_CASE: 8
TOOLHEAD_CARRIAGE: 10
WASHSTATION: 4
XY_JOINTS: 4
X_AXIS: 3
Y_AXIS: 6
Z_AXIS: 17
```

## How It Works

### 1. OpenSCAD Structure

Your `organized_openscad.scad` includes component modules:

```openscad
include <includes/liquid_dispenser.scad>

FREECAD_OFFSET = [0, -32, 0];

translate(FREECAD_OFFSET) {
    liquid_dispenser_tool0();
}
```

### 2. Component Modules

Each include file defines a module with imports:

```openscad
// includes/liquid_dispenser.scad
module liquid_dispenser_tool0() {
    translate([0, 31, 5]) {
        import("../stls/LiquidDispenserTool0/dock_body.stl");
        translate([0, -30, -5]) import("../stls/LiquidDispenserTool0/tubing.stl");
    }
}
```

### 3. Extraction Process

`extract_models.py` parses each include file:

1. Finds all `import()` statements
2. Tracks nested `translate()` blocks
3. Combines transformations
4. Applies global offset
5. Outputs JSON configuration

### 4. Browser Rendering

`App.tsx` loads the configuration and renders:

```typescript
<mesh 
  position={model.translate}
  rotation={model.rotate.map(deg => deg * Math.PI / 180)}
>
  <STLGeometry from={model.path} />
</mesh>
```

## Differences from v1

| Feature | v1 (toolchanger_js_model) | v2 (toolchanger_js_model_v2) |
|---------|---------------------------|------------------------------|
| Positioning | All at origin | Proper transforms from OpenSCAD |
| Configuration | list.json (filenames only) | model_config.json (full metadata) |
| Categories | Keyword matching | Explicit from modules |
| Updates | Manual file list | Automatic extraction |
| Transformations | None | translate + rotate |

## Next Steps

### To Use the Viewer

```bash
cd /Users/richard/Documents/voron/Trident/lineux_toolchanger/rister-toolchanger-4dispenser/toolchanger_js_model_v2

# Install dependencies (first time only)
npm install

# Start development server
npm run dev

# Open browser to http://localhost:5173
```

### To Update After OpenSCAD Changes

```bash
cd /Users/richard/Documents/voron/Trident/lineux_toolchanger/rister-toolchanger-4dispenser

# Extract new transformations
python3 extract_models.py

# Copy STLs and config
python3 setup_viewer.py

# Restart dev server
cd toolchanger_js_model_v2
npm run dev
```

### To Adjust Model Positions

Edit the OpenSCAD include files:

```bash
# Edit a component module
nano rister-toolchanger/openscad/includes/liquid_dispenser.scad

# Change translate values
translate([0, 31, 5]) {  # Modify these numbers
    import("../stls/LiquidDispenserTool0/dock_body.stl");
}

# Regenerate
python3 extract_models.py
python3 setup_viewer.py
```

## Documentation

- **README.md** - Complete viewer documentation
- **TRANSFORMATIONS.md** - Transformation system guide
- **This file** - Project summary

## Technical Details

### Dependencies

- React 18
- Three.js
- React Three Fiber
- @react-three/drei
- Vite

### Browser Requirements

- WebGL 2.0 support
- Modern browser (Chrome 90+, Firefox 88+, Safari 14+)

### Performance

- On-demand STL loading
- Geometry caching
- Efficient rendering (only visible models)

## Troubleshooting

### Models Not Positioned Correctly

1. Check OpenSCAD include file for correct `translate()`
2. Verify global offset is applied
3. Look for nested transforms that should be combined

### Missing Models

1. Ensure STL exists in `rister-toolchanger/openscad/stls/`
2. Check path in include file matches actual file
3. Re-run `setup_viewer.py` to copy files

### Viewer Won't Start

```bash
# Reinstall dependencies
cd toolchanger_js_model_v2
rm -rf node_modules package-lock.json
npm install
npm run dev
```

## Contact

Project maintained by: Richard (HTS Resources LLC)

---

*Created: 2025-02-23*
*OpenSCAD Source: organized_openscad.scad*
*Models: 377 across 25 categories*
