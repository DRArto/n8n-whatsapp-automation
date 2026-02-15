#!/usr/bin/env python3
"""
Digital Bouquet Creator - Validation Script
Tests that all components are working correctly
"""

import json
import sys

def validate_notebook():
    """Validate notebook structure"""
    try:
        with open('digital_bouquet.ipynb', 'r') as f:
            notebook = json.load(f)
        
        assert 'cells' in notebook, "Notebook missing cells"
        assert 'nbformat' in notebook, "Notebook missing format version"
        assert len(notebook['cells']) > 0, "Notebook has no cells"
        
        print("✓ Notebook structure is valid")
        print(f"  - Contains {len(notebook['cells'])} cells")
        print(f"  - Format: {notebook['nbformat']}.{notebook['nbformat_minor']}")
        return True
    except Exception as e:
        print(f"✗ Notebook validation failed: {e}")
        return False

def validate_flower_library():
    """Validate flower asset library"""
    try:
        with open('flowers.json', 'r') as f:
            library = json.load(f)
        
        required_categories = ['focal_flowers', 'filler_flowers', 'foliage']
        for category in required_categories:
            assert category in library, f"Missing category: {category}"
            assert len(library[category]) > 0, f"Category {category} is empty"
        
        total_flowers = sum(len(v) for v in library.values())
        
        print("✓ Flower library is valid")
        print(f"  - Total assets: {total_flowers}")
        print(f"  - Focal flowers: {len(library['focal_flowers'])}")
        print(f"  - Filler flowers: {len(library['filler_flowers'])}")
        print(f"  - Foliage: {len(library['foliage'])}")
        
        # Validate flower structure
        for category, flowers in library.items():
            for flower in flowers:
                required_fields = ['id', 'name', 'type', 'color', 'size']
                for field in required_fields:
                    assert field in flower, f"Flower {flower.get('id', 'unknown')} missing {field}"
        
        print("✓ All flower assets have required fields")
        return True
    except Exception as e:
        print(f"✗ Flower library validation failed: {e}")
        return False

def validate_documentation():
    """Validate documentation files exist"""
    required_files = [
        'README.md',
        'BOUQUET_README.md', 
        'QUICKSTART.md',
        'requirements.txt'
    ]
    
    all_valid = True
    for filename in required_files:
        try:
            with open(filename, 'r') as f:
                content = f.read()
                assert len(content) > 0, f"{filename} is empty"
            print(f"✓ {filename} exists and has content")
        except Exception as e:
            print(f"✗ {filename} validation failed: {e}")
            all_valid = False
    
    return all_valid

def check_imports():
    """Check if required Python packages can be imported"""
    print("\nChecking Python dependencies...")
    
    packages = [
        'json',
        'numpy',
        'matplotlib',
        'PIL',
    ]
    
    missing = []
    for package in packages:
        try:
            __import__(package)
            print(f"✓ {package} is available")
        except ImportError:
            print(f"⚠ {package} is not installed (install with: pip install -r requirements.txt)")
            missing.append(package)
    
    return len(missing) == 0

def main():
    """Run all validations"""
    print("=" * 70)
    print("Digital Bouquet Creator - Validation")
    print("=" * 70)
    print()
    
    results = []
    
    print("1. Validating Notebook...")
    results.append(validate_notebook())
    print()
    
    print("2. Validating Flower Library...")
    results.append(validate_flower_library())
    print()
    
    print("3. Validating Documentation...")
    results.append(validate_documentation())
    print()
    
    print("4. Checking Dependencies...")
    deps_ok = check_imports()
    results.append(deps_ok)
    print()
    
    print("=" * 70)
    if all(results):
        print("✓ ALL VALIDATIONS PASSED")
        print("=" * 70)
        print("\nThe Digital Bouquet Creator is ready to use!")
        print("\nNext steps:")
        print("  1. Run: jupyter notebook")
        print("  2. Open: digital_bouquet.ipynb")
        print("  3. Run all cells (Cell → Run All)")
        print("\nFor detailed instructions, see QUICKSTART.md")
        return 0
    else:
        print("✗ SOME VALIDATIONS FAILED")
        print("=" * 70)
        print("\nPlease fix the issues above before running the notebook.")
        if not deps_ok:
            print("\nInstall missing dependencies:")
            print("  pip install -r requirements.txt")
        return 1

if __name__ == '__main__':
    sys.exit(main())
