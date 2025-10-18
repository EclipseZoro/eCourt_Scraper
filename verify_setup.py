#!/usr/bin/env python3

import sys
import importlib.util

def check_python_version():
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} - Need 3.8+")
        return False

def check_module(module_name):
    spec = importlib.util.find_spec(module_name)
    if spec is not None:
        print(f"✓ {module_name} - Installed")
        return True
    else:
        print(f"✗ {module_name} - Missing")
        return False

def main():
    print("\n" + "="*60)
    print("eCourts Scraper - Installation Verification")
    print("="*60 + "\n")
    
    all_ok = True
    
    print("Checking Python version...")
    all_ok &= check_python_version()
    
    print("\nChecking required modules...")
    modules = ['requests', 'bs4', 'flask']
    for module in modules:
        all_ok &= check_module(module)
    
    print("\n" + "="*60)
    if all_ok:
        print("✓ All checks passed! Ready to use.")
        print("\nQuick start:")
        print("  python ecourts_scraper.py --help")
        print("  python api_server.py")
        print("  python examples.py")
    else:
        print("✗ Some checks failed. Run setup:")
        print("\n  Windows: setup.bat")
        print("  Linux/Mac: pip install -r requirements.txt")
    print("="*60 + "\n")
    
    return 0 if all_ok else 1

if __name__ == "__main__":
    sys.exit(main())
