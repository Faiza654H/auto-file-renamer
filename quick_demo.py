#!/usr/bin/env python3
"""Quick demo of the file renaming functionality."""

import os
import sys

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from utils.config import load_config
from utils.scanner import scan_folder, get_scan_summary
from utils.preview import generate_preview, get_preview_summary

def main():
    print("\n" + "=" * 80)
    print(" AUTO-RENAME COLLEGE FILES - QUICK DEMO ".center(80))
    print("=" * 80 + "\n")
    
    # Load config
    config = load_config()
    print("✓ Configuration loaded\n")
    
    # Scan sample files
    folder = "sample_files"
    print(f"Scanning folder: {folder}")
    files = scan_folder(folder, config)
    print(f"✓ Found {len(files)} files\n")
    
    # Show scan summary
    summary = get_scan_summary(files, config)
    print("File Categories:")
    for category, count in summary['categories'].items():
        print(f"  {category}: {count}")
    print()
    
    # Generate preview
    print("Preview of Renames:")
    print("-" * 80)
    preview = generate_preview(files, config)
    
    for i, item in enumerate(preview, 1):
        status = "⚠" if item['has_conflict'] else "✓"
        print(f"{i}. {status} {item['old_name']}")
        print(f"   → {item['new_name']}")
        if item['has_conflict']:
            print(f"   [CONFLICT - will add numeric suffix]")
        print()
    
    # Show summary
    prev_summary = get_preview_summary(preview)
    print("-" * 80)
    print(f"Total: {prev_summary['total']} files")
    print(f"Will rename: {prev_summary['will_rename']}")
    print(f"Will skip: {prev_summary['will_skip']}")
    print(f"Conflicts: {prev_summary['conflicts']}")
    
    print("\n" + "=" * 80)
    print(" To apply these renames, run: python rename_files.py ".center(80))
    print("=" * 80 + "\n")

if __name__ == "__main__":
    main()
