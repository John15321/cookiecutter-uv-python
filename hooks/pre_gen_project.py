#!/usr/bin/env python3
"""Pre-generation hook for UV-based Python project."""

import re
import sys

def validate_project_slug():
    """Validate that the project slug is valid for Python packages."""
    project_slug = "{{ cookiecutter.project_slug }}"
    
    # Check if it's a valid Python package name
    if not re.match(r'^[a-zA-Z][a-zA-Z0-9_-]*$', project_slug):
        print("❌ Error: Project slug must start with a letter and contain only letters, numbers, hyphens, and underscores.")
        sys.exit(1)
    
    # Check if it's not a Python keyword
    import keyword
    python_name = project_slug.replace('-', '_')
    if keyword.iskeyword(python_name):
        print(f"❌ Error: '{python_name}' is a Python keyword and cannot be used as a package name.")
        sys.exit(1)
    
    print(f"✅ Project slug '{project_slug}' is valid.")


def main():
    """Main pre-generation validation."""
    print("🔍 Validating cookiecutter parameters...")
    
    validate_project_slug()
    
    print("✅ All parameters are valid. Generating project...")

if __name__ == "__main__":
    main()