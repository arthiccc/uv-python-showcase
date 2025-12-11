# Module 1: Installing UV 🚀

UV is incredibly easy to install on any platform. Let's get you set up!

## Quick Installation

### macOS / Linux

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Windows (PowerShell)

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Alternative Methods

```bash
# Using pip (if you have Python already)
pip install uv

# Using pipx (isolated installation)
pipx install uv

# Using Homebrew (macOS/Linux)
brew install uv

# Using Cargo (if you have Rust)
cargo install --git https://github.com/astral-sh/uv uv
```

---

## Verify Installation

```bash
uv --version
# uv 0.5.x (example output)
```

---

## Update UV

```bash
# Self-update to latest version
uv self update
```

---

## Shell Completion

Enable tab completion for your shell:

```bash
# Bash
echo 'eval "$(uv generate-shell-completion bash)"' >> ~/.bashrc

# Zsh  
echo 'eval "$(uv generate-shell-completion zsh)"' >> ~/.zshrc

# Fish
uv generate-shell-completion fish > ~/.config/fish/completions/uv.fish

# PowerShell
Add-Content $PROFILE 'Invoke-Expression (uv generate-shell-completion powershell | Out-String)'
```

---

## Key Benefits

| Advantage | Description |
|-----------|-------------|
| **Single Binary** | No dependencies, just one executable |
| **Cross-Platform** | Same experience on Windows, macOS, Linux |
| **No Python Required** | Can bootstrap Python for you! |
| **Auto-Updates** | Built-in `uv self update` command |

---

## What's Next?

Now that UV is installed, let's learn about [Virtual Environments →](02-virtual-environments.md)
