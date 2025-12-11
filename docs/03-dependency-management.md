# Module 3: Dependency Management 📦

UV offers two ways to manage dependencies:
1. **pip interface** — Drop-in replacement for pip
2. **Project interface** — Modern workflow with lockfiles

---

## Option 1: pip Interface

Use `uv pip` as a drop-in replacement for pip:

```bash
# Install packages
uv pip install requests flask pandas

# Install from requirements.txt
uv pip install -r requirements.txt

# Install with extras
uv pip install "fastapi[all]"

# Install in editable mode
uv pip install -e .

# Uninstall
uv pip uninstall requests

# List installed packages
uv pip list

# Freeze dependencies
uv pip freeze > requirements.txt
```

### Speed Comparison (Installing Flask + dependencies)

| Tool | Cold Cache | Warm Cache |
|------|------------|------------|
| pip | 8.2s | 3.1s |
| uv pip | 0.4s | 0.03s |
| **Speedup** | **20x** | **103x** |

---

## Option 2: Project Interface (Recommended)

For new projects, use UV's modern workflow:

```bash
# Initialize a new project
uv init my-project
cd my-project

# Add dependencies
uv add requests
uv add flask fastapi

# Add dev dependencies
uv add --dev pytest ruff

# Add optional dependencies
uv add --optional docs mkdocs

# Remove dependencies
uv remove requests

# Sync environment with lockfile
uv sync

# Sync with optional groups
uv sync --extra dev --extra docs
```

---

## Understanding Lock Files

UV generates `uv.lock` for reproducible builds:

```yaml
# uv.lock (auto-generated, do not edit)
version = 1
requires-python = ">=3.10"

[[package]]
name = "requests"
version = "2.31.0"
dependencies = [
    { name = "certifi" },
    { name = "charset-normalizer" },
    ...
]
```

**Important**: Commit `uv.lock` to version control!

---

## pyproject.toml Structure

```toml
[project]
name = "my-project"
version = "0.1.0"
dependencies = [
    "requests>=2.31.0",
    "flask>=3.0.0",
]

[project.optional-dependencies]
dev = ["pytest>=7.0.0", "ruff>=0.1.0"]
docs = ["mkdocs>=1.5.0"]
```

---

## Dependency Resolution

UV's resolver is smarter and faster:

```bash
# Upgrade a specific package
uv add requests --upgrade

# Upgrade all packages
uv sync --upgrade

# Check for conflicts
uv pip check

# See dependency tree
uv pip tree
```

---

## Working with requirements.txt

```bash
# Generate requirements.txt from lock
uv pip compile pyproject.toml -o requirements.txt

# Generate with hashes for security
uv pip compile pyproject.toml -o requirements.txt --generate-hashes

# Install with constraints
uv pip install -r requirements.txt -c constraints.txt
```

---

## Key Commands Summary

| Task | Command |
|------|---------|
| Add dependency | `uv add <package>` |
| Add dev dependency | `uv add --dev <package>` |
| Remove dependency | `uv remove <package>` |
| Sync environment | `uv sync` |
| Install (pip-style) | `uv pip install <package>` |

---

## What's Next?

Learn about Python version management in [Python Versions →](04-python-versions.md)
