# CLI Usage Guide - Auto-Rename College Files

## ✅ Command-Line Interface Added!

The application now supports **both interactive menu mode and command-line arguments**.

---

## 🚀 Usage Modes

### Mode 1: Interactive Menu (Default)
```bash
python rename_files.py
```

This launches the interactive menu where you can:
- Select folders
- Preview renames
- Apply renames
- View configuration
- View logs

### Mode 2: Command-Line Arguments (New!)
```bash
python rename_files.py --input-folder <folder> [options]
```

This runs in non-interactive mode with command-line arguments.

---

## 📝 Command-Line Options

### Required Arguments

**`--input-folder <path>`**
- Specifies the folder containing files to rename
- Example: `--input-folder sample_files`
- Example: `--input-folder "C:\My Documents\College"`

### Optional Arguments

**`--dry-run`**
- Preview renames without applying them
- Shows what would happen without modifying files
- Perfect for testing before actual rename
- Example: `--dry-run`

**`--yes` or `-y`**
- Skip confirmation prompt
- Automatically proceed with renaming
- Useful for automation/scripts
- Example: `--yes` or `-y`

**`--config <path>`**
- Use a custom configuration file
- Default: `config.json`
- Example: `--config my_custom_config.json`

**`--quiet` or `-q`**
- Minimal output (no detailed preview)
- Shows only summary information
- Example: `--quiet` or `-q`

**`--help` or `-h`**
- Show help message with all options
- Example: `--help`

---

## 💡 Usage Examples

### Example 1: Preview Renames (Dry Run)
```bash
python rename_files.py --input-folder sample_files --dry-run
```

**Output:**
```
================================================================================
                    AUTO-RENAME COLLEGE FILES - CLI MODE
================================================================================

✓ Configuration loaded successfully

Scanning folder: sample_files
✓ Found 8 files

Generating preview...

================================================================================
RENAME PREVIEW
================================================================================

Total files: 8
Will rename: 8
Will skip: 0

Categories:
  assignment: 3
  notes: 2
  screenshot: 2
  default: 1

Files:
  1. ✓ Assignment_final_copy(2).txt
     → MISC_Assignment002.txt
     Category: assignment, Subject: MISC

  2. ✓ HW3 final FINAL.txt
     → MISC_Assignment003.txt
     Category: assignment, Subject: MISC

  [... more files ...]

================================================================================
                  DRY RUN MODE - No files were modified
================================================================================

To apply these renames, run without --dry-run flag
```

### Example 2: Apply Renames with Confirmation
```bash
python rename_files.py --input-folder sample_files
```

**Output:**
```
================================================================================
                    AUTO-RENAME COLLEGE FILES - CLI MODE
================================================================================

✓ Configuration loaded successfully

Scanning folder: sample_files
✓ Found 8 files

Generating preview...

[... preview output ...]

Proceed with renaming? (yes/no): yes

Applying renames...

================================================================================
RENAME SUMMARY
================================================================================
✓ Successful: 8
✗ Failed: 0
⊘ Skipped: 0
Total: 8
================================================================================

✓ Rename operation complete
✓ Log saved to: rename_log.txt
```

### Example 3: Apply Renames Without Confirmation
```bash
python rename_files.py --input-folder sample_files --yes
```

Skips the confirmation prompt and applies renames immediately.

### Example 4: Quiet Mode (Minimal Output)
```bash
python rename_files.py --input-folder sample_files --dry-run --quiet
```

Shows only summary information without detailed file listings.

### Example 5: Custom Configuration
```bash
python rename_files.py --input-folder sample_files --config my_config.json --dry-run
```

Uses a custom configuration file instead of the default `config.json`.

### Example 6: Full Automation
```bash
python rename_files.py --input-folder sample_files --yes --quiet
```

Applies renames automatically with minimal output (perfect for scripts).

---

## 🔄 Workflow Examples

### Safe Workflow (Recommended)
```bash
# Step 1: Preview first (dry-run)
python rename_files.py --input-folder my_files --dry-run

# Step 2: Review the output

# Step 3: Apply if satisfied
python rename_files.py --input-folder my_files
```

### Quick Workflow
```bash
# Preview and apply in one go (with confirmation)
python rename_files.py --input-folder my_files
```

### Automated Workflow
```bash
# For scripts/automation (no prompts)
python rename_files.py --input-folder my_files --yes --quiet
```

---

## 📊 Command Comparison

| Feature | Interactive Mode | CLI Mode |
|---------|-----------------|----------|
| Launch | `python rename_files.py` | `python rename_files.py --input-folder <path>` |
| Folder Selection | Menu option | `--input-folder` argument |
| Preview | Menu option | Automatic (or `--dry-run`) |
| Apply | Menu option | Automatic (or skip with `--dry-run`) |
| Confirmation | Always asks | Optional (`--yes` to skip) |
| Multiple Folders | Sequential | Run command multiple times |
| View Config | Menu option | Not available in CLI mode |
| View Logs | Menu option | Not available in CLI mode |

---

## 🎯 When to Use Each Mode

### Use Interactive Mode When:
- ✅ You want to explore options
- ✅ You're processing multiple folders
- ✅ You want to view configuration
- ✅ You want to check logs
- ✅ You prefer a guided experience

### Use CLI Mode When:
- ✅ You know exactly what folder to process
- ✅ You want to automate the process
- ✅ You're writing scripts
- ✅ You want quick one-off operations
- ✅ You prefer command-line workflows

---

## 🔧 Integration Examples

### Bash Script
```bash
#!/bin/bash
# Rename all folders in a directory

for folder in */; do
    echo "Processing $folder..."
    python rename_files.py --input-folder "$folder" --yes --quiet
done
```

### PowerShell Script
```powershell
# Rename all folders in a directory

Get-ChildItem -Directory | ForEach-Object {
    Write-Host "Processing $($_.Name)..."
    python rename_files.py --input-folder $_.FullName --yes --quiet
}
```

### Python Script
```python
import subprocess
import os

folders = ['folder1', 'folder2', 'folder3']

for folder in folders:
    print(f"Processing {folder}...")
    subprocess.run([
        'python', 'rename_files.py',
        '--input-folder', folder,
        '--yes', '--quiet'
    ])
```

---

## ⚠️ Important Notes

### Safety Features
- ✅ **Dry-run mode** - Always test first with `--dry-run`
- ✅ **Confirmation prompt** - Default behavior asks for confirmation
- ✅ **Conflict detection** - Automatically resolves filename conflicts
- ✅ **Comprehensive logging** - All operations logged to `rename_log.txt`
- ✅ **Error isolation** - One failure doesn't stop the batch

### Best Practices
1. **Always preview first** - Use `--dry-run` before applying
2. **Backup important files** - Though the tool is safe, backups are good practice
3. **Check the logs** - Review `rename_log.txt` after operations
4. **Test with samples** - Try with `sample_files` folder first
5. **Customize config** - Edit `config.json` for your subjects and patterns

---

## 🆘 Troubleshooting

### Error: "Folder does not exist"
```bash
# Check the path is correct
python rename_files.py --input-folder "C:\Correct\Path"
```

### Error: "No files found"
```bash
# Check supported extensions in config.json
# Or check if folder is empty
```

### Want to see help?
```bash
python rename_files.py --help
```

---

## 📚 Additional Resources

- **Complete Documentation**: `README.md`
- **Quick Start**: `QUICKSTART.md`
- **Usage Examples**: `USAGE_EXAMPLES.md`
- **Test Documentation**: `TEST_SUMMARY.md`
- **Getting Started**: `GETTING_STARTED.txt`

---

## ✅ Summary

The application now supports **flexible usage**:

- 🖱️ **Interactive Mode** - User-friendly menu interface
- ⌨️ **CLI Mode** - Command-line arguments for automation
- 🔍 **Dry-Run** - Safe preview before applying
- ⚡ **Automation** - Perfect for scripts and batch processing
- 📝 **Logging** - Comprehensive audit trail

**Choose the mode that fits your workflow!**

---

**Example Command (Your Request):**
```bash
python rename_files.py --input-folder sample_files --dry-run
```

This will preview all renames in the `sample_files` folder without modifying any files.

---

**Ready to organize your college files! 🎉**
