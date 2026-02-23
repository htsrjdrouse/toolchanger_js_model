#!/usr/bin/env python3
"""
Extract STL imports and transformations from OpenSCAD include files
and generate a JSON configuration for the browser-based CAD tool.
"""

import re
import os
import json
from pathlib import Path
from typing import List, Dict, Tuple

def eval_simple_expr(expr: str) -> float:
    """Evaluate simple arithmetic expressions like '19-28' or '47+32'."""
    try:
        # Remove whitespace
        expr = expr.strip()
        # Use eval for simple arithmetic (safe for our use case)
        return float(eval(expr, {"__builtins__": {}}, {}))
    except:
        return 0.0

def parse_vector(vector_str: str) -> List[float]:
    """Parse a vector like '[1, 2, 3]' or '[19-28, 47+32, -4]'."""
    # Remove brackets
    vector_str = vector_str.strip('[]')
    # Split by comma
    parts = vector_str.split(',')
    # Evaluate each part
    return [eval_simple_expr(p) for p in parts]

def extract_transforms_and_imports(content: str, base_translate: List[float] = None) -> List[Dict]:
    """
    Extract import statements with their transformations from OpenSCAD content.
    Flattens all nested translate() blocks.
    """
    if base_translate is None:
        base_translate = [0, 0, 0]
    
    results = []
    
    # Remove comments
    lines = []
    for line in content.split('\n'):
        if '//' in line:
            line = line[:line.index('//')]
        lines.append(line)
    content = '\n'.join(lines)
    content = re.sub(r'/\*.*?\*/', '', content, flags=re.DOTALL)
    
    # Find each import and trace back through nested translates
    import_pattern = r'import\s*\(\s*["\']([^"\']+)["\']\s*\)'
    
    for match in re.finditer(import_pattern, content):
        stl_path = match.group(1)
        import_pos = match.start()
        
        # Find all translate() calls before this import on the same or parent lines
        # by counting braces backwards
        translate_stack = []
        
        # Look backwards from import position
        before_import = content[:import_pos]
        
        # Find all translate([...]) patterns before this import
        translate_pattern = r'translate\s*\(\s*\[([^\]]+)\]\s*\)'
        
        # Track brace depth to know which translates apply
        brace_depth = 0
        translate_positions = []
        
        # Scan backwards to find relevant translates
        for i in range(import_pos - 1, -1, -1):
            if content[i] == '}':
                brace_depth += 1
            elif content[i] == '{':
                brace_depth -= 1
                # Look for translate before this brace
                before_brace = content[max(0, i-100):i]
                trans_match = re.search(r'translate\s*\(\s*\[([^\]]+)\]\s*\)\s*$', before_brace)
                if trans_match and brace_depth < 0:
                    translate_positions.append(trans_match.group(1))
        
        # Also check for inline translate right before import
        inline_check = content[max(0, import_pos-100):import_pos]
        inline_match = re.search(r'translate\s*\(\s*\[([^\]]+)\]\s*\)\s*$', inline_check)
        if inline_match:
            translate_positions.insert(0, inline_match.group(1))
        
        # Combine all translates
        final_translate = list(base_translate)
        for trans_str in reversed(translate_positions):
            vec = parse_vector(trans_str)
            final_translate[0] += vec[0]
            final_translate[1] += vec[1]
            final_translate[2] += vec[2]
        
        results.append({
            'path': stl_path,
            'translate': final_translate,
            'rotate': [0, 0, 0]
        })
    
    return results

def parse_include_file(filepath: Path) -> List[Dict]:
    """Parse a single include file and extract all imports with transforms."""
    with open(filepath, 'r') as f:
        content = f.read()
    
    results = extract_transforms_and_imports(content)
    
    # Deduplicate: keep only unique (path, translate, rotate) combinations
    seen = set()
    unique_results = []
    for r in results:
        key = (r['path'], tuple(r['translate']), tuple(r['rotate']))
        if key not in seen:
            seen.add(key)
            unique_results.append(r)
    
    return unique_results

def categorize_stl(stl_path: str, module_name: str) -> str:
    """Determine the category for an STL based on its path and module."""
    path_lower = stl_path.lower()
    module_lower = module_name.lower()
    
    # Map module names to categories
    category_map = {
        'x_axis': 'X_AXIS',
        'y_axis': 'Y_AXIS',
        'xy_joints': 'XY_JOINTS',
        'extrusions_hfsb5': 'EXTRUSIONS_HFSB5',
        'extrusions_hgsb5': 'EXTRUSIONS_HGSB5',
        'frame_corners': 'FRAME_CORNERS',
        'panels_skirts': 'PANELS_SKIRTS',
        'motor_mount_a': 'MOTOR_MOUNT_A',
        'motor_mount_b': 'MOTOR_MOUNT_B',
        'z_axis': 'Z_AXIS',
        'belt_tensioners': 'BELT_TENSIONERS',
        'toolhead_carriage': 'TOOLHEAD_CARRIAGE',
        'bed_assembly': 'BED_ASSEMBLY',
        'liquid_dispenser': 'LIQUID_DISPENSER',
        'luerlock_nozzle_4channel': 'LUERLOCK_NOZZLE',
        'peek_nozzle': 'PEEK_NOZZLE',
        'tip_case': 'TIP_CASE',
        'camera_tool': 'CAMERA_TOOL',
        'extruder_tool0': 'EXTRUDER_TOOL0',
        'extruder_tool1': 'EXTRUDER_TOOL1',
        'syringe_pump': 'SYRINGE_PUMP',
        'washstation': 'WASHSTATION',
        'microfluidics': 'MICROFLUIDICS',
        'cabling': 'CABLING',
        'klicky_probe': 'KLICKY_PROBE',
    }
    
    return category_map.get(module_lower, 'UNCATEGORIZED')

def main():
    base_dir = Path(__file__).parent.parent.parent / 'rister-toolchanger' / 'openscad'
    includes_dir = base_dir / 'includes'
    
    # Global offset from organized_openscad.scad
    FREECAD_OFFSET = [0, -32, 0]
    
    all_models = []
    
    # Parse all include files
    for include_file in sorted(includes_dir.glob('*.scad')):
        print(f"Parsing {include_file.name}...")
        module_name = include_file.stem
        
        try:
            imports = parse_include_file(include_file)
            
            for imp in imports:
                # Apply global offset
                final_translate = [
                    imp['translate'][0] + FREECAD_OFFSET[0],
                    imp['translate'][1] + FREECAD_OFFSET[1],
                    imp['translate'][2] + FREECAD_OFFSET[2]
                ]
                
                # Resolve STL path
                stl_path = imp['path']
                if stl_path.startswith('../stls/'):
                    stl_path = stl_path[8:]  # Remove '../stls/'
                
                # Get category
                category = categorize_stl(stl_path, module_name)
                
                # Get filename
                filename = Path(stl_path).name
                
                all_models.append({
                    'file': filename,
                    'path': stl_path,
                    'category': category,
                    'translate': final_translate,
                    'rotate': imp['rotate'],
                    'module': module_name
                })
        
        except Exception as e:
            print(f"  Error parsing {include_file.name}: {e}")
    
    # Output as JSON
    output_file = base_dir.parent / 'model_config.json'
    with open(output_file, 'w') as f:
        json.dump(all_models, f, indent=2)
    
    print(f"\nExtracted {len(all_models)} models")
    print(f"Output saved to: {output_file}")
    
    # Print summary by category
    categories = {}
    for model in all_models:
        cat = model['category']
        categories[cat] = categories.get(cat, 0) + 1
    
    print("\nModels by category:")
    for cat, count in sorted(categories.items()):
        print(f"  {cat}: {count}")

if __name__ == '__main__':
    main()
