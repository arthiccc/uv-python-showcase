"""
Data Science Example

Demonstrates UV for data science workflows with pandas and matplotlib.

Run with: uv run python analysis.py
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from rich import print
from rich.table import Table


def create_sample_data() -> pd.DataFrame:
    """Create sample sales data."""
    data = {
        "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "sales": [12500, 15200, 18900, 22100, 19800, 25600],
        "expenses": [8000, 9200, 11500, 13200, 12100, 14800],
        "region": ["North", "South", "North", "East", "West", "North"],
    }
    return pd.DataFrame(data)


def analyze_data(df: pd.DataFrame) -> None:
    """Perform basic data analysis."""
    print("\n[bold cyan]📊 Data Science Analysis with UV[/bold cyan]\n")
    
    # Display data as rich table
    table = Table(title="Sales Data")
    for col in df.columns:
        table.add_column(col, style="cyan")
    for _, row in df.iterrows():
        table.add_row(*[str(v) for v in row])
    print(table)
    
    # Calculate metrics
    df["profit"] = df["sales"] - df["expenses"]
    df["margin"] = (df["profit"] / df["sales"] * 100).round(1)
    
    print(f"\n[bold green]Key Metrics:[/bold green]")
    print(f"  • Total Sales: ${df['sales'].sum():,}")
    print(f"  • Total Expenses: ${df['expenses'].sum():,}")
    print(f"  • Total Profit: ${df['profit'].sum():,}")
    print(f"  • Average Margin: {df['margin'].mean():.1f}%")
    print(f"  • Best Month: {df.loc[df['profit'].idxmax(), 'month']}")


def create_visualizations(df: pd.DataFrame) -> None:
    """Create and save visualizations."""
    df["profit"] = df["sales"] - df["expenses"]
    
    # Set style
    plt.style.use("seaborn-v0_8-whitegrid")
    sns.set_palette("husl")
    
    # Create figure with subplots
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    # Plot 1: Sales vs Expenses
    x = range(len(df))
    width = 0.35
    axes[0].bar([i - width/2 for i in x], df["sales"], width, label="Sales", color="#3498db")
    axes[0].bar([i + width/2 for i in x], df["expenses"], width, label="Expenses", color="#e74c3c")
    axes[0].set_xlabel("Month")
    axes[0].set_ylabel("Amount ($)")
    axes[0].set_title("Sales vs Expenses by Month")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(df["month"])
    axes[0].legend()
    
    # Plot 2: Profit Trend
    axes[1].plot(df["month"], df["profit"], marker="o", linewidth=2, markersize=8, color="#2ecc71")
    axes[1].fill_between(df["month"], df["profit"], alpha=0.3, color="#2ecc71")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Profit ($)")
    axes[1].set_title("Profit Trend")
    
    plt.tight_layout()
    plt.savefig("analysis_chart.png", dpi=150)
    print("\n[bold]📈 Saved: analysis_chart.png[/bold]")


def main() -> None:
    """Main entry point."""
    df = create_sample_data()
    analyze_data(df)
    create_visualizations(df)
    print("\n[bold green]✅ Analysis complete![/bold green]")


if __name__ == "__main__":
    main()
