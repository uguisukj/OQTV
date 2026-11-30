# -*- coding: utf-8 -*-
"""Ferramentas de sistema"""

import os
import platform
import socket
import psutil
from datetime import datetime, timedelta

from olho.ui.console import section, table_kv, info, success, error, console
from olho.core.theme import GOLD, GREEN

def info_sistema():
    section("SISTEMA", "𓃭")
    
    boot = datetime.fromtimestamp(psutil.boot_time())
    uptime = datetime.now() - boot
    h, rem = divmod(int(uptime.total_seconds()), 3600)
    m, s = divmod(rem, 60)

    rows = [
        ("Sistema", f"{platform.system()} {platform.release()}"),
        ("Versão", platform.version()),
        ("Arquitetura", platform.machine()),
        ("Processador", platform.processor() or platform.machine()),
        ("Hostname", socket.gethostname()),
        ("Python", platform.python_version()),
        ("Usuário", os.getenv("USER") or os.getenv("USERNAME") or "N/A"),
        ("Home", os.path.expanduser("~")),
        ("CWD", os.getcwd()),
        ("PID", str(os.getpid())),
        ("Boot", boot.strftime("%d/%m/%Y %H:%M:%S")),
        ("Uptime", f"{h:02d}h {m:02d}m {s:02d}s"),
    ]
    table_kv(rows)

def memoria():
    section("MEMÓRIA", "𓏛")
    mem = psutil.virtual_memory()
    swap = psutil.swap_memory()

    rows = [
        ("RAM Total", f"{mem.total / (1024**3):.2f} GB"),
        ("RAM Usada", f"{mem.used / (1024**3):.2f} GB ({mem.percent}%)"),
        ("RAM Livre", f"{mem.available / (1024**3):.2f} GB"),
        ("Swap Total", f"{swap.total / (1024**3):.2f} GB"),
        ("Swap Usada", f"{swap.used / (1024**3):.2f} GB ({swap.percent}%)"),
    ]
    table_kv(rows)

def disco():
    section("DISCO", "𓊖")
    rows = []
    for part in psutil.disk_partitions(all=False):
        try:
            usage = psutil.disk_usage(part.mountpoint)
            rows.append((
                part.mountpoint,
                f"{usage.used / (1024**3):.1f}/{usage.total / (1024**3):.1f} GB ({usage.percent}%)"
            ))
        except PermissionError:
            continue
    table_kv(rows)

def processos(top: int = 10):
    section(f"TOP {top} PROCESSOS (CPU)", "𓁹")
    procs = []
    for p in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            procs.append(p.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    # Atualiza CPU
    for p in procs:
        try:
            p['cpu_percent'] = psutil.Process(p['pid']).cpu_percent(interval=0.05)
        except:
            p['cpu_percent'] = 0.0

    procs = sorted(procs, key=lambda x: x.get('cpu_percent') or 0, reverse=True)[:top]

    from rich.table import Table
    from rich import box
    t = Table(box=box.SIMPLE_HEAVY, border_style=GOLD)
    t.add_column("PID", style=GOLD, justify="right")
    t.add_column("Nome", style="white")
    t.add_column("CPU %", justify="right")
    t.add_column("MEM %", justify="right")

    for p in procs:
        t.add_row(
            str(p['pid']),
            (p['name'] or "?")[:30],
            f"{p.get('cpu_percent', 0):.1f}",
            f"{p.get('memory_percent', 0):.1f}"
        )
    console.print(t)

def menu_sistema():
    while True:
        section("MÓDULO SISTEMA", "𓃭")
        console.print("""
  [bold #2dd4bf]1[/]  Informações do sistema
  [bold #2dd4bf]2[/]  Memória (RAM/Swap)
  [bold #2dd4bf]3[/]  Disco
  [bold #2dd4bf]4[/]  Top processos
  [bold #2dd4bf]0[/]  Voltar
        """)
        from olho.ui.console import prompt
        op = prompt("Opção").strip()
        if op == "1":
            info_sistema()
        elif op == "2":
            memoria()
        elif op == "3":
            disco()
        elif op == "4":
            processos()
        elif op == "0":
            break
        else:
            error("Opção inválida")
