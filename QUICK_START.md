# Rister Toolchanger Browser Viewer - Quick Reference

## Prerequisites

This viewer requires the OpenSCAD source files from the main toolchanger repository:

**OpenSCAD Source:** https://github.com/htsrjdrouse/rister-toolchanger/tree/4dispenser

Clone both repositories in the same parent directory:
```bash
git clone https://github.com/htsrjdrouse/rister-toolchanger.git -b 4dispenser
git clone https://github.com/htsrjdrouse/rister-toolchanger-4dispenser.git
```

## 🚀 Quick Start

```bash
cd /Users/richard/Documents/voron/Trident/lineux_toolchanger/rister-toolchanger-4dispenser
./start_viewer.sh
```

Then open your browser to **http://localhost:5173**

## 📁 What Was Created

### New Directory: `toolchanger_js_model_v2/`

A complete browser-based CAD viewer with:
- ✅ 377 STL models with proper positioning
- ✅ Transformations extracted from OpenSCAD
- ✅ Interactive 3D visualization
- ✅ Category-based organization
- ✅ Search and filtering

### Helper Scripts

| Script | Purpose |
|--------|---------|
| `extract_models.py` | Extract transformations from OpenSCAD |
| `setup_viewer.py` | Copy STLs and generate configuration |
| `start_viewer.sh` | One-command startup |
| `update_viewer.sh` | Update after OpenSCAD changes |

### Documentation

| File | Description |
|------|-------------|
| `toolchanger_js_model_v2/README.md` | Complete viewer documentation |
| `toolchanger_js_model_v2/TRANSFORMATIONS.md` | Transformation system guide |
| `PROJECT_SUMMARY.md` | Detailed project overview |
| `QUICK_START.md` | This file |

## 🔄 Workflow

### Initial Setup (Done!)

```bash
# Extract transformations from OpenSCAD
python3 extract_models.py

# Copy STLs and configuration
python3 setup_viewer.py

# Start viewer
./start_viewer.sh
```

### After Modifying OpenSCAD

```bash
# Update viewer with new changes
./update_viewer.sh

# Restart viewer
./start_viewer.sh
```

### Manual Steps

```bash
# Extract only
python3 extract_models.py

# Copy only
python3 setup_viewer.py

# Start viewer manually
cd toolchanger_js_model_v2
npm run dev
```

## 🎯 Key Features

### Transformation Support

Models are positioned using `translate()` and `rotate()` from OpenSCAD:

```openscad
// In OpenSCAD
translate([0, 31, 5]) {
    import("../stls/LiquidDispenserTool0/dock_body.stl");
}
```

Automatically becomes:

```json
{
  "path": "LiquidDispenserTool0/dock_body.stl",
  "translate": [0, -1, 5],
  "rotate": [0, 0, 0]
}
```

### Interactive Controls

- **Left drag**: Rotate view
- **Right drag**: Pan view
- **Scroll**: Zoom in/out
- **Click category**: Toggle entire category
- **Click model**: Toggle individual model
- **Search**: Filter by filename

### Categories (25 total)

- Motion System: X_AXIS, Y_AXIS, XY_JOINTS, Z_AXIS
- Frame: EXTRUSIONS_HFSB5, EXTRUSIONS_HGSB5, FRAME_CORNERS
- Drive: MOTOR_MOUNT_A, MOTOR_MOUNT_B, BELT_TENSIONERS
- Tools: LIQUID_DISPENSER, CAMERA_TOOL, EXTRUDER_TOOL0/1
- Microfluidics: SYRINGE_PUMP, WASHSTATION, LUERLOCK_NOZZLE
- And more...

## 📝 Modifying Positions

### Option 1: Edit OpenSCAD (Recommended)

```bash
# Edit the include file
nano rister-toolchanger/openscad/includes/liquid_dispenser.scad

# Change translate values
translate([0, 31, 5]) {  # Modify these
    import("../stls/LiquidDispenserTool0/dock_body.stl");
}

# Update viewer
./update_viewer.sh
```

### Option 2: Quick Test (Temporary)

```bash
# Edit the JSON directly
nano toolchanger_js_model_v2/public/models/model_config.json

# Find your model and change translate/rotate
{
  "path": "LiquidDispenserTool0/dock_body.stl",
  "translate": [0, 10, 5],  # Modified
  "rotate": [0, 0, 0]
}

# Refresh browser (no rebuild needed)
```

⚠️ **Warning**: JSON edits are overwritten by `update_viewer.sh`

## 🔍 Troubleshooting

### Viewer won't start

```bash
cd toolchanger_js_model_v2
rm -rf node_modules package-lock.json
npm install
npm run dev
```

### Models in wrong position

1. Check OpenSCAD include file
2. Verify transformations: `cat rister-toolchanger/openscad/includes/liquid_dispenser.scad`
3. Re-extract: `python3 extract_models.py`
4. Re-setup: `python3 setup_viewer.py`

### Missing models

1. Check STL exists: `ls rister-toolchanger/openscad/stls/LiquidDispenserTool0/`
2. Check path in include file matches actual filename
3. Re-run setup: `python3 setup_viewer.py`

### Port 5173 already in use

```bash
# Kill existing process
lsof -ti:5173 | xargs kill -9

# Or use different port
cd toolchanger_js_model_v2
npm run dev -- --port 5174
```

## 📊 Statistics

- **377 models** extracted
- **25 categories** organized
- **100% automatic** from OpenSCAD
- **All transformations** preserved

### Largest Categories

1. SYRINGE_PUMP: 64 models
2. EXTRUDER_TOOL0: 44 models
3. EXTRUDER_TOOL1: 43 models
4. LIQUID_DISPENSER: 22 models
5. MOTOR_MOUNT_A/B: 19 models each

## 🛠️ Development

### File Structure

```
toolchanger_js_model_v2/
├── src/
│   ├── App.tsx              # Main viewer (with transforms)
│   └── main.tsx             # React entry
├── public/
│   └── models/
│       ├── model_config.json    # 377 models with positions
│       └── [STL files]          # Organized by category
├── package.json
└── vite.config.ts
```

### Tech Stack

- React 18 + TypeScript
- Three.js + React Three Fiber
- Vite (dev server + build)
- STLLoader for geometry

### Build for Production

```bash
cd toolchanger_js_model_v2
npm run build
npm run preview
```

## 📚 Documentation

For more details, see:

- **README.md** - Complete documentation
- **TRANSFORMATIONS.md** - Transformation system
- **PROJECT_SUMMARY.md** - Technical overview

## 🎓 Learning Resources

- [OpenSCAD Transformations](https://en.wikibooks.org/wiki/OpenSCAD_User_Manual/Transformations)
- [Three.js Docs](https://threejs.org/docs/)
- [React Three Fiber](https://docs.pmnd.rs/react-three-fiber)

## 💡 Tips

1. **Start simple**: Hide most categories, show only what you need
2. **Use search**: Filter by filename to find specific parts
3. **Save views**: Browser remembers which categories are expanded
4. **Test in OpenSCAD first**: Verify positions before extracting
5. **Keep backups**: Git commit before major changes

## 🔗 Links

- **Viewer**: http://localhost:5173 (when running)
- **OpenSCAD Source**: `rister-toolchanger/openscad/organized_openscad.scad`
- **Include Files**: `rister-toolchanger/openscad/includes/`
- **STL Files**: `rister-toolchanger/openscad/stls/`

## ✅ Checklist

- [x] Extract transformations from OpenSCAD
- [x] Copy 377 STL files
- [x] Generate model configuration
- [x] Create browser viewer with transforms
- [x] Add category organization
- [x] Add search and filtering
- [x] Create documentation
- [x] Create helper scripts

## 🎉 You're Ready!

Run `./start_viewer.sh` and explore your toolchanger in 3D!

---

*Created: 2025-02-23*
*Models: 377 across 25 categories*
*Source: organized_openscad.scad*
