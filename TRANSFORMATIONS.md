# Transformation System Guide

## Overview

The browser CAD viewer uses the same transformation system as OpenSCAD, allowing STL models to be positioned and oriented in 3D space.

## Basic Transformations

### Translate (Position)

Move a model in 3D space:

**OpenSCAD**:
```openscad
translate([x, y, z]) import("model.stl");
```

**Browser Viewer** (automatic):
```json
{
  "path": "model.stl",
  "translate": [x, y, z]
}
```

**Three.js** (applied automatically):
```typescript
<mesh position={[x, y, z]}>
```

### Rotate (Orientation)

Rotate a model around X, Y, Z axes (in degrees):

**OpenSCAD**:
```openscad
rotate([rx, ry, rz]) import("model.stl");
```

**Browser Viewer** (automatic):
```json
{
  "path": "model.stl",
  "rotate": [rx, ry, rz]
}
```

**Three.js** (converted to radians):
```typescript
<mesh rotation={[rx * π/180, ry * π/180, rz * π/180]}>
```

## Nested Transformations

OpenSCAD allows nested transformations:

```openscad
translate([10, 20, 30]) {
    translate([5, 0, 0]) import("part1.stl");  // Final: [15, 20, 30]
    translate([0, 5, 0]) import("part2.stl");  // Final: [10, 25, 30]
}
```

The extraction script automatically combines nested transforms:

```json
[
  {
    "path": "part1.stl",
    "translate": [15, 20, 30]
  },
  {
    "path": "part2.stl",
    "translate": [10, 25, 30]
  }
]
```

## Global Offset

The main assembly applies a global offset to all models:

```openscad
FREECAD_OFFSET = [0, -32, 0];

translate(FREECAD_OFFSET) {
    // All components here
}
```

This offset is automatically applied during extraction.

## Coordinate System

Both OpenSCAD and Three.js use right-handed coordinate systems:

- **X-axis**: Red (left/right)
- **Y-axis**: Green (forward/back)
- **Z-axis**: Blue (up/down)

## Examples

### Simple Translation

**OpenSCAD**:
```openscad
translate([0, 31, 5]) import("dock_body.stl");
```

**Result**:
```json
{
  "path": "LiquidDispenserTool0/dock_body.stl",
  "translate": [0, -1, 5],  // Note: -32 + 31 = -1 (global offset applied)
  "rotate": [0, 0, 0]
}
```

### Nested Translation

**OpenSCAD**:
```openscad
translate([0, 31, 5]) {
    translate([0, -30, -5]) import("tubing.stl");
}
```

**Result**:
```json
{
  "path": "LiquidDispenserTool0/tubing.stl",
  "translate": [0, -31, 0],  // 0 + (31-30) + (-32) = -31
  "rotate": [0, 0, 0]
}
```

### With Rotation

**OpenSCAD**:
```openscad
translate([10, 20, 30])
    rotate([0, 0, 90])
        import("part.stl");
```

**Result**:
```json
{
  "path": "part.stl",
  "translate": [10, -12, 30],  // 20 + (-32) = -12
  "rotate": [0, 0, 90]
}
```

## Modifying Positions

### In OpenSCAD

Edit the include files in `rister-toolchanger/openscad/includes/`:

```openscad
// includes/liquid_dispenser.scad
module liquid_dispenser_tool0() {
    translate([0, 31, 5]) {  // Change these values
        import("../stls/LiquidDispenserTool0/dock_body.stl");
    }
}
```

Then regenerate:
```bash
python3 extract_models.py
python3 setup_viewer.py
```

### Directly in JSON (Quick Testing)

For quick testing, edit `public/models/model_config.json`:

```json
{
  "path": "LiquidDispenserTool0/dock_body.stl",
  "translate": [0, 10, 5],  // Modified position
  "rotate": [0, 0, 0]
}
```

Refresh the browser to see changes.

⚠️ **Warning**: Direct JSON edits will be overwritten when you run `setup_viewer.py` again.

## Debugging Transformations

### View Model Position

Open browser console and inspect the model:

```javascript
// Find a specific model
const model = models.find(m => m.file === 'dock_body.stl');
console.log('Position:', model.translate);
console.log('Rotation:', model.rotate);
```

### Visualize Coordinate Axes

The viewer shows coordinate axes at the origin:
- Red cylinder: X-axis (50mm)
- Green cylinder: Y-axis (50mm)
- Blue cylinder: Z-axis (50mm)

### Check OpenSCAD Source

To verify transformations, open the include file:

```bash
cat rister-toolchanger/openscad/includes/liquid_dispenser.scad
```

Look for `translate()` and `rotate()` calls around the `import()` statement.

## Common Issues

### Model Not Visible

1. Check if category is enabled
2. Verify translate values aren't extreme (e.g., [0, 0, 10000])
3. Check if STL file exists in `public/models/`

### Model in Wrong Position

1. Verify OpenSCAD source has correct `translate()`
2. Check if global offset is applied correctly
3. Look for nested `translate()` blocks that should be combined

### Model Rotated Incorrectly

1. Verify rotation values are in degrees (not radians)
2. Check rotation order (OpenSCAD uses XYZ order)
3. Ensure rotation is applied after translation

## Advanced: Custom Transformations

To add custom transformations without modifying OpenSCAD:

1. Create a transformation override file:

```json
// public/models/transform_overrides.json
{
  "LiquidDispenserTool0/dock_body.stl": {
    "translate": [10, 20, 30],
    "rotate": [0, 0, 45]
  }
}
```

2. Load and apply in `App.tsx`:

```typescript
useEffect(() => {
  Promise.all([
    fetch('/models/model_config.json').then(r => r.json()),
    fetch('/models/transform_overrides.json').then(r => r.json())
  ]).then(([configs, overrides]) => {
    const models = configs.map(config => {
      const override = overrides[config.path];
      return {
        ...config,
        translate: override?.translate || config.translate,
        rotate: override?.rotate || config.rotate
      };
    });
    setModels(models);
  });
}, []);
```

This allows per-model adjustments without regenerating from OpenSCAD.

## Reference

- [OpenSCAD Transformations](https://en.wikibooks.org/wiki/OpenSCAD_User_Manual/Transformations)
- [Three.js Object3D](https://threejs.org/docs/#api/en/core/Object3D)
- [React Three Fiber](https://docs.pmnd.rs/react-three-fiber)

---

*Last updated: 2025-02-23*
