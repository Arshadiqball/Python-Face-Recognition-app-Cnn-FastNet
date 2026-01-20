# Quick Fix for Python 3.14 Compatibility Issue

## Problem
TensorFlow doesn't support Python 3.14 yet. You're getting:
```
ERROR: Could not find a version that satisfies the requirement tensorflow>=2.13.0
```

## Solution: Use Python 3.11 or 3.12

### Option 1: Install Python 3.11 (Recommended)

```bash
# Install Python 3.11 via Homebrew
brew install python@3.11

# Remove old venv
rm -rf venv path/to/venv

# Create new venv with Python 3.11
python3.11 -m venv venv

# Activate it
source venv/bin/activate

# Upgrade pip and build tools
pip install --upgrade pip setuptools wheel

# Install dependencies
pip install -r requirements.txt
```

### Option 2: Use pyenv to manage Python versions

```bash
# Install pyenv (if not installed)
brew install pyenv

# Install Python 3.11
pyenv install 3.11.9

# Set local Python version
pyenv local 3.11.9

# Create venv
python -m venv venv
source venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

### Option 3: Try alternative packages (Limited functionality)

If you must use Python 3.14, you can try:

```bash
# This may not work fully, but worth trying
pip install -r requirements-py314.txt
```

**Note**: This may have limited functionality as TensorFlow doesn't officially support Python 3.14.

## Verify Installation

After setup, verify TensorFlow works:

```bash
python -c "import tensorflow as tf; print(tf.__version__)"
```

You should see a TensorFlow version number (e.g., `2.15.0`).

## Why Python 3.11/3.12?

- ✅ Full TensorFlow support
- ✅ All ML libraries work correctly
- ✅ Better stability and compatibility
- ✅ Widely used in production

Python 3.14 is very new (released late 2024) and the ML ecosystem hasn't caught up yet.

