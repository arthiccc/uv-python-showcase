# Module 5: Scripts & Tools 🛠️

UV can run scripts with inline dependencies and install CLI tools — replacing pipx!

## Running Project Scripts

```bash
# Run a script in project environment
uv run python app.py

# Run module
uv run -m pytest

# Run with arguments
uv run python -c "print('Hello, UV!')"
```

---

## Inline Script Dependencies (PEP 723)

Add dependencies directly in your script:

```python
#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "requests",
#     "rich",
# ]
# ///

import requests
from rich import print

response = requests.get("https://api.github.com")
print(f"[green]GitHub API Status:[/green] {response.status_code}")
```

Then run it directly:

```bash
# UV automatically installs deps and runs!
uv run script.py

# Or make it executable
chmod +x script.py
./script.py
```

---

## Tool Management (pipx replacement)

Install CLI tools globally:

```bash
# Install a tool
uv tool install ruff
uv tool install black
uv tool install httpie

# Run installed tool
ruff check .
black .
http httpbin.org/get

# List installed tools
uv tool list

# Upgrade a tool
uv tool upgrade ruff

# Uninstall
uv tool uninstall black
```

---

## Running Tools Without Installing

```bash
# Run once without installing
uv tool run cowsay "Hello UV!"

# Short form
uvx cowsay "Moo!"

# Run specific version
uvx ruff@0.1.0 check .

# Run with extra packages
uvx --with rich python -c "from rich import print; print('[bold]Hello[/bold]')"
```

---

## Comparison: pipx vs uv tool

| Feature | pipx | uv tool |
|---------|------|---------|
| Install tools | ✅ | ✅ |
| Run without install | ✅ | ✅ (`uvx`) |
| Version pinning | ✅ | ✅ |
| Upgrade all | ✅ | ✅ |
| Speed | Moderate | **Fast** |

---

## Common CLI Tools to Install

```bash
# Code quality
uv tool install ruff      # Linter + formatter
uv tool install mypy      # Type checker
uv tool install black     # Formatter

# Development
uv tool install httpie    # HTTP client
uv tool install ipython   # Better REPL
uv tool install cookiecutter  # Project templates

# Documentation
uv tool install mkdocs    # Docs generator
uv tool install pdoc      # API docs
```

---

## Scripts with Complex Dependencies

```python
#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "pandas>=2.0",
#     "matplotlib>=3.7",
#     "rich",
# ]
# ///

import pandas as pd
import matplotlib.pyplot as plt
from rich import print

# Create sample data
data = {"x": [1, 2, 3, 4, 5], "y": [2, 4, 6, 8, 10]}
df = pd.DataFrame(data)

print(f"[bold green]DataFrame:[/bold green]\n{df}")

# Plot
plt.figure(figsize=(8, 6))
plt.plot(df["x"], df["y"], marker="o")
plt.title("Sample Plot")
plt.savefig("plot.png")
print("[bold]Saved plot.png[/bold]")
```

---

## Key Commands Summary

| Task | Command |
|------|---------|
| Run script | `uv run script.py` |
| Run with inline deps | `uv run script_with_deps.py` |
| Install tool | `uv tool install <tool>` |
| Run tool once | `uvx <tool>` |
| List tools | `uv tool list` |

---

## What's Next?

Learn about project workflows in [Project Workflows →](06-project-workflows.md)
