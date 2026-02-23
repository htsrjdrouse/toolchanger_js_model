#!/usr/bin/env python3
"""
Setup script for the browser-based CAD tool.
Copies STL files and generates the model configuration.
"""

import json
import shutil
from pathlib import Path

def main():
    # Paths
    script_dir = Path(__file__).parent
    openscad_dir = script_dir.parent.parent / 'rister-toolchanger' / 'openscad'
    stls_dir = openscad_dir / 'stls'
    model_config_file = openscad_dir.parent / 'model_config.json'
    
    target_public = script_dir / 'public' / 'models'
    
    # Create target directory
    target_public.mkdir(parents=True, exist_ok=True)
    
    # Load model configuration
    print("Loading model configuration...")
    with open(model_config_file, 'r') as f:
        models = json.load(f)
    
    print(f"Found {len(models)} models")
    
    # Copy STL files
    copied = 0
    missing = []
    
    for model in models:
        src_path = stls_dir / model['path']
        dst_path = target_public / model['path']
        
        # Create subdirectories
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        
        if src_path.exists():
            shutil.copy2(src_path, dst_path)
            copied += 1
        else:
            missing.append(model['path'])
    
    print(f"\nCopied {copied} STL files")
    
    if missing:
        print(f"\nWarning: {len(missing)} files not found:")
        for path in missing[:10]:  # Show first 10
            print(f"  - {path}")
        if len(missing) > 10:
            print(f"  ... and {len(missing) - 10} more")
    
    # Copy model configuration to public directory
    dst_config = target_public / 'model_config.json'
    shutil.copy2(model_config_file, dst_config)
    print(f"\nCopied model configuration to {dst_config}")
    
    print("\nSetup complete!")
    print(f"Run 'npm run dev' from this directory to start the viewer")

if __name__ == '__main__':
    main()
