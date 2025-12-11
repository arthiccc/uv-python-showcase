# Module 2: Virtual Environments ⚡

UV creates virtual environments **100x faster** than `python -m venv`!

## Creating a Virtual Environment

```bash
# Basic creation (uses default Python)
uv venv

# Specify Python version
uv venv --python 3.12

# Custom directory name
uv venv .my-env

# With specific Python path
uv venv --python /path/to/python
```

---

## Speed Comparison

| Tool | Time | Speedup |
|------|------|---------|
| `python -m venv` | ~2.1s | 1x |
| `virtualenv` | ~0.3s | 7x |
| `uv venv` | ~0.02s | **105x** |

---

## Activating Environments

UV creates standard virtual environments, so activation works the same way:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Windows (cmd)
.venv\Scripts\activate.bat
```

---

## Using Without Activation

UV can use virtual environments without activating them:

```bash
# Run a command in the venv
uv run python script.py

# The venv is automatically detected from:
# 1. Current directory's .venv
# 2. Parent directories
# 3. VIRTUAL_ENV environment variable
```

---

## Automatic Environment Creation

When using `uv sync` or `uv add`, UV automatically:
1. Creates a `.venv` if it doesn't exist
2. Uses the correct Python version from `pyproject.toml`
3. Installs all dependencies

```bash
# All-in-one: creates venv + installs deps
uv sync
```

---

## Environment Configuration

`.python-version` file specifies the Python version:

```
3.12
```

UV respects this file when creating environments.

---

## Practical Example

```bash
# Start a new project
mkdir my-project && cd my-project

# Create a venv with Python 3.12
uv venv --python 3.12

# Install packages directly (no activation needed!)
uv pip install requests rich

# Run Python
uv run python -c "import requests; print('Works!')"
```

---

## Key Takeaways

- ✅ `uv venv` is 100x faster than `python -m venv`
- ✅ Standard venv format — works with all tools
- ✅ `uv run` eliminates need for activation
- ✅ Automatic venv creation with `uv sync`

---

## What's Next?

Learn about dependency management with [Dependency Management →](03-dependency-management.md)
