#!/bin/bash

# User Service Setup Script
# This script sets up the development environment for the User Service

echo "🚀 Setting up User Service development environment..."

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "⬆️ Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "📚 Installing dependencies..."
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Run tests to verify setup
echo "🧪 Running tests to verify setup..."
if pytest tests/ -v; then
    echo "✅ Setup completed successfully!"
    echo ""
    echo "🎯 Next steps:"
    echo "   1. Activate the virtual environment: source venv/bin/activate"
    echo "   2. Run the service: python app/main.py"
    echo "   3. Run tests: make test"
    echo ""
    echo "📖 For more information, see README.md"
else
    echo "❌ Tests failed. Please check the error messages above."
    exit 1
fi