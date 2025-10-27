"""Main module for {{ cookiecutter.project_full_name }}."""


def hello_world() -> str:
    """Return a Hello World greeting.
    
    Returns:
        str: A greeting message.
    """
    return "Hello, World!"


def main() -> None:
    """Main function that prints Hello World."""
    print(hello_world())


if __name__ == "__main__":
    main()