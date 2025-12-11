#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "requests>=2.31.0",
#     "rich>=13.0.0",
# ]
# ///
"""
GitHub Stats Script

This script demonstrates UV's inline script dependencies feature (PEP 723).
No pyproject.toml or venv needed - just run it directly!

Usage:
    uv run script.py
    uv run script.py python
    uv run script.py astral-sh/uv
"""

import sys
import requests
from rich import print
from rich.panel import Panel
from rich.table import Table


def get_repo_stats(owner: str, repo: str) -> dict | None:
    """Fetch repository statistics from GitHub API."""
    url = f"https://api.github.com/repos/{owner}/{repo}"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            return response.json()
        return None
    except requests.RequestException:
        return None


def display_stats(data: dict) -> None:
    """Display repository statistics in a nice format."""
    table = Table(title=f"📊 {data['full_name']}")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="green")
    
    table.add_row("⭐ Stars", f"{data['stargazers_count']:,}")
    table.add_row("🍴 Forks", f"{data['forks_count']:,}")
    table.add_row("👀 Watchers", f"{data['watchers_count']:,}")
    table.add_row("🐛 Open Issues", f"{data['open_issues_count']:,}")
    table.add_row("📝 Language", data.get("language", "N/A"))
    table.add_row("📅 Created", data["created_at"][:10])
    table.add_row("🔄 Updated", data["updated_at"][:10])
    
    print(table)
    
    if data.get("description"):
        print(Panel(data["description"], title="Description", border_style="dim"))


def main() -> None:
    """Main entry point."""
    print("\n[bold cyan]🚀 GitHub Repository Stats[/bold cyan]")
    print("[dim]Powered by UV inline script dependencies![/dim]\n")
    
    # Default repos to check
    repos = [
        ("astral-sh", "uv"),
        ("astral-sh", "ruff"),
        ("python", "cpython"),
    ]
    
    # Allow custom repo from command line
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        if "/" in arg:
            owner, repo = arg.split("/", 1)
            repos = [(owner, repo)]
        else:
            repos = [(arg, arg)]
    
    for owner, repo in repos:
        data = get_repo_stats(owner, repo)
        if data:
            display_stats(data)
            print()
        else:
            print(f"[red]❌ Could not fetch data for {owner}/{repo}[/red]\n")


if __name__ == "__main__":
    main()
