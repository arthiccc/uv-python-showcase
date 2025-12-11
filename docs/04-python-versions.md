# Module 4: Python Version Management 🐍

UV can install and manage Python versions — no pyenv needed!

## Installing Python Versions

```bash
# Install a specific version
uv python install 3.12

# Install multiple versions
uv python install 3.10 3.11 3.12

# Install the latest
uv python install 3

# Install a specific patch version
uv python install 3.12.1
```

---

## Listing Python Versions

```bash
# Show installed versions
uv python list

# Output example:
# cpython-3.12.1    ~/.local/share/uv/python/cpython-3.12.1
# cpython-3.11.7    ~/.local/share/uv/python/cpython-3.11.7
# cpython-3.10.13   /usr/bin/python3.10
```

---

## Pinning Python Version

Create a `.python-version` file:

```bash
# Pin version for current project
uv python pin 3.12

# This creates .python-version file
cat .python-version
# 3.12
```

Or specify in `pyproject.toml`:

```toml
[project]
requires-python = ">=3.10"
```

---

## Automatic Python Download

UV automatically downloads Python when needed:

```bash
# UV detects Python requirement and installs it
uv sync  # Downloads Python 3.12 if specified and not found

# Or when creating a venv
uv venv --python 3.13  # Downloads 3.13 if not installed
```

---

## Python Discovery Order

UV finds Python in this order:
1. `.python-version` file in current/parent directories
2. `requires-python` in `pyproject.toml`
3. `VIRTUAL_ENV` environment variable
4. System PATH

---

## Using Specific Python

```bash
# Use specific version for commands
uv run --python 3.11 python script.py

# Create venv with specific version
uv venv --python 3.11

# Add dependency for specific version
uv add --python 3.11 numpy
```

---

## Comparison with pyenv

| Feature | pyenv | UV |
|---------|-------|-----|
| Install Python | ✅ | ✅ |
| Version switching | ✅ | ✅ |
| Virtual environments | ❌ (plugin) | ✅ |
| Package management | ❌ | ✅ |
| Speed | Slow (compiles) | Fast (prebuilt) |

UV uses prebuilt Python binaries, so installation is **instant**!

---

## Uninstalling Python

```bash
# Remove a Python version
uv python uninstall 3.10

# Clean up unused versions
uv cache clean
```

---

## Practical Example

```bash
# Setup project with specific Python
mkdir my-app && cd my-app

# Initialize with Python 3.12
uv init --python 3.12

# UV automatically:
# 1. Creates .python-version with "3.12"
# 2. Downloads Python 3.12 if needed
# 3. Creates pyproject.toml with requires-python = ">=3.12"
```

---

## Key Takeaways

- ✅ `uv python install` downloads prebuilt binaries (fast!)
- ✅ `.python-version` file pins project Python
- ✅ UV auto-downloads Python when needed
- ✅ Replaces pyenv entirely

---

## What's Next?

Learn about running scripts and tools in [Scripts & Tools →](05-scripts-and-tools.md)
