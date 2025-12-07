#!/usr/bin/env python3
"""
Demo Test Script - Auto-Rename College Files

This script demonstrates the core functionality without the interactive menu.
"""

import os
from utils.config import load_config
from utils.scanner import scan_folder
from utils.preview import generate_preview, format_preview_output
from utils.logger import create_logger

def demo_scan_and_preview():
    """Demonstrate scanning and preview functionality."""
    print("=" * 80)
    print(" AUTO-RENAME COLLEGE FILES - DEMO ".center(80, "="))
    print("=" * 80)
    print()
    
    # Load configuration
    print("Loading configuration...")
    config = load_config()
    print("✓ Configuration loaded successfully")
    print()
    
    # Scan sample files folder
    folder_path = "sample_files"
    print(f"Scanning folder: {folder_path}")
    print("-" * 80)
    
    try:
        files = scan_folder(folder_path, config)
        print(f"✓ Found {len(files)} files")
        print()
        
        # Generate preview
        print("Generating preview...")
        print("-" * 80)
        preview = generate_preview(files, config)
        
        # Display preview
        output = format_preview_output(preview, show_details=True)
        print(output)
        
        # Summary
        print()
        print("=" * 80)
        print(" DEMO COMPLETE ".center(80, "="))
        print("=" * 80)
        print()
        print("To actually rename files:")
        print("  1. Run: python rename_files.py")
        print("  2. Select option 1 (Select folder)")
        print("  3. Enter: sample_files")
        print("  4. Select option 2 (Preview)")
        print("  5. Select option 3 (Apply renames)")
        print()
        
    except Exception as e:
        print(f"✗ Error: {e}")

if __name__ == "__main__":
    demo_scan_and_preview()
