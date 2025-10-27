# {{ cookiecutter.project_full_name }}

{{ cookiecutter.project_short_description }}

## ✨ Features

- ⚡ Fast dependency management with UV
- 🎨 Code quality with Ruff + mypy
- 🧪 Testing with pytest
- 🚀 CI/CD with GitHub Actions

## 📦 Installation

```bash
# From PyPI (when published)
pip install {{ cookiecutter.project_slug.replace(' ', '-') }}

# For development
git clone <repository-url>
cd {{ cookiecutter.project_slug.replace(' ', '-') }}
make setup
```

## 🛠️ Development

```bash
make help     # See commands
make setup    # Setup development environment  
make check    # Run all quality checks
make fix      # Auto-fix issues
make build    # Build package
make all      # Run all everything
```

## 📄 License

{% if cookiecutter.license != "None" -%}
{{ cookiecutter.license }} License - see [LICENSE](LICENSE)
{%- else -%}
Proprietary License
{%- endif %}

## 👥 Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request
