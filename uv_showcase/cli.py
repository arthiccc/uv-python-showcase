"""UV Showcase CLI application."""

import typer
from rich import print

app = typer.Typer(
    name="uv-showcase",
    help="UV Python Showcase - Learn and benchmark UV",
)


@app.command()
def hello(name: str = "World"):
    """Say hello with UV!"""
    print(f"[bold green]Hello, {name}![/bold green]")
    print("[dim]Powered by UV - the ultra-fast Python package manager[/dim]")


@app.command()
def info():
    """Display UV showcase information."""
    print("[bold cyan]🚀 UV Python Showcase[/bold cyan]")
    print()
    print("This project demonstrates:")
    print("  • UV installation and setup")
    print("  • Virtual environment management")
    print("  • Dependency management with lockfiles")
    print("  • Python version management")
    print("  • Scripts with inline dependencies")
    print("  • Project workflows")
    print()
    print("[bold]Run Examples:[/bold]")
    print("  uv run examples/cli-tool/script.py")
    print("  cd examples/web-app && uv run python main.py")


if __name__ == "__main__":
    app()
