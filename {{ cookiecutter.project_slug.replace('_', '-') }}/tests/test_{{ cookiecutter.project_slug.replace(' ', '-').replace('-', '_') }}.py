"""Tests for {{ cookiecutter.project_slug.replace(' ', '-').replace('-', '_') }} module."""

from {{ cookiecutter.project_slug.replace('-', '_').replace(' ', '_') }} import {{ cookiecutter.project_slug.replace(' ', '-').replace('-', '_') }}
import pytest


def test_hello_world() -> None:
    """Test the hello_world function."""
    result = {{ cookiecutter.project_slug.replace(' ', '-').replace('-', '_') }}.hello_world()
    assert result == "Hello, World!"
    assert isinstance(result, str)


def test_main(capsys: pytest.CaptureFixture[str]) -> None:
    """Test the main function."""
    {{ cookiecutter.project_slug.replace(' ', '-').replace('-', '_') }}.main()
    captured = capsys.readouterr()
    assert "Hello, World!" in captured.out


class TestHelloWorld:
    """Test class for hello world functionality."""
    
    def test_hello_world_return_type(self) -> None:
        """Test that hello_world returns a string."""
        result = {{ cookiecutter.project_slug.replace(' ', '-').replace('-', '_') }}.hello_world()
        assert isinstance(result, str)
    
    def test_hello_world_content(self) -> None:
        """Test that hello_world returns expected content."""
        result = {{ cookiecutter.project_slug.replace(' ', '-').replace('-', '_') }}.hello_world()
        assert "Hello" in result
        assert "World" in result
