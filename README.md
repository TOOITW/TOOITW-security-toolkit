# 🔒 Security Toolkit

A simple, reusable security scanning toolkit for Python projects.

## Features

- 🔍 **SAST** - Static Application Security Testing with Bandit
- 📦 **SCA** - Software Composition Analysis with Safety and pip-audit  
- 📊 **Reports** - JSON reports for all scans
- 🚀 **Easy to use** - Simple CLI interface

## Installation

### From source (development)

```bash
# Clone or download this package
cd security-toolkit

# Install in editable mode
pip install -e .
```

### From PyPI (when published)

```bash
pip install security-toolkit
```

## Usage

### Scan current directory

```bash
security-scan run
```

### Scan specific project

```bash
security-scan run /path/to/your/project
```

### In Python code

```python
from security_toolkit import scan_project

# Scan a project
results = scan_project("/path/to/project")

# Check results
print(f"High issues: {results['bandit']['high']}")
print(f"Vulnerabilities: {results['safety']['vulnerabilities']}")
```

## Reports

After scanning, reports are saved to `security-reports/`:

- `bandit-report.json` - Code security issues
- `safety-report.json` - Dependency vulnerabilities
- `pip-audit-report.json` - Package audit results

## Requirements

- Python 3.8+
- pip

## Dependencies

Automatically installed:
- bandit
- safety
- pip-audit

## Development

```bash
# Install in editable mode with dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Build package
python -m build
```

## License

MIT License - See LICENSE file for details

## Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## Author

Created by [Your Name]

## Changelog

### 0.1.0 (2026-01-29)
- Initial release
- Basic scanning functionality
- CLI interface
