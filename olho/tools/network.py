# -*- coding: utf-8 -*-
"""Ferramentas de rede"""

import socket
import subprocess
import os
import json
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests

from olho.ui.console import (
    section, table_kv, info, success, warn, error, prompt,
    make_progress, console
)
from olho.core.theme import GOLD, GREEN, RED, AMBER, DIM

COMMON_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 143: "IMAP", 443: "HTTPS", 445: "SMB",
    993: "IMAPS", 995: "POP3S", 3306: "MySQL", 3389: "RDP",
    5432: "PostgreSQL", 5900: "VNC", 8080: "HTTP-Alt", 8443: "HTTPS-Alt",
    27017: "MongoDB", 6379: "Redis"
}

def ip_info():
    section("INFORMAÇÕES DE REDE", "𓊖")
    hostname = socket.gethostname()
    try:
        local_ip = socket.gethostbyname(hostname)
    except:
        local_ip = "N/A"

    rows = [
        ("Hostname", hostname),
        ("IP Local", local_ip),
    ]

    info("Consultando IP público...")
    try:
        r = requests.get("https://api.ipify.org?format=json", timeout=5)
        public_ip = r.json().get("ip", "N/A")
        rows.append(("IP Público", public_ip))
        success(f"IP público: {public_ip}")
    except Exception as e:
        rows.append(("IP Público", f"falha ({e})"))
        warn("Não foi possível obter IP público")

    table_kv(rows)

def dns_lookup(host: str = None):
    section("DNS LOOKUP", "𓈖")
    if not host:
        host = prompt("Host / domínio", "google.com")
    
    info(f"Resolvendo {host}...")
    try:
        ips = socket.getaddrinfo(host, None)
        seen = set()
        rows = []
        for item in ips:
            ip = item[4][0]
            if ip not in seen:
                seen.add(ip)
                rows.append((host, ip))
        table_kv(rows)
        success(f"{len(seen)} endereço(s) encontrado(s)")
    except socket.gaierror as e:
        error(f"Falha na resolução: {e}")

def port_scan(alvo: str = None, portas: list = None):
    section("PORT SCAN", "𓁹")
    
    if not alvo:
        alvo = prompt("Alvo (IP ou host)", "127.0.0.1")
    
    if portas is None:
        portas = list(COMMON_PORTS.keys())

    console.print(f"Alvo: [bold {GOLD}]{alvo}[/] | Portas: {len(portas)}")
    console.print()

    resultados = []

    def check(port):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        try:
            code = sock.connect_ex((alvo, port))
            sock.close()
            return port, code == 0
        except Exception:
            return port, False

    with make_progress() as progress:
        task = progress.add_task("Escaneando...", total=len(portas))
        with ThreadPoolExecutor(max_workers=40) as exe:
            futures = {exe.submit(check, p): p for p in portas}
            for fut in as_completed(futures):
                port, open_ = fut.result()
                resultados.append((port, open_))
                progress.advance(task)

    resultados.sort()
    from rich.table import Table
    from rich import box
    t = Table(title=f"Resultado — {alvo}", box=box.SIMPLE_HEAVY, border_style=GOLD)
    t.add_column("Porta", style=GOLD, justify="right")
    t.add_column("Status", justify="center")
    t.add_column("Serviço")

    abertas = 0
    for port, open_ in resultados:
        if open_:
            abertas += 1
            status = f"[bold {GREEN}]ABERTA[/]"
        else:
            status = f"[dim]fechada[/]"
        t.add_row(str(port), status, COMMON_PORTS.get(port, "—"))

    console.print(t)
    console.print(f"\n[bold {GREEN}]{abertas}[/] porta(s) aberta(s) de {len(portas)}")

def ping(host: str = None, count: int = 4):
    section("PING", "𓊖")
    if not host:
        host = prompt("Host", "8.8.8.8")
    
    param = "-n" if os.name == "nt" else "-c"
    try:
        result = subprocess.run(
            ["ping", param, str(count), host],
            capture_output=True, text=True, timeout=15
        )
        console.print(result.stdout or result.stderr)
    except FileNotFoundError:
        error("Comando 'ping' não encontrado no sistema")
    except Exception as e:
        error(str(e))

def http_headers(url: str = None):
    section("HTTP HEADERS", "𓏛")
    if not url:
        url = prompt("URL", "https://httpbin.org/headers")
    
    if not url.startswith("http"):
        url = "https://" + url

    info(f"GET {url}")
    try:
        r = requests.get(url, timeout=10, allow_redirects=True)
        console.print(f"Status: [bold {GREEN}]{r.status_code}[/]")
        console.print(f"URL final: {r.url}")
        console.print()
        rows = [(k, v[:80]) for k, v in r.headers.items()]
        table_kv(rows)
    except Exception as e:
        error(f"Falha: {e}")

def menu_rede():
    while True:
        section("MÓDULO REDE", "𓊖")
        console.print("""
  [bold #2dd4bf]1[/]  Info de IP (local + público)
  [bold #2dd4bf]2[/]  DNS Lookup
  [bold #2dd4bf]3[/]  Port Scan
  [bold #2dd4bf]4[/]  Ping
  [bold #2dd4bf]5[/]  HTTP Headers
  [bold #2dd4bf]0[/]  Voltar
        """)
        op = prompt("Opção").strip()
        if op == "1":
            ip_info()
        elif op == "2":
            dns_lookup()
        elif op == "3":
            port_scan()
        elif op == "4":
            ping()
        elif op == "5":
            http_headers()
        elif op == "0":
            break
        else:
            error("Opção inválida")
