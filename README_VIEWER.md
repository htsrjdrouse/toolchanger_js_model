# Rister Toolchanger Browser CAD Viewer v2

Browser-based 3D CAD viewer for the Rister 4-dispenser toolchanger system. This version includes proper transformations (translate/rotate) extracted from the OpenSCAD assembly.

## Prerequisites

This viewer requires the OpenSCAD source files to generate the model configuration. The OpenSCAD directory is maintained in the main toolchanger repository:

**OpenSCAD Source:** https://github.com/htsrjdrouse/rister-toolchanger/tree/4dispenser

The extraction scripts expect the OpenSCAD files to be located at:
```
../rister-toolchanger/openscad/
```

If you're setting this up fresh, clone both repositories:
```bash
git clone https://github.com/htsrjdrouse/rister-toolchanger.git -b 4dispenser
git clone https://github.com/htsrjdrouse/rister-toolchanger-4dispenser.git
```

## Features

- **3D Visualization**: Interactive Three.js/React Three Fiber viewer
- **Proper Positioning**: STL models positioned using translate/rotate from OpenSCAD
- **Category Organization**: Models grouped by component type (X-axis, Y-axis, tools, etc.)
- **Interactive Controls**: Show/hide individual models or entire categories
- **Search**: Filter models by filename
- **Persistent State**: Remembers which categories are expanded

## What's New in v2

- ✅ Models positioned using `translate()` transformations from OpenSCAD
- ✅ Support for `rotate()` transformations (converted from degrees to radians)
- ✅ Automatic extraction from `organized_openscad.scad` include files
- ✅ 377 models with proper spatial relationships
- ✅ Global FREECAD_OFFSET applied ([0, -32, 0])

## Quick Start

```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

## Architecture

### Model Configuration

Models are defined in `public/models/model_config.json`, which is automatically generated from the OpenSCAD files:

```json
{
  "file": "mgn9H_shuttle.stl",
  "path": "mgn9H_shuttle.stl",
  "category": "X_AXIS",
  "translate": [0, -32, 0],
  "rotate": [0, 0, 0],
  "module": "x_axis"
}
```

### Transformation System

The viewer applies transformations in Three.js:

```typescript
<mesh 
  position={model.translate}
  rotation={model.rotate.map(deg => deg * Math.PI / 180)}
>
```

This matches OpenSCAD's transformation order:
```openscad
translate([x, y, z]) 
  rotate([rx, ry, rz]) 
    import("model.stl");
```

### Categories

Models are organized into 25 categories:

- **Motion System**: X_AXIS, Y_AXIS, XY_JOINTS, Z_AXIS
- **Frame**: EXTRUSIONS_HFSB5, EXTRUSIONS_HGSB5, FRAME_CORNERS, PANELS_SKIRTS
- **Drive System**: MOTOR_MOUNT_A, MOTOR_MOUNT_B, BELT_TENSIONERS
- **Toolhead**: TOOLHEAD_CARRIAGE, BED_ASSEMBLY
- **Tools**: LIQUID_DISPENSER, CAMERA_TOOL, EXTRUDER_TOOL0, EXTRUDER_TOOL1
- **Microfluidics**: LUERLOCK_NOZZLE, PEEK_NOZZLE, TIP_CASE, SYRINGE_PUMP, WASHSTATION, MICROFLUIDICS
- **Accessories**: CABLING, KLICKY_PROBE

## Updating Models

When the OpenSCAD design changes:

1. **Extract model configuration**:
   ```bash
   cd /Users/richard/Documents/voron/Trident/lineux_toolchanger/rister-toolchanger-4dispenser
   python3 extract_models.py
   ```

2. **Copy STLs and configuration**:
   ```bash
   python3 setup_viewer.py
   ```

3. **Restart the dev server**:
   ```bash
   cd toolchanger_js_model_v2
   npm run dev
   ```

## File Structure

```
toolchanger_js_model_v2/
├── src/
│   ├── App.tsx              # Main viewer component
│   ├── main.tsx             # React entry point
│   └── components/          # Reusable components
├── public/
│   └── models/              # STL files and configuration
│       ├── model_config.json
│       ├── mgn9H_shuttle.stl
│       ├── LiquidDispenserTool0/
│       ├── Carriage/
│       └── ...
├── package.json
├── vite.config.ts
└── README.md
```

## Development

### Adding New Features

The viewer is built with:
- **React 18** - UI framework
- **Three.js** - 3D rendering
- **React Three Fiber** - React renderer for Three.js
- **@react-three/drei** - Useful helpers (OrbitControls, Grid, etc.)
- **Vite** - Build tool and dev server

### Modifying Transformations

To adjust model positions, edit the OpenSCAD include files in:
```
rister-toolchanger/openscad/includes/
```

Then re-run the extraction and setup scripts.

### Performance

- Models are loaded on-demand using STLLoader
- Geometries are cached by React
- Only visible models are rendered
- Grid and lighting are optimized for large assemblies

## Docker Support

```bash
# Build image
docker-compose build

# Run container
docker-compose up

# Access at http://localhost:5173
```

## Browser Compatibility

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+

Requires WebGL 2.0 support.

## Technical Specifications

**Assembly Size**: 377 models across 25 categories

**Key Components**:
- 4-channel liquid dispenser with linear actuators
- Dual extruder tools (Sherpa Micro + Bambu hotend)
- Raspberry Pi camera tool
- Syringe pump system (64 components)
- Wash station and microfluidics infrastructure

**Motion System**:
- CoreXY with MGN9/MGN12 linear rails
- 4x independent Z-axis lead screws
- Voron Trident 350mm build volume

## License

[Add your license information here]

## Contact

Project maintained by: Richard (HTS Resources LLC)
GitHub: https://github.com/htsrjdrouse/rister-toolchanger

---

*Generated from OpenSCAD assembly on 2025-02-23*
