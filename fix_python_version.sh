#!/bin/bash
# Fix setup by using Python 3.11 instead of 3.14

echo "🔧 Fixing Python version compatibility..."
echo ""

# Check if Python 3.11 is available
if ! command -v python3.11 &> /dev/null; then
    echo "❌ Python 3.11 not found. Installing via Homebrew..."
    brew install python@3.11
fi

echo "✅ Python 3.11 found: $(python3.11 --version)"
echo ""

# Remove old venvs
echo "🧹 Cleaning up old virtual environments..."
rm -rf venv path/to/venv
echo ""

# Create new venv with Python 3.11
echo "📦 Creating virtual environment with Python 3.11..."
python3.11 -m venv venv

# Activate venv
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip and build tools
echo "⬆️  Upgrading pip, setuptools, and wheel..."
pip install --upgrade pip setuptools wheel

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "To activate the virtual environment in the future, run:"
echo "  source venv/bin/activate"
echo ""
echo "To verify TensorFlow installation:"
echo "  python -c 'import tensorflow as tf; print(tf.__version__)'"
echo ""

