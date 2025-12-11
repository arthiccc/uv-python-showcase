#!/usr/bin/env python3
"""
UV vs pip Benchmark Suite

Compares performance between UV and pip for common Python package management tasks.
Run with: uv run benchmarks/run_benchmarks.py
"""

import json
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from pathlib import Path


@dataclass
class BenchmarkResult:
    """Result of a single benchmark run."""
    name: str
    tool: str
    duration: float
    success: bool
    error: str | None = None


# Packages to benchmark
SMALL_PACKAGES = ["requests", "click", "rich"]
MEDIUM_PACKAGES = ["flask", "fastapi", "django"]
LARGE_PACKAGES = ["numpy", "pandas", "matplotlib"]

# All packages combined for full install test
ALL_PACKAGES = SMALL_PACKAGES + MEDIUM_PACKAGES


def check_tool_available(tool: str) -> bool:
    """Check if a tool is available in PATH."""
    try:
        subprocess.run(
            [tool, "--version"],
            capture_output=True,
            check=True,
            timeout=10,
        )
        return True
    except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
        return False


def run_command(cmd: list[str], cwd: Path | None = None) -> tuple[bool, float, str]:
    """Run a command and measure execution time."""
    start = time.perf_counter()
    try:
        result = subprocess.run(
            cmd,
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=300,  # 5 minute timeout
        )
        duration = time.perf_counter() - start
        success = result.returncode == 0
        error = result.stderr if not success else None
        return success, duration, error or ""
    except subprocess.TimeoutExpired:
        duration = time.perf_counter() - start
        return False, duration, "Timeout"
    except Exception as e:
        duration = time.perf_counter() - start
        return False, duration, str(e)


def benchmark_venv_creation(tool: str, work_dir: Path) -> BenchmarkResult:
    """Benchmark virtual environment creation."""
    venv_path = work_dir / ".venv"
    
    if tool == "uv":
        cmd = ["uv", "venv", str(venv_path)]
    else:  # pip (python -m venv)
        cmd = [sys.executable, "-m", "venv", str(venv_path)]
    
    success, duration, error = run_command(cmd)
    
    # Cleanup
    if venv_path.exists():
        shutil.rmtree(venv_path)
    
    return BenchmarkResult(
        name="Create Virtual Environment",
        tool=tool,
        duration=duration,
        success=success,
        error=error if not success else None,
    )


def benchmark_install_cold(tool: str, packages: list[str], work_dir: Path) -> BenchmarkResult:
    """Benchmark package installation with cold cache."""
    venv_path = work_dir / ".venv"
    
    # Create fresh venv
    if tool == "uv":
        subprocess.run(["uv", "venv", str(venv_path)], capture_output=True)
        cmd = ["uv", "pip", "install", "--no-cache", *packages]
    else:
        subprocess.run([sys.executable, "-m", "venv", str(venv_path)], capture_output=True)
        pip_path = venv_path / ("Scripts" if sys.platform == "win32" else "bin") / "pip"
        cmd = [str(pip_path), "install", "--no-cache-dir", *packages]
    
    # Set VIRTUAL_ENV for uv
    import os
    env = os.environ.copy()
    env["VIRTUAL_ENV"] = str(venv_path)
    
    start = time.perf_counter()
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300, env=env)
        duration = time.perf_counter() - start
        success = result.returncode == 0
        error = result.stderr if not success else None
    except Exception as e:
        duration = time.perf_counter() - start
        success = False
        error = str(e)
    
    # Cleanup
    if venv_path.exists():
        shutil.rmtree(venv_path)
    
    return BenchmarkResult(
        name=f"Install {len(packages)} packages (cold cache)",
        tool=tool,
        duration=duration,
        success=success,
        error=error if not success else None,
    )


def benchmark_install_warm(tool: str, packages: list[str], work_dir: Path) -> BenchmarkResult:
    """Benchmark package installation with warm cache."""
    venv_path = work_dir / ".venv"
    
    # Create fresh venv
    if tool == "uv":
        subprocess.run(["uv", "venv", str(venv_path)], capture_output=True)
        cmd = ["uv", "pip", "install", *packages]
    else:
        subprocess.run([sys.executable, "-m", "venv", str(venv_path)], capture_output=True)
        pip_path = venv_path / ("Scripts" if sys.platform == "win32" else "bin") / "pip"
        cmd = [str(pip_path), "install", *packages]
    
    import os
    env = os.environ.copy()
    env["VIRTUAL_ENV"] = str(venv_path)
    
    start = time.perf_counter()
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300, env=env)
        duration = time.perf_counter() - start
        success = result.returncode == 0
        error = result.stderr if not success else None
    except Exception as e:
        duration = time.perf_counter() - start
        success = False
        error = str(e)
    
    # Cleanup
    if venv_path.exists():
        shutil.rmtree(venv_path)
    
    return BenchmarkResult(
        name=f"Install {len(packages)} packages (warm cache)",
        tool=tool,
        duration=duration,
        success=success,
        error=error if not success else None,
    )


def format_results(results: list[BenchmarkResult]) -> str:
    """Format results as markdown table."""
    lines = [
        "# Benchmark Results",
        "",
        f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "## Summary",
        "",
        "| Benchmark | pip | UV | Speedup |",
        "|-----------|-----|-----|---------|",
    ]
    
    # Group by benchmark name
    benchmarks: dict[str, dict[str, float]] = {}
    for r in results:
        if r.success:
            if r.name not in benchmarks:
                benchmarks[r.name] = {}
            benchmarks[r.name][r.tool] = r.duration
    
    for name, times in benchmarks.items():
        pip_time = times.get("pip", 0)
        uv_time = times.get("uv", 0)
        if pip_time > 0 and uv_time > 0:
            speedup = pip_time / uv_time
            lines.append(
                f"| {name} | {pip_time:.2f}s | {uv_time:.2f}s | **{speedup:.1f}x faster** |"
            )
    
    lines.extend([
        "",
        "## Detailed Results",
        "",
    ])
    
    for r in results:
        status = "✅" if r.success else "❌"
        lines.append(f"- {status} **{r.tool}** - {r.name}: {r.duration:.3f}s")
        if r.error:
            lines.append(f"  - Error: {r.error[:100]}")
    
    return "\n".join(lines)


def main() -> None:
    """Run all benchmarks."""
    print("🚀 UV vs pip Benchmark Suite")
    print("=" * 50)
    
    # Check tools
    if not check_tool_available("uv"):
        print("❌ UV not found. Install it first: https://docs.astral.sh/uv/")
        sys.exit(1)
    
    print("✅ UV found")
    print("✅ pip found (using system Python)")
    print()
    
    results: list[BenchmarkResult] = []
    
    with tempfile.TemporaryDirectory() as tmp:
        work_dir = Path(tmp)
        
        # Benchmark 1: Venv creation
        print("📦 Benchmarking: Virtual Environment Creation")
        for tool in ["pip", "uv"]:
            result = benchmark_venv_creation(tool, work_dir)
            results.append(result)
            status = "✅" if result.success else "❌"
            print(f"  {status} {tool}: {result.duration:.3f}s")
        
        print()
        
        # Benchmark 2: Install (cold cache)
        print("📦 Benchmarking: Package Installation (cold cache)")
        for tool in ["pip", "uv"]:
            result = benchmark_install_cold(tool, SMALL_PACKAGES, work_dir)
            results.append(result)
            status = "✅" if result.success else "❌"
            print(f"  {status} {tool}: {result.duration:.3f}s")
        
        print()
        
        # Benchmark 3: Install (warm cache)
        print("📦 Benchmarking: Package Installation (warm cache)")
        for tool in ["pip", "uv"]:
            result = benchmark_install_warm(tool, SMALL_PACKAGES, work_dir)
            results.append(result)
            status = "✅" if result.success else "❌"
            print(f"  {status} {tool}: {result.duration:.3f}s")
        
        print()
        
        # Benchmark 4: Larger install
        print("📦 Benchmarking: Large Installation (6 packages)")
        for tool in ["pip", "uv"]:
            result = benchmark_install_warm(tool, ALL_PACKAGES, work_dir)
            result.name = "Install 6 packages (warm cache)"
            results.append(result)
            status = "✅" if result.success else "❌"
            print(f"  {status} {tool}: {result.duration:.3f}s")
    
    print()
    print("=" * 50)
    print("📊 Results")
    print()
    
    # Generate markdown report
    report = format_results(results)
    print(report)
    
    # Save results
    results_dir = Path(__file__).parent / "results"
    results_dir.mkdir(exist_ok=True)
    
    # Save markdown
    md_path = results_dir / "benchmark_results.md"
    md_path.write_text(report)
    print(f"\n📄 Saved: {md_path}")
    
    # Save JSON
    json_path = results_dir / "benchmark_results.json"
    json_data = [
        {
            "name": r.name,
            "tool": r.tool,
            "duration": r.duration,
            "success": r.success,
            "error": r.error,
        }
        for r in results
    ]
    json_path.write_text(json.dumps(json_data, indent=2))
    print(f"📄 Saved: {json_path}")


if __name__ == "__main__":
    main()
