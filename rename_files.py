#!/usr/bin/env python3
"""
Auto-Rename College Files

A Python CLI tool that automatically renames messy college assignment files,
notes, and screenshots into a clean, standardized format.

Author: Built with Kiro AI
Version: 1.0.0
"""

import os
import sys
import argparse
from typing import Optional, Dict, Any

# Import utility modules
from utils.config import load_config, ConfigError
from utils.scanner import scan_folder, ScanError, get_scan_summary
from utils.preview import generate_preview, format_preview_output, get_preview_summary
from utils.apply import apply_renames, format_summary_output
from utils.logger import create_logger


class AutoRenameApp:
    """Main application class for Auto-Rename College Files."""
    
    def __init__(self):
        """Initialize the application."""
        self.config = None
        self.logger = None
        self.current_folder = None
        self.current_files = []
        
    def load_configuration(self) -> bool:
        """
        Load application configuration.
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            self.config = load_config()
            self.logger = create_logger(self.config)
            print("✓ Configuration loaded successfully")
            return True
        except ConfigError as e:
            print(f"✗ Configuration error: {e}")
            print("\nPlease fix the configuration file and try again.")
            return False
    
    def display_menu(self) -> None:
        """Display the main menu."""
        print("\n" + "=" * 80)
        print(" AUTO-RENAME COLLEGE FILES ".center(80, "="))
        print("=" * 80)
        print("\nMain Menu:")
        print("  1. Select folder and scan files")
        print("  2. Preview renames")
        print("  3. Apply renames")
        print("  4. View configuration")
        print("  5. View recent log")
        print("  6. Exit")
        print("\n" + "-" * 80)
    
    def get_menu_choice(self) -> str:
        """
        Get user's menu choice with validation.
        
        Returns:
            str: Valid menu choice
        """
        while True:
            choice = input("Enter your choice (1-6): ").strip()
            
            if choice in ['1', '2', '3', '4', '5', '6']:
                return choice
            else:
                print("✗ Invalid choice. Please enter a number between 1 and 6.")
    
    def select_and_scan_folder(self) -> None:
        """Handle folder selection and scanning."""
        print("\n" + "-" * 80)
        print("SELECT FOLDER")
        print("-" * 80)
        
        # Get folder path from user
        folder_path = input("Enter folder path (or '.' for current directory): ").strip()
        
        if not folder_path:
            print("✗ No folder path provided")
            return
        
        # Expand user path and make absolute
        folder_path = os.path.expanduser(folder_path)
        folder_path = os.path.abspath(folder_path)
        
        print(f"\nScanning folder: {folder_path}")
        
        try:
            # Scan folder
            files = scan_folder(folder_path, self.config, self.logger)
            
            if not files:
                print("✗ No supported files found in folder")
                return
            
            # Store results
            self.current_folder = folder_path
            self.current_files = files
            
            # Display summary
            print(f"\n✓ Found {len(files)} files")
            
            # Get detailed summary
            summary = get_scan_summary(files, self.config)
            print(f"\nSummary:")
            print(f"  Total files: {summary['total_files']}")
            print(f"  Total size: {summary['total_size_mb']} MB")
            print(f"\n  Categories:")
            for category, count in summary['categories'].items():
                print(f"    {category}: {count}")
            
            print(f"\n  Extensions:")
            for ext, count in sorted(summary['extensions'].items()):
                print(f"    {ext}: {count}")
            
        except ScanError as e:
            print(f"✗ Scan error: {e}")
            self.current_folder = None
            self.current_files = []
    
    def preview_renames(self) -> None:
        """Handle preview of rename operations."""
        print("\n" + "-" * 80)
        print("PREVIEW RENAMES")
        print("-" * 80)
        
        if not self.current_files:
            print("✗ No files scanned. Please select and scan a folder first (option 1).")
            return
        
        print(f"\nGenerating preview for {len(self.current_files)} files...")
        
        # Generate preview
        preview = generate_preview(self.current_files, self.config)
        
        # Display formatted preview
        output = format_preview_output(preview, show_details=True)
        print(output)
        
        # Get summary
        summary = get_preview_summary(preview)
        
        if summary['conflicts'] > 0:
            print("\n⚠ WARNING: Some files have conflicts!")
            print("   Conflicts will be automatically resolved by appending numeric suffixes.")
    
    def apply_renames(self) -> None:
        """Handle applying rename operations."""
        print("\n" + "-" * 80)
        print("APPLY RENAMES")
        print("-" * 80)
        
        if not self.current_files:
            print("✗ No files scanned. Please select and scan a folder first (option 1).")
            return
        
        print(f"\nReady to rename {len(self.current_files)} files")
        print("⚠ This operation will modify your files!")
        
        # Confirm
        confirm = input("\nAre you sure you want to proceed? (yes/no): ").strip().lower()
        
        if confirm not in ['yes', 'y']:
            print("✗ Operation cancelled")
            return
        
        print("\nApplying renames...")
        
        # Apply renames
        stats = apply_renames(self.current_files, self.config, self.logger, dry_run=False)
        
        # Display summary
        summary = format_summary_output(stats)
        print(summary)
        
        # Clear current files after rename
        if stats['successful'] > 0:
            print("\n✓ Files have been renamed. Clearing current selection.")
            self.current_files = []
            self.current_folder = None
    
    def view_configuration(self) -> None:
        """Display current configuration."""
        print("\n" + "-" * 80)
        print("CONFIGURATION")
        print("-" * 80)
        
        if not self.config:
            print("✗ No configuration loaded")
            return
        
        print("\nSubjects:")
        for subject in self.config['subjects']:
            print(f"  - {subject}")
        
        print("\nPatterns:")
        for category, patterns in self.config['patterns'].items():
            print(f"  {category}:")
            for pattern in patterns:
                print(f"    - {pattern}")
        
        print("\nFormats:")
        for category, format_str in self.config['formats'].items():
            print(f"  {category}: {format_str}")
        
        print("\nOptions:")
        for key, value in self.config['options'].items():
            if key == 'supported_extensions':
                print(f"  {key}: {len(value)} extensions")
            else:
                print(f"  {key}: {value}")
    
    def view_recent_log(self) -> None:
        """Display recent log entries."""
        print("\n" + "-" * 80)
        print("RECENT LOG")
        print("-" * 80)
        
        from utils.logger import read_log
        
        log_file = self.config.get('options', {}).get('log_file', 'rename_log.txt')
        lines = read_log(log_file, lines=30)
        
        if not lines:
            print("\n✗ No log entries found")
            return
        
        print(f"\nShowing last {len(lines)} log entries:\n")
        for line in lines:
            print(line.rstrip())
    
    def run(self) -> None:
        """Main application loop."""
        print("\n" + "=" * 80)
        print(" Welcome to Auto-Rename College Files ".center(80, "="))
        print("=" * 80)
        print("\nA tool to automatically rename messy college files into a clean format")
        
        # Load configuration
        if not self.load_configuration():
            sys.exit(1)
        
        # Main loop
        while True:
            try:
                self.display_menu()
                choice = self.get_menu_choice()
                
                if choice == '1':
                    self.select_and_scan_folder()
                elif choice == '2':
                    self.preview_renames()
                elif choice == '3':
                    self.apply_renames()
                elif choice == '4':
                    self.view_configuration()
                elif choice == '5':
                    self.view_recent_log()
                elif choice == '6':
                    print("\n" + "=" * 80)
                    print("Thank you for using Auto-Rename College Files!")
                    print("=" * 80)
                    sys.exit(0)
                
            except KeyboardInterrupt:
                print("\n\n✗ Operation interrupted by user")
                confirm = input("Do you want to exit? (yes/no): ").strip().lower()
                if confirm in ['yes', 'y']:
                    print("\nGoodbye!")
                    sys.exit(0)
            except Exception as e:
                print(f"\n✗ Unexpected error: {e}")
                print("Please report this issue if it persists.")


def run_cli_mode(args):
    """Run in CLI mode with command-line arguments."""
    print("\n" + "=" * 80)
    print(" AUTO-RENAME COLLEGE FILES - CLI MODE ".center(80))
    print("=" * 80 + "\n")
    
    # Load configuration
    try:
        config = load_config(args.config if args.config else 'config.json')
        logger = create_logger(config)
        print("✓ Configuration loaded successfully\n")
    except ConfigError as e:
        print(f"✗ Configuration error: {e}")
        sys.exit(1)
    
    # Validate input folder
    input_folder = args.input_folder
    if not os.path.exists(input_folder):
        print(f"✗ Error: Folder does not exist: {input_folder}")
        sys.exit(1)
    
    # Scan folder
    print(f"Scanning folder: {input_folder}")
    try:
        files = scan_folder(input_folder, config, logger)
        print(f"✓ Found {len(files)} files\n")
    except ScanError as e:
        print(f"✗ Scan error: {e}")
        sys.exit(1)
    
    if not files:
        print("✗ No files found to rename")
        sys.exit(0)
    
    # Generate preview
    print("Generating preview...")
    preview = generate_preview(files, config)
    
    # Display preview
    output = format_preview_output(preview, show_details=not args.quiet)
    print(output)
    
    # Check if dry-run
    if args.dry_run:
        print("\n" + "=" * 80)
        print(" DRY RUN MODE - No files were modified ".center(80))
        print("=" * 80)
        print("\nTo apply these renames, run without --dry-run flag")
        sys.exit(0)
    
    # Apply renames (if not dry-run)
    if not args.yes:
        response = input("\nProceed with renaming? (yes/no): ").strip().lower()
        if response not in ['yes', 'y']:
            print("✗ Operation cancelled")
            sys.exit(0)
    
    print("\nApplying renames...")
    stats = apply_renames(files, config, logger, dry_run=False)
    
    # Display summary
    summary = format_summary_output(stats)
    print(summary)
    
    print("\n✓ Rename operation complete")
    print(f"✓ Log saved to: {config['options']['log_file']}")


def main():
    """Main entry point."""
    # Parse command-line arguments
    parser = argparse.ArgumentParser(
        description='Auto-Rename College Files - Organize your messy college files',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Interactive mode (default)
  python rename_files.py
  
  # Preview renames (dry-run)
  python rename_files.py --input-folder sample_files --dry-run
  
  # Apply renames with confirmation
  python rename_files.py --input-folder sample_files
  
  # Apply renames without confirmation
  python rename_files.py --input-folder sample_files --yes
  
  # Use custom config
  python rename_files.py --input-folder sample_files --config my_config.json
        """
    )
    
    parser.add_argument(
        '--input-folder',
        type=str,
        help='Folder containing files to rename'
    )
    
    parser.add_argument(
        '--dry-run',
        action='store_true',
        help='Preview renames without applying them'
    )
    
    parser.add_argument(
        '--yes', '-y',
        action='store_true',
        help='Skip confirmation prompt'
    )
    
    parser.add_argument(
        '--config',
        type=str,
        help='Path to config file (default: config.json)'
    )
    
    parser.add_argument(
        '--quiet', '-q',
        action='store_true',
        help='Minimal output (no detailed preview)'
    )
    
    args = parser.parse_args()
    
    # If input-folder is provided, run in CLI mode
    if args.input_folder:
        run_cli_mode(args)
    else:
        # Run in interactive mode
        app = AutoRenameApp()
        app.run()


if __name__ == "__main__":
    main()
