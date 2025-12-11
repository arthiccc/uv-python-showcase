# Module 6: Project Workflows 🏗️

UV provides complete project management from initialization to publishing!

## Creating a New Project

```bash
# Initialize in current directory
uv init

# Initialize with a name
uv init my-project

# Initialize as a library (vs application)
uv init --lib my-library

# Initialize with specific Python
uv init --python 3.12
```

Generated structure:
```
my-project/
├── .python-version
├── pyproject.toml
├── README.md
└── src/
    └── my_project/
        └── __init__.py
```

---

## Project Structure Types

### Application (default)
```bash
uv init my-app
```
- For scripts, web apps, CLI tools
- Not installable as a package

### Library
```bash
uv init --lib my-lib
```
- For reusable packages
- Includes `src/` layout
- Publishable to PyPI

---

## Workspaces (Monorepos)

Manage multiple related packages:

```toml
# pyproject.toml (root)
[tool.uv.workspace]
members = ["packages/*"]
```

Structure:
```
my-monorepo/
├── pyproject.toml          # Workspace root
├── packages/
│   ├── core/
│   │   └── pyproject.toml  # Package 1
│   └── api/
│       └── pyproject.toml  # Package 2
└── uv.lock                 # Shared lockfile
```

Workspace commands:
```bash
# Sync all packages
uv sync

# Run in specific package
uv run --package core pytest

# Add dependency to specific package
uv add --package api fastapi
```

---

## Development Workflow

```bash
# 1. Clone/create project
git clone https://github.com/user/project.git
cd project

# 2. Sync dependencies (creates venv automatically)
uv sync

# 3. Add new dependencies
uv add requests
uv add --dev pytest ruff

# 4. Run code
uv run python -m myapp

# 5. Run tests
uv run pytest

# 6. Lint/format
uv run ruff check --fix .
uv run ruff format .

# 7. Commit lock file
git add uv.lock pyproject.toml
git commit -m "Add requests dependency"
```

---

## Building & Publishing

```bash
# Build package
uv build
# Creates dist/my_package-0.1.0.tar.gz
# Creates dist/my_package-0.1.0-py3-none-any.whl

# Publish to PyPI
uv publish

# Publish to test PyPI
uv publish --repository testpypi

# Publish with token
uv publish --token $PYPI_TOKEN
```

---

## CI/CD Configuration

### GitHub Actions

```yaml
# .github/workflows/ci.yml
name: CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Install UV
        uses: astral-sh/setup-uv@v4
        
      - name: Sync dependencies
        run: uv sync --extra dev
        
      - name: Run tests
        run: uv run pytest
        
      - name: Run linter
        run: uv run ruff check .
```

---

## Environment Variables

```bash
# Disable progress bars
UV_NO_PROGRESS=1

# Custom cache directory
UV_CACHE_DIR=/path/to/cache

# Offline mode
UV_OFFLINE=1

# Use specific Python
UV_PYTHON=3.12
```

---

## Common Commands Cheatsheet

| Task | Command |
|------|---------|
| New project | `uv init` |
| New library | `uv init --lib` |
| Add dependency | `uv add <pkg>` |
| Add dev dependency | `uv add --dev <pkg>` |
| Remove dependency | `uv remove <pkg>` |
| Sync environment | `uv sync` |
| Run command | `uv run <cmd>` |
| Build package | `uv build` |
| Publish package | `uv publish` |
| Update lock | `uv lock --upgrade` |

---

## Best Practices

1. **Commit `uv.lock`** — Ensures reproducible builds
2. **Use `uv sync`** — Keeps environment in sync with lock
3. **Pin `requires-python`** — Explicit Python requirements
4. **Use workspaces** — For monorepo/multi-package projects
5. **CI with UV** — Fast CI builds with caching

---

## Congratulations! 🎉

You've completed the UV Python Showcase course! You now know how to:

- ✅ Install and configure UV
- ✅ Create blazing-fast virtual environments
- ✅ Manage dependencies with lockfiles
- ✅ Handle multiple Python versions
- ✅ Run scripts with inline dependencies
- ✅ Build and publish packages

Check out the [examples/](../examples/) directory for hands-on projects!
