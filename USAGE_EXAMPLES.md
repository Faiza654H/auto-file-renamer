# Usage Examples

Detailed examples of using Auto-Rename College Files in various scenarios.

---

## Example 1: Basic Assignment Renaming

### Scenario
You have a folder with messy assignment files from different courses.

### Input Files
```
C:\College\Assignments\
├── Assignment_final_copy(2).docx
├── CS101 HW3 final FINAL.pdf
├── MATH201_assignment_1.txt
├── Project (1).pptx
└── homework 5 copy.docx
```

### Steps

1. **Launch the tool**
   ```bash
   python rename_files.py
   ```

2. **Select folder** (Option 1)
   ```
   Enter folder path: C:\College\Assignments
   ```

3. **Preview** (Option 2)
   ```
   ================================================================================
   RENAME PREVIEW
   ================================================================================
   
   Total files: 5
   Will rename: 5
   Will skip: 0
   
   Categories:
     assignment: 5
   
   Files:
   1. ✓ Assignment_final_copy(2).docx
      → MISC_Assignment002.docx
      Category: assignment, Subject: MISC
   
   2. ✓ CS101 HW3 final FINAL.pdf
      → CS101_Assignment003.pdf
      Category: assignment, Subject: CS101
   
   3. ✓ MATH201_assignment_1.txt
      → MATH201_Assignment001.txt
      Category: assignment, Subject: MATH201
   
   4. ✓ Project (1).pptx
      → MISC_Assignment001.pptx
      Category: assignment, Subject: MISC
   
   5. ✓ homework 5 copy.docx
      → MISC_Assignment005.docx
      Category: assignment, Subject: MISC
   ```

4. **Apply** (Option 3)
   ```
   Are you sure you want to proceed? (yes/no): yes
   
   ✓ Successful: 5
   ✗ Failed: 0
   ⊘ Skipped: 0
   ```

### Result
```
C:\College\Assignments\
├── CS101_Assignment003.pdf
├── MATH201_Assignment001.txt
├── MISC_Assignment001.pptx
├── MISC_Assignment002.docx
└── MISC_Assignment005.docx
```

---

## Example 2: Notes Organization

### Scenario
Organize lecture notes from multiple courses.

### Input Files
```
C:\College\Notes\
├── CS101 Notes lecture 5 chapter 3.txt
├── MATH201 class notes (1).docx
├── Chapter 7 notes final.pdf
├── ENG102 lecture_10_notes.txt
└── physics notes unit 2.txt
```

### Configuration
First, ensure your subjects are in `config.json`:
```json
{
  "subjects": ["CS101", "MATH201", "ENG102", "PHYS150"]
}
```

### Preview Output
```
Files:
1. ✓ CS101 Notes lecture 5 chapter 3.txt
   → CS101_Notes_Unit05.txt

2. ✓ MATH201 class notes (1).docx
   → MATH201_Notes_Unit01.docx

3. ✓ Chapter 7 notes final.pdf
   → MISC_Notes_Unit07.pdf

4. ✓ ENG102 lecture_10_notes.txt
   → ENG102_Notes_Unit10.txt

5. ✓ physics notes unit 2.txt
   → MISC_Notes_Unit02.txt
```

### Result
All notes are now organized with consistent naming!

---

## Example 3: Screenshot Cleanup

### Scenario
Clean up hundreds of screenshots with messy default names.

### Input Files
```
C:\Screenshots\
├── Screenshot 2025-06-12 (1).png
├── Screenshot 2025-06-12 (2).png
├── Screenshot 2025-06-12 (3).png
├── Screen Shot 2025-01-15.png
├── Capture_001.png
└── ... (100+ more files)
```

### Steps

1. **Scan folder**
   ```
   Found 105 files
   
   Categories:
     screenshot: 105
   
   Extensions:
     .png: 105
   ```

2. **Preview** (showing first few)
   ```
   1. ✓ Screenshot 2025-06-12 (1).png
      → MISC_Screenshot_001.png
   
   2. ✓ Screenshot 2025-06-12 (2).png
      → MISC_Screenshot_002.png
   
   3. ✓ Screenshot 2025-06-12 (3).png
      → MISC_Screenshot_003.png
   
   ... (102 more files)
   ```

3. **Apply**
   ```
   ✓ Successful: 105
   ✗ Failed: 0
   ⊘ Skipped: 0
   ```

### Result
All screenshots renamed with sequential numbering!

---

## Example 4: Handling Conflicts

### Scenario
Some target filenames already exist.

### Input Files
```
C:\College\Files\
├── Assignment_final.docx
├── CS101_Assignment001.docx  (already exists!)
└── homework 2.txt
```

### Preview Output
```
Files:
1. ⚠ Assignment_final.docx
   → CS101_Assignment001.docx [CONFLICT - file exists]

2. ⊘ CS101_Assignment001.docx
   → CS101_Assignment001.docx [SKIP - identical]

3. ✓ homework 2.txt
   → MISC_Assignment002.txt
```

### After Apply
```
C:\College\Files\
├── CS101_Assignment001.docx      (original, unchanged)
├── CS101_Assignment001_001.docx  (renamed with suffix)
└── MISC_Assignment002.txt
```

The tool automatically resolves conflicts by adding `_001`, `_002` suffixes!

---

## Example 5: Custom Patterns

### Scenario
You have custom file naming conventions.

### Custom Config
Edit `config.json`:
```json
{
  "subjects": ["CS101", "MATH201", "BIO301"],
  "patterns": {
    "assignment": [
      "Assignment.*",
      "HW.*",
      "Project.*",
      "Lab.*"
    ],
    "notes": [
      "Notes.*",
      ".*lecture.*",
      ".*summary.*"
    ]
  },
  "formats": {
    "assignment": "{subject}_{number:02d}_Assignment.{ext}",
    "notes": "{subject}_{number:02d}_Notes.{ext}"
  }
}
```

### Input Files
```
├── Lab 3 report.docx
├── BIO301 summary chapter 5.txt
└── Project proposal.pdf
```

### Result
```
├── MISC_03_Assignment.docx
├── BIO301_05_Notes.txt
└── MISC_01_Assignment.pdf
```

---

## Example 6: Mixed File Types

### Scenario
A folder with assignments, notes, and screenshots mixed together.

### Input Files
```
C:\College\Mixed\
├── Assignment_final.docx
├── Notes lecture 3.txt
├── Screenshot 2025-06-12.png
├── HW2.pdf
├── class notes.docx
└── Screen Shot 2025-01-15.png
```

### Preview Output
```
Total files: 6

Categories:
  assignment: 2
  notes: 2
  screenshot: 2

Files:
1. ✓ Assignment_final.docx → MISC_Assignment001.docx
2. ✓ Notes lecture 3.txt → MISC_Notes_Unit03.txt
3. ✓ Screenshot 2025-06-12.png → MISC_Screenshot_012.png
4. ✓ HW2.pdf → MISC_Assignment002.pdf
5. ✓ class notes.docx → MISC_Notes_Unit01.docx
6. ✓ Screen Shot 2025-01-15.png → MISC_Screenshot_015.png
```

### Result
All files categorized and renamed appropriately!

---

## Example 7: Viewing Logs

### Scenario
Check what operations were performed.

### Steps

1. **Select option 5** - View recent log

### Output
```
================================================================================
RECENT LOG
================================================================================

Showing last 30 log entries:

[2025-12-07 14:30:22] SESSION START: Processing folder "C:\College\Files"
[2025-12-07 14:30:22] INFO: Scanned folder: C:\College\Files
[2025-12-07 14:30:22] INFO: Found 15 supported files, 2 unsupported files skipped
[2025-12-07 14:30:23] RENAME: "Assignment_final.docx" -> "CS101_Assignment001.docx" [SUCCESS]
[2025-12-07 14:30:23] RENAME: "Notes lecture 5.pdf" -> "MATH201_Notes_Unit05.pdf" [SUCCESS]
[2025-12-07 14:30:24] ERROR: "locked_file.docx" - Permission denied - file may be locked
[2025-12-07 14:30:25] RENAME: "Screenshot 2025-06-12.png" -> "CS101_Screenshot_012.png" [SUCCESS]
[2025-12-07 14:30:26] SUMMARY: 13 successful, 1 failed, 1 skipped (Total: 15)
[2025-12-07 14:30:26] SESSION END
```

---

## Example 8: Error Handling

### Scenario
Some files are locked or have permission issues.

### Input Files
```
C:\College\Files\
├── Assignment_final.docx
├── locked_file.docx  (opened in Word)
└── homework 2.txt
```

### Apply Output
```
Applying renames...

✓ Successful: 2
✗ Failed: 1
⊘ Skipped: 0

Failed files:
  ✗ locked_file.docx
    Reason: Permission denied - file may be locked or in use
```

The tool continues processing other files even when some fail!

---

## Tips for Best Results

### 1. Include Subject Codes
```
Good: "CS101 Assignment 1.txt"
Bad:  "Assignment 1.txt"
```

### 2. Use Preview First
Always preview before applying to verify results.

### 3. Backup Important Files
Though the tool is safe, backups are good practice.

### 4. Customize Patterns
Adjust `config.json` to match your naming conventions.

### 5. Check Logs
Review `rename_log.txt` for detailed operation history.

### 6. Handle Conflicts
The tool auto-resolves conflicts, but you can manually rename first if preferred.

---

## Advanced Usage

### Batch Processing Multiple Folders

Process each folder separately:
```bash
python rename_files.py
# Select folder 1, preview, apply
# Select folder 2, preview, apply
# etc.
```

### Custom Subject Detection

Add subject codes to filenames:
```
CS101_Assignment_final.docx  → CS101_Assignment001.docx
MATH201_notes.txt            → MATH201_Notes_Unit01.txt
```

### Format Customization

Change number padding:
```json
"formats": {
  "assignment": "{subject}_Assignment{number:05d}.{ext}"
}
```
Result: `CS101_Assignment00001.docx`

---

## Common Patterns

### Pattern: All Assignments
```
Assignment.*
.*final.*
.*_copy.*
HW\d+.*
homework.*
Project.*
Lab.*
```

### Pattern: All Notes
```
Notes.*
.*lecture.*
.*class.*
.*chapter.*
.*unit.*
.*summary.*
```

### Pattern: All Screenshots
```
Screenshot \d{4}-\d{2}-\d{2}.*
Screen Shot.*
Capture.*
```

---

**Need more help? Check [README.md](README.md) or [QUICKSTART.md](QUICKSTART.md)**
