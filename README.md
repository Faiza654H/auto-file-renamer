# Auto-Rename College Files 📚

A Python-based CLI tool that automatically renames messy college assignment files, notes, and screenshots into a clean, standardized format.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.8+-green)
![License](https://img.shields.io/badge/license-MIT-orange)

---

## 🎯 The Problem

As a college student, you accumulate hundreds of files with messy names like:
- `Screenshot 2025-06-12 (3).png`
- `Assignment_final_copy(2).docx`
- `New doc (7).pdf`
- `Notes lecture 5 final FINAL.txt`

These disorganized filenames make it:
- ❌ Hard to find specific files
- ❌ Difficult to organize by subject
- ❌ Frustrating to maintain a clean file system
- ❌ Time-consuming to manually rename everything

## ✨ The Solution

**Auto-Rename College Files** automatically transforms your messy files into a clean, standardized format:

```
Screenshot 2025-06-12 (3).png       →  CS101_Screenshot_001.png
Assignment_final_copy(2).docx      →  MATH201_Assignment001.docx
Notes lecture 5 final.pdf          →  ENG102_Notes_Unit05.pdf
```

### Key Features

✅ **Smart Pattern Recognition** - Automatically detects assignments, notes, and screenshots  
✅ **Safe Preview Mode** - See changes before applying them  
✅ **Conflict Resolution** - Handles duplicate names automatically  
✅ **Comprehensive Logging** - Track all rename operations  
✅ **Configurable Patterns** - Customize for your needs  
✅ **Batch Processing** - Rename hundreds of files at once  
✅ **Error Recovery** - Continues even if some files fail  

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd AutoRename-College-Files
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python rename_files.py
   ```

---

## 📖 Usage Guide

### Basic Workflow

1. **Launch the application**
   ```bash
   python rename_files.py
   ```

2. **Select a folder to scan** (Option 1)
   - Enter the path to your messy files folder
   - The tool will scan and categorize all files

3. **Preview the renames** (Option 2)
   - See exactly how files will be renamed
   - Check for any conflicts or issues

4. **Apply the renames** (Option 3)
   - Confirm the operation
   - Files are renamed with full logging

### Menu Options

```
Main Menu:
  1. Select folder and scan files    - Choose a folder to process
  2. Preview renames                  - See proposed changes (safe, no modifications)
  3. Apply renames                    - Execute the rename operations
  4. View configuration               - Display current settings
  5. View recent log                  - Check rename history
  6. Exit                             - Close the application
```

---

## ⚙️ Configuration

The tool uses `config.json` for all settings. Customize it to match your courses and preferences.

### Configuration Structure

```json
{
  "subjects": ["CS101", "MATH201", "ENG102", "PHYS150"],
  "patterns": {
    "assignment": ["Assignment.*", ".*final.*", "HW\\d+.*"],
    "notes": ["Notes.*", ".*lecture.*", ".*class.*"],
    "screenshot": ["Screenshot \\d{4}-\\d{2}-\\d{2}.*"]
  },
  "formats": {
    "assignment": "{subject}_Assignment{number:03d}.{ext}",
    "notes": "{subject}_Notes_Unit{number:02d}.{ext}",
    "screenshot": "{subject}_Screenshot_{number:03d}.{ext}",
    "default": "{subject}_File_{number:03d}.{ext}"
  },
  "options": {
    "default_subject": "MISC",
    "start_number": 1,
    "log_file": "rename_log.txt",
    "max_log_size_mb": 10,
    "supported_extensions": [".txt", ".pdf", ".docx", ".png", ".jpg", ...]
  }
}
```

### Customization Examples

**Add a new subject:**
```json
"subjects": ["CS101", "MATH201", "BIO301"]
```

**Add custom patterns:**
```json
"patterns": {
  "assignment": ["Assignment.*", "HW.*", "Project.*"]
}
```

**Change naming format:**
```json
"formats": {
  "assignment": "{subject}_{number:02d}_Assignment.{ext}"
}
```

---

## 📊 Examples

### Before and After

#### Assignments
```
Before:  Assignment_final_copy(2).docx
After:   CS101_Assignment001.docx

Before:  HW3 final FINAL.pdf
After:   MATH201_Assignment003.pdf
```

#### Notes
```
Before:  Notes lecture 5 chapter 3.txt
After:   ENG102_Notes_Unit05.txt

Before:  class notes (1).docx
After:   PHYS150_Notes_Unit01.docx
```

#### Screenshots
```
Before:  Screenshot 2025-06-12 (3).png
After:   CS101_Screenshot_003.png

Before:  Screen Shot 2025-01-15.png
After:   MATH201_Screenshot_001.png
```

### Sample Preview Output

```
================================================================================
RENAME PREVIEW
================================================================================

Total files: 15
Will rename: 14
Will skip: 1
⚠ Conflicts detected: 2

Categories:
  assignment: 6
  notes: 5
  screenshot: 3
  default: 1

--------------------------------------------------------------------------------
Files:
--------------------------------------------------------------------------------
  1. ✓ Assignment_final_copy(2).docx
     → CS101_Assignment001.docx
       Category: assignment, Subject: CS101

  2. ⚠ Notes lecture 5.pdf
     → MATH201_Notes_Unit05.pdf [CONFLICT - file exists]
       Category: notes, Subject: MATH201

  3. ✓ Screenshot 2025-06-12 (3).png
     → CS101_Screenshot_003.png
       Category: screenshot, Subject: CS101
...
================================================================================
```

---

## 🔍 How It Works

### Architecture

The tool follows a modular pipeline architecture:

```
User Input → Scanner → Parser → Preview/Apply → Renamer → Logger
```

1. **Scanner** - Validates folder and discovers files
2. **Parser** - Analyzes filenames using regex patterns
3. **Preview** - Generates rename proposals (non-destructive)
4. **Renamer** - Executes atomic rename operations
5. **Logger** - Records all operations for audit trail

### Pattern Matching

The tool uses regex patterns to categorize files:

- **Assignments**: Matches "Assignment", "final", "copy", "HW", etc.
- **Notes**: Matches "Notes", "lecture", "class", "chapter", etc.
- **Screenshots**: Matches "Screenshot YYYY-MM-DD", "Screen Shot", etc.
- **Default**: Fallback for unmatched files

### Safety Features

- ✅ **Preview Mode** - See all changes before applying
- ✅ **Conflict Detection** - Identifies existing files
- ✅ **Automatic Resolution** - Appends numeric suffixes (file_001, file_002)
- ✅ **Atomic Operations** - Each rename succeeds or fails completely
- ✅ **Error Isolation** - One failure doesn't stop the batch
- ✅ **Comprehensive Logging** - Full audit trail of all operations

---

## 📝 Logging

All operations are logged to `rename_log.txt` (configurable).

### Log Format

```
[2025-12-07 14:30:22] SESSION START: Processing folder "C:\College\Files"
[2025-12-07 14:30:22] INFO: Scanned folder: C:\College\Files
[2025-12-07 14:30:22] INFO: Found 45 supported files, 3 unsupported files skipped
[2025-12-07 14:30:23] RENAME: "Assignment_final.docx" -> "CS101_Assignment001.docx" [SUCCESS]
[2025-12-07 14:30:23] RENAME: "Notes lecture 5.pdf" -> "MATH201_Notes_Unit05.pdf" [SUCCESS]
[2025-12-07 14:30:24] ERROR: "locked_file.docx" - Permission denied - file may be locked
[2025-12-07 14:30:25] SUMMARY: 43 successful, 1 failed, 1 skipped (Total: 45)
[2025-12-07 14:30:25] SESSION END
```

### Log Rotation

Logs automatically rotate when they exceed the configured size (default: 10 MB).

---

## 🛠️ Troubleshooting

### Common Issues

**Problem: "Folder does not exist"**
- Solution: Check the folder path is correct and accessible

**Problem: "No supported files found"**
- Solution: Check `supported_extensions` in config.json includes your file types

**Problem: "Permission denied"**
- Solution: Ensure files aren't open in other programs and you have write permissions

**Problem: "Config file has invalid JSON"**
- Solution: Validate your config.json syntax using a JSON validator

**Problem: Files not matching patterns**
- Solution: Add custom patterns to config.json or use the default category

---

## 🎓 How Kiro Accelerated Development

This project was built using **Kiro AI**, which dramatically accelerated the development process:

### Spec-Driven Development
- ✅ Generated comprehensive requirements with EARS patterns
- ✅ Created detailed design with 22 correctness properties
- ✅ Produced actionable implementation tasks

### Code Generation
- ✅ Implemented all modules with proper error handling
- ✅ Created modular, maintainable architecture
- ✅ Added comprehensive inline documentation

### Quality Assurance
- ✅ Designed property-based testing strategy
- ✅ Identified edge cases and error conditions
- ✅ Ensured safety through preview and logging

**Development Time**: What would typically take days was completed in hours with Kiro's assistance.

---

## 🔮 Future Improvements

Potential enhancements for future versions:

- [ ] **GUI Interface** - Tkinter-based graphical interface
- [ ] **Undo Functionality** - Restore original filenames
- [ ] **Batch Folders** - Process multiple folders at once
- [ ] **Cloud Integration** - Support for Google Drive, Dropbox
- [ ] **Smart Subject Detection** - ML-based subject identification
- [ ] **Custom Templates** - User-defined format templates via CLI
- [ ] **Dry-Run Mode** - Detailed analysis without changes
- [ ] **Export Reports** - CSV/PDF reports of operations

---

## 📂 Project Structure

```
AutoRename-College-Files/
├── rename_files.py          # Main entry point and CLI
├── config.json              # User configuration
├── requirements.txt         # Python dependencies
├── README.md               # This file
│
├── utils/                   # Utility modules
│   ├── __init__.py
│   ├── config.py           # Configuration management
│   ├── parser.py           # Pattern matching logic
│   ├── renamer.py          # File renaming operations
│   ├── logger.py           # Logging functionality
│   ├── scanner.py          # Folder scanning
│   ├── preview.py          # Preview generation
│   └── apply.py            # Rename execution
│
├── tests/                   # Test suite
│   ├── __init__.py
│   ├── test_parser.py
│   ├── test_renamer.py
│   ├── test_logger.py
│   └── test_properties.py
│
├── sample_files/            # Example files for testing
│
└── .kiro/                   # Kiro spec files
    ├── specs/
    │   └── auto-rename-college-files/
    │       ├── requirements.md
    │       ├── design.md
    │       └── tasks.md
    └── metadata.json
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

---

## 📄 License

This project is licensed under the MIT License.

---

## 🙏 Acknowledgments

- Built with **Kiro AI** - Accelerating development through spec-driven workflows
- Inspired by the need for better file organization in academic settings
- Thanks to all college students dealing with messy file names!

---

## 📧 Support

If you encounter issues or have questions:
1. Check the Troubleshooting section above
2. Review the log file for error details
3. Ensure your config.json is valid
4. Open an issue on the project repository

---

**Happy Organizing! 🎉**
