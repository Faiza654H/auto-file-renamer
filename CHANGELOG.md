# Changelog

All notable changes to Auto-Rename College Files will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2025-12-07

### Added
- Initial release of Auto-Rename College Files
- CLI menu interface for easy interaction
- Folder scanning with file validation
- Pattern-based file categorization (assignments, notes, screenshots)
- Preview mode for safe rename verification
- Batch rename operations with error handling
- Conflict detection and automatic resolution
- Comprehensive logging system with rotation
- Configurable patterns and formats via JSON
- Support for multiple file extensions
- Unicode filename handling
- Sample files for testing
- Complete documentation (README, QUICKSTART)
- Spec-driven development artifacts (.kiro/specs/)

### Features
- **Smart Pattern Recognition**: Automatically detects file types
- **Safe Preview Mode**: See changes before applying
- **Conflict Resolution**: Handles duplicate names with numeric suffixes
- **Error Recovery**: Continues processing even if some files fail
- **Comprehensive Logging**: Full audit trail of all operations
- **Configurable**: Customize subjects, patterns, and formats
- **Batch Processing**: Rename hundreds of files at once

### Technical
- Modular architecture with clear separation of concerns
- Python 3.8+ compatibility
- Property-based testing support with Hypothesis
- Atomic file operations for safety
- Log rotation to manage file size
- Extensive error handling and validation

### Documentation
- Complete README with usage examples
- Quick start guide for new users
- Sample files demonstrating functionality
- Inline code documentation
- Configuration guide
- Troubleshooting section

### Built With
- Python standard library (os, re, json, pathlib, datetime)
- Hypothesis for property-based testing
- Kiro AI for spec-driven development

---

## [Unreleased]

### Planned Features
- GUI interface using tkinter
- Undo functionality to restore original names
- Batch processing of multiple folders
- Cloud storage integration (Google Drive, Dropbox)
- ML-based subject detection
- Custom format templates via CLI
- Export reports to CSV/PDF
- Dry-run mode with detailed analysis

---

## Version History

- **1.0.0** (2025-12-07) - Initial release

---

## Contributing

See [README.md](README.md) for contribution guidelines.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
