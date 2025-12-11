# CLI Tool Example

Demonstrates UV's **inline script dependencies** (PEP 723).

## The Magic ✨

The `script.py` file contains its own dependencies:

```python
#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "requests>=2.31.0",
#     "rich>=13.0.0",
# ]
# ///
```

No `pyproject.toml` or virtual environment setup needed!

## Usage

```bash
# Run directly - UV handles everything
uv run examples/cli-tool/script.py

# Check a specific repo
uv run examples/cli-tool/script.py astral-sh/uv

# Make it executable (Unix)
chmod +x script.py
./script.py
```

## What Happens

1. UV reads the inline script metadata
2. Creates an isolated environment
3. Installs the dependencies
4. Runs the script
5. All in one command!

This is perfect for:
- Quick automation scripts
- One-off utilities
- Sharing scripts that "just work"
