from __future__ import annotations

import json

import typer
from rich.console import Console

from .demo_pipeline import run_demo
from .summarize import summarize_traces


app = typer.Typer(no_args_is_help=True)
console = Console()


@app.command()
def demo(out: str = typer.Option("out/traces.jsonl")) -> None:
    """Run a demo pipeline once and emit JSONL spans."""
    res = run_demo(out)
    console.print("Demo run:")
    console.print(json.dumps(res, indent=2))
    console.print(f"\nWrote spans to {out}")


@app.command()
def summarize(path: str = typer.Argument(...)) -> None:
    """Summarize a JSONL trace log."""
    s = summarize_traces(path)
    console.print(json.dumps(s, indent=2))
