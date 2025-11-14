#!/bin/bash
# Setup script for Simple Audio Synthesis Service

echo "🎤 Simple Audio Synthesis Service - Setup"
echo "=========================================="
echo ""

# Check Python version
echo "📋 Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ Error: Python 3 not found. Please install Python 3.11 or higher."
    exit 1
fi

# Create virtual environment
echo ""
echo "🔧 Creating virtual environment..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "❌ Error: Failed to create virtual environment."
    exit 1
fi

# Activate virtual environment
echo "✅ Virtual environment created."
echo ""
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo ""
echo "📦 Installing dependencies..."
pip install --upgrade pip
pip install -e .

if [ $? -ne 0 ]; then
    echo "❌ Error: Failed to install dependencies."
    exit 1
fi

# Create config file if it doesn't exist
echo ""
if [ ! -f "config.ini" ]; then
    echo "📝 Creating config.ini from example..."
    cp config.ini.example config.ini
    echo "⚠️  Please edit config.ini and add your credentials!"
else
    echo "ℹ️  config.ini already exists, skipping..."
fi

echo ""
echo "✅ Setup complete!"
echo ""
echo "📖 Next steps:"
echo "   1. Edit config.ini and add your Audiogram credentials"
echo "   2. Activate the virtual environment:"
echo "      source venv/bin/activate"
echo "   3. Run a test synthesis:"
echo "      python synthesize.py 'Привет!' test.wav --voice gandzhaev --config config.ini"
echo ""
echo "📚 For more information, see README.md"
echo ""



