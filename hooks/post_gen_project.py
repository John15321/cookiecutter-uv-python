#!/usr/bin/env python3
"""Post-generation hook for UV-based Python project."""

import subprocess
import sys

def run_command(command, description):
    """Run a command and print its output."""
    print(f"Running: {description}")
    try:
        result = subprocess.run(
            command, 
            shell=True, 
            check=True, 
            capture_output=True, 
            text=True
        )
        if result.stdout.strip():
            print(result.stdout.strip())
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error: {e}")
        if e.stderr:
            print(f"stderr: {e.stderr}")
        return False

def main():
    """Main post-generation setup."""
    print("🚀 Setting up your new UV-based Python project...")
    
    # Check if uv is available
    if not run_command("uv --version", "Checking UV installation"):
        print("⚠️  UV is not installed. Please install it first:")
        print("   curl -LsSf https://astral.sh/uv/install.sh | sh")
        print("   Or visit: https://docs.astral.sh/uv/getting-started/installation/")
        sys.exit(1)
    
    # Initialize the project
    commands = [
        ("uv sync --dev", "Installing dependencies and development tools"),
    ]
    
    for command, description in commands:
        if not run_command(command, description):
            print(f"❌ Failed: {description}")
            sys.exit(1)
    
    print("✅ Project setup complete!")
    print("\n📋 Next steps:")
    print("1. Activate your virtual environment: source .venv/bin/activate (Linux/Mac) or .venv\\Scripts\\activate (Windows)")
    print("2. Start coding in the src/ directory")
    print("3. Run tests: uv run pytest")
    print("4. Format code: uv run ruff format")
    print("5. Lint code: uv run ruff check")
    print("6. Type check: uv run mypy")
    print("\n🎉 Happy coding!")

if __name__ == "__main__":
    main()