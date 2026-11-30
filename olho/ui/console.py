# -*- coding: utf-8 -*-
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.align import Align
from rich.prompt import Prompt, Confirm
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
from rich import box
from rich.text import Text

from olho.core.theme import GOLD, TURQUOISE, GREEN, RED, AMBER, DIM, STYLE_GOLD, STYLE_TURQ

console = Console()

def clear():
    console.clear()

def banner(text):
    console.print(text)

def section(title: str, icon: str = "𓂀"):
    console.print()
    console.print(Panel(
        f"[bold {GOLD}]{icon}  {title}[/]",
        border_style=GOLD,
        box=box.HEAVY,
        padding=(0, 1)
    ))

def success(msg: str):
    console.print(f"[bold {GREEN}]✓[/] {msg}")

def warn(msg: str):
    console.print(f"[bold {AMBER}]![/] {msg}")

def error(msg: str):
    console.print(f"[bold {RED}]✗[/] {msg}")

def info(msg: str):
    console.print(f"[bold {TURQUOISE}]›[/] {msg}")

def dim(msg: str):
    console.print(f"[dim]{msg}[/]")

def prompt(text: str, default: str = None) -> str:
    if default:
        return Prompt.ask(f"[bold {TURQUOISE}]{text}[/]", default=default)
    return Prompt.ask(f"[bold {TURQUOISE}]{text}[/]")

def confirm(text: str) -> bool:
    return Confirm.ask(f"[bold {TURQUOISE}]{text}[/]")

def table_kv(rows: list[tuple[str, str]], title: str = None):
    t = Table(show_header=False, box=box.SIMPLE, padding=(0, 2), title=title, title_style=STYLE_GOLD)
    t.add_column("Campo", style=GOLD, width=18)
    t.add_column("Valor", style="white")
    for k, v in rows:
        t.add_row(str(k), str(v))
    console.print(t)

def make_progress():
    return Progress(
        SpinnerColumn(style=TURQUOISE),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(bar_width=35, style=TURQUOISE, complete_style=GOLD),
        console=console
    )
