# Quick Start Guide

Get started with Auto-Rename College Files in 5 minutes!

## Step 1: Install Python

Make sure you have Python 3.8 or higher installed:

```bash
python --version
```

If not installed, download from [python.org](https://www.python.org/downloads/)

## Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs the Hypothesis library for property-based testing (optional for basic usage).

## Step 3: Run the Tool

```bash
python rename_files.py
```

You'll see the main menu:

```
================================================================================
======================== AUTO-RENAME COLLEGE FILES =========================
================================================================================

Main Menu:
  1. Select folder and scan files
  2. Preview renames
  3. Apply renames
  4. View configuration
  5. View recent log
  6. Exit
```

## Step 4: Try with Sample Files

1. **Select option 1** - Select folder and scan files
2. **Enter path**: `sample_files` (or `./sample_files`)
3. **View the scan results** - See how many files were found

## Step 5: Preview the Changes

1. **Select option 2** - Preview renames
2. **Review the output** - See old names → new names
3. **Check for conflicts** - Any warnings will be shown

## Step 6: Apply the Renames

1. **Select option 3** - Apply renames
2. **Confirm**: Type `yes` when prompted
3. **View the summary** - See successful/failed operations

## Step 7: Check the Log

1. **Select option 5** - View recent log
2. **Review operations** - See detailed history

---

## Common Use Cases

### Rename Assignment Files

**Before:**
```
Assignment_final_copy(2).docx
HW3 final FINAL.pdf
Project (1).txt
```

**After:**
```
CS101_Assignment002.docx
MATH201_Assignment003.pdf
ENG102_Assignment001.txt
```

### Rename Notes

**Before:**
```
Notes lecture 5 chapter 3.txt
class notes (1).docx
Chapter 7 notes final.pdf
```

**After:**
```
CS101_Notes_Unit05.txt
MATH201_Notes_Unit01.docx
ENG102_Notes_Unit07.pdf
```

### Rename Screenshots

**Before:**
```
Screenshot 2025-06-12 (3).png
Screen Shot 2025-01-15.png
Capture_001.png
```

**After:**
```
CS101_Screenshot_003.png
MATH201_Screenshot_015.png
ENG102_Screenshot_001.png
```

---

## Customization

### Add Your Subjects

Edit `config.json`:

```json
{
  "subjects": [
    "CS101",
    "MATH201",
    "ENG102",
    "YOUR_SUBJECT_HERE"
  ]
}
```

### Add Custom Patterns

```json
{
  "patterns": {
    "assignment": [
      "Assignment.*",
      "HW.*",
      "YOUR_PATTERN_HERE"
    ]
  }
}
```

### Change Output Format

```json
{
  "formats": {
    "assignment": "{subject}_{number:03d}_Assignment.{ext}"
  }
}
```

---

## Tips for Best Results

1. **Include subject codes in filenames** - The tool detects subjects like "CS101", "MATH201"
2. **Use preview first** - Always check before applying
3. **Backup important files** - Though the tool is safe, backups are good practice
4. **Check the log** - Review `rename_log.txt` for detailed history
5. **Customize patterns** - Adjust `config.json` to match your naming style

---

## Troubleshooting

**Files not being renamed?**
- Check if file extensions are in `supported_extensions` in config.json
- Verify files aren't open in other programs

**Wrong subject detected?**
- Add subject codes to filenames: "CS101 Assignment 1.txt"
- Or edit the renamed files' subject in config.json

**Conflicts detected?**
- The tool automatically resolves by adding `_001`, `_002` suffixes
- Or manually rename conflicting files first

---

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore the [sample_files](sample_files/) directory
- Customize [config.json](config.json) for your needs
- Check the `.kiro/specs/` folder for design documentation

---

**Happy organizing! 🎉**
