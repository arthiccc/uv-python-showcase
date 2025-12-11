# UV Python Showcase 🚀

**A complete course and benchmark suite for [UV](https://github.com/astral-sh/uv) — the ultra-fast Python package manager by Astral.**

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/username/uv-python-showcase)
[![Open in CodeSandbox](https://codesandbox.io/static/img/play-codesandbox.svg)](https://codesandbox.io/p/github/username/uv-python-showcase)

---

## ⚡ What is UV?

UV is a blazingly fast Python package and project manager written in Rust. It's designed to be a drop-in replacement for pip, virtualenv, pip-tools, pipx, poetry, and pyenv — all in one tool!

### Key Features

| Feature | UV Replacement For |
|---------|-------------------|
| `uv pip install` | pip |
| `uv venv` | virtualenv, python -m venv |
| `uv add/sync` | poetry, pdm |
| `uv python` | pyenv |
| `uv tool run` | pipx |
| `uv init` | project generators |

---

## 📊 Benchmark Results: UV vs pip

UV is **10-100x faster** than pip for package installations!

| Operation | pip | UV | Speedup |
|-----------|-----|-----|---------|
| Install numpy (cold) | ~8.5s | ~0.4s | **21x faster** |
| Install numpy (warm) | ~3.2s | ~0.03s | **106x faster** |
| Create virtualenv | ~2.1s | ~0.02s | **105x faster** |
| Install 50 packages | ~45s | ~2.1s | **21x faster** |

> Run your own benchmarks: `uv run benchmarks/run_benchmarks.py`

---

## 📚 Course Modules

### 1. [Installation & Setup](docs/01-installation.md)
Get UV installed on Windows, macOS, or Linux in seconds.

### 2. [Virtual Environments](docs/02-virtual-environments.md)
Create and manage virtual environments 100x faster than `python -m venv`.

### 3. [Dependency Management](docs/03-dependency-management.md)
Add, remove, and sync dependencies with lockfile support.

### 4. [Python Version Management](docs/04-python-versions.md)
Install and switch between Python versions without pyenv.

### 5. [Scripts & Tools](docs/05-scripts-and-tools.md)
Run scripts with inline dependencies and install CLI tools.

### 6. [Project Workflows](docs/06-project-workflows.md)
Initialize projects, manage workspaces, and publish packages.

---

## 🚀 Quick Start

### Install UV

```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# With pip
pip install uv

# With Homebrew
brew install uv
```

### Try It Out

```bash
# Clone this repo
git clone https://github.com/username/uv-python-showcase.git
cd uv-python-showcase

# Sync dependencies (creates venv + installs packages)
uv sync

# Run the web app example
cd examples/web-app
uv run python main.py

# Run a script with inline dependencies
uv run examples/cli-tool/script.py

# Run benchmarks
uv run benchmarks/run_benchmarks.py
```

---

## 📁 Project Structure

```
uv-python-showcase/
├── docs/                    # Course modules
│   ├── 01-installation.md
│   ├── 02-virtual-environments.md
│   ├── 03-dependency-management.md
│   ├── 04-python-versions.md
│   ├── 05-scripts-and-tools.md
│   └── 06-project-workflows.md
├── examples/                # Working examples
│   ├── web-app/            # FastAPI app
│   ├── data-science/       # Data analysis project
│   └── cli-tool/           # CLI scripts
├── benchmarks/             # Performance benchmarks
│   └── run_benchmarks.py
├── .devcontainer/          # GitHub Codespaces
├── .codesandbox/           # CodeSandbox config
├── .github/workflows/      # CI/CD
├── pyproject.toml          # Project config
└── README.md
```

---

## 🔧 Development

```bash
# Install with dev dependencies
uv sync --extra dev

# Run linter
uv run ruff check .

# Run tests
uv run pytest
```

---

## 📖 Resources

- [UV Documentation](https://docs.astral.sh/uv/)
- [UV GitHub Repository](https://github.com/astral-sh/uv)
- [Astral Blog](https://astral.sh/blog)

---

## 📄 License

MIT License - feel free to use this for learning and teaching!
