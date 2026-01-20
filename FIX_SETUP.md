# Fixing Setup Issues

## Problem
You created a virtual environment at `path/to/venv` (literal path) instead of `venv`. Also, Python 3.14 may have compatibility issues with some packages.

## Solution

### Option 1: Use the setup script (Recommended)
```bash
./setup.sh
```

### Option 2: Manual setup

1. **Remove the incorrect venv** (if it exists):
```bash
rm -rf path/to/venv
```

2. **Create a new virtual environment** with the correct name:
```bash
python3 -m venv venv
```

3. **Activate it**:
```bash
source venv/bin/activate
```

4. **Upgrade pip and build tools** (important for Python 3.14):
```bash
pip install --upgrade pip setuptools wheel
```

5. **Install dependencies**:
```bash
pip install -r requirements.txt
```

### Option 3: Use Python 3.10-3.12 (More compatible)

If you continue to have issues with Python 3.14, consider using Python 3.10, 3.11, or 3.12:

```bash
# Install Python 3.11 via Homebrew (if needed)
brew install python@3.11

# Create venv with specific Python version
python3.11 -m venv venv
source venv/bin/activate
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

## After Setup

Once setup is complete, you can start the servers:

**Terminal 1 - Backend:**
```bash
source venv/bin/activate
cd backend
python main.py
```

**Terminal 2 - Frontend:**
```bash
source venv/bin/activate
cd frontend
streamlit run app.py
```

