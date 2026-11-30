# -*- coding: utf-8 -*-
"""
WEDJAT v2.0 — O Olho que Tudo Vê
Dashboard TUI completo (Textual)
"""

from __future__ import annotations

import asyncio
import hashlib
import platform
import socket
import time
from datetime import datetime
from pathlib import Path

import psutil
from rich.markup import escape
from rich.text import Text
from textual import work
from textual.app import App, ComposeResult
from textual.binding import Binding
from textual.containers import Container, Horizontal, Vertical, VerticalScroll
from textual.reactive import reactive
from textual.widgets import (
    Button,
    Footer,
    Header,
    Input,
    Label,
    RichLog,
    Select,
    Static,
    TabbedContent,
    TabPane,
)

# ─────────────────────────────────────────────
# CSS do tema (dark gold egyptian cyber)
# ─────────────────────────────────────────────
CSS = """
Screen {
    background: #050505;
    color: #d4d4c8;
}

Header {
    background: #0c0c08;
    color: #c9a227;
    text-style: bold;
    dock: top;
    height: 3;
    border-bottom: solid #3d3420;
}

Footer {
    background: #0c0c08;
    color: #8a7020;
    dock: bottom;
    height: 1;
}

#sidebar {
    width: 22;
    background: #0a0a07;
    border-right: solid #3d3420;
    padding: 1 0;
}

.nav-btn {
    width: 100%;
    background: transparent;
    color: #a09060;
    border: none;
    height: 3;
    content-align: left middle;
    padding-left: 2;
}

.nav-btn:hover {
    background: #1a1810;
    color: #e8c547;
}

.nav-btn.-active {
    background: #1a1810;
    color: #2dd4bf;
    border-left: solid #2dd4bf;
    text-style: bold;
}

#main {
    width: 1fr;
    padding: 1;
}

.card {
    background: #0c0c08;
    border: solid #3d3420;
    margin: 0 1 1 0;
    padding: 1;
    height: auto;
}

.card-title {
    color: #c9a227;
    text-style: bold;
    margin-bottom: 1;
}

.gold { color: #c9a227; }
.turq { color: #2dd4bf; }
.green { color: #4ade80; }
.dim { color: #666655; }
.amber { color: #fbbf24; }

#logo-area {
    height: 18;
    content-align: center middle;
    background: #080806;
    border: solid #3d3420;
    margin-bottom: 1;
}

#stats-row {
    height: 12;
    margin-bottom: 1;
}

#sys-card, #net-card, #hash-card, #log-card {
    width: 1fr;
}

#terminal-area {
    height: 14;
    border: solid #3d3420;
    background: #080806;
}

#term-log {
    height: 1fr;
    background: #080806;
    border: none;
    scrollbar-size: 1 1;
}

#term-input {
    dock: bottom;
    background: #0c0c08;
    border-top: solid #3d3420;
    padding: 0 1;
}

Input {
    background: #12120c;
    border: solid #3d3420;
    color: #e8c547;
}

Input:focus {
    border: solid #c9a227;
}

Button {
    background: #1a1810;
    color: #c9a227;
    border: solid #3d3420;
    min-width: 12;
}

Button:hover {
    background: #2a2418;
    color: #e8c547;
    border: solid #c9a227;
}

Select {
    background: #12120c;
    border: solid #3d3420;
    color: #d4d4c8;
}

#activity-log {
    height: 1fr;
    background: #080806;
    border: none;
}

.gauge {
    height: 1;
    margin: 0 0 1 0;
}

.hidden {
    display: none;
}
"""

# ─────────────────────────────────────────────
# Widgets auxiliares
# ─────────────────────────────────────────────

class NavButton(Button):
    def __init__(self, label: str, view: str, **kwargs):
        super().__init__(label, **kwargs)
        self.view = view
        self.add_class("nav-btn")


class Gauge(Static):
    """Barra simples de porcentagem"""
    value = reactive(0.0)
    label = reactive("")

    def __init__(self, label: str = "", **kwargs):
        super().__init__(**kwargs)
        self.label = label

    def render(self) -> Text:
        pct = max(0, min(100, self.value))
        filled = int(pct / 5)
        bar = "█" * filled + "░" * (20 - filled)
        color = "#4ade80" if pct < 60 else "#fbbf24" if pct < 85 else "#f87171"
        return Text.from_markup(
            f"[bold #c9a227]{self.label:4}[/] [{color}]{bar}[/] {pct:5.1f}%"
        )


class LogoPanel(Static):
    def render(self) -> Text:
        return Text.from_markup("""
[bold #c9a227]
            ╭──────────────────╮
         ╭──╯                  ╰──╮
       ╭─╯      𓆙  𓆙  𓆙      ╰─╮
      ╱                            ╲
     │      ╭────────────────╮      │
     │      │                │      │
     │      │     𓂀         │      │
     │      │   WEDJAT       │      │
     │      │                │      │
     │      ╰────────────────╯      │
      ╲                            ╱
       ╰─╮                      ╭─╯
         ╰──╮                ╭──╯
            ╰──────────────────╯
[/]
[bold #c9a227]          O Olho que Tudo Vê[/]
[dim]     Observar  ·  Analisar  ·  Proteger[/]
""")


# ─────────────────────────────────────────────
# App principal
# ─────────────────────────────────────────────

class WedjatApp(App):
    CSS = CSS
    TITLE = "WEDJAT v2.0 — O Olho que Tudo Vê"
    BINDINGS = [
        Binding("q", "quit", "Sair", priority=True),
        Binding("1", "show_overview", "Overview"),
        Binding("2", "show_system", "System"),
        Binding("3", "show_network", "Network"),
        Binding("4", "show_crypto", "Crypto"),
        Binding("5", "show_recon", "Recon"),
        Binding("ctrl+l", "clear_term", "Limpar Term"),
    ]

    cpu = reactive(0.0)
    ram = reactive(0.0)
    disk = reactive(0.0)
    uptime_str = reactive("—")
    local_ip = reactive("—")
    public_ip = reactive("—")
    hostname = reactive("—")
    current_view = reactive("overview")

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)

        with Horizontal():
            # ── Sidebar ──
            with Vertical(id="sidebar"):
                yield Label("  𓂀  WEDJAT", classes="gold")
                yield Label("")
                yield NavButton("  👁  Overview", "overview", id="nav-overview")
                yield NavButton("  🖥  System", "system", id="nav-system")
                yield NavButton("  🌐  Network", "network", id="nav-network")
                yield NavButton("  🎯  Recon", "recon", id="nav-recon")
                yield NavButton("  🔒  Crypto", "crypto", id="nav-crypto")
                yield NavButton("  𓆙  Ancestral", "ancestral", id="nav-ancestral")
                yield Label("")
                yield Label("  [dim]q = sair[/]")

            # ── Main content ──
            with Vertical(id="main"):
                # Overview (default)
                with Vertical(id="view-overview"):
                    yield LogoPanel(id="logo-area")
                    with Horizontal(id="stats-row"):
                        with Vertical(classes="card", id="sys-card"):
                            yield Label("𓃭  Sistema", classes="card-title")
                            yield Static(id="sys-info")
                            yield Gauge("CPU", id="gauge-cpu")
                            yield Gauge("RAM", id="gauge-ram")
                            yield Gauge("DISK", id="gauge-disk")
                        with Vertical(classes="card", id="net-card"):
                            yield Label("𓊖  Rede", classes="card-title")
                            yield Static(id="net-info")
                        with Vertical(classes="card", id="hash-card"):
                            yield Label("𓋹  Hash Rápido", classes="card-title")
                            yield Input(placeholder="texto para hashear...", id="hash-input")
                            yield Select(
                                [("SHA-256", "sha256"), ("SHA-1", "sha1"), ("MD5", "md5"), ("BLAKE2b", "blake2b")],
                                value="sha256",
                                id="hash-algo",
                            )
                            yield Button("Calcular", id="btn-hash", variant="primary")
                            yield Static(id="hash-result", classes="green")

                    with Horizontal():
                        with Vertical(classes="card", id="log-card"):
                            yield Label("𓏛  Timeline", classes="card-title")
                            yield RichLog(id="activity-log", markup=True, highlight=True)
                        with Vertical(id="terminal-area"):
                            yield Label("  𓁹  Terminal — WEDJAT", classes="card-title")
                            yield RichLog(id="term-log", markup=True)
                            yield Input(placeholder="comando (ajuda, scan, ip, hash, clear...)", id="term-input")

                # Other views (hidden by default)
                with Vertical(id="view-system", classes="hidden"):
                    yield Label("𓃭  Módulo Sistema", classes="card-title")
                    yield Static(id="system-detail")
                    yield Button("Atualizar", id="btn-sys-refresh")

                with Vertical(id="view-network", classes="hidden"):
                    yield Label("𓊖  Módulo Rede", classes="card-title")
                    yield Static(id="network-detail")
                    yield Button("Scan Portas Localhost", id="btn-scan")
                    yield Button("Atualizar IPs", id="btn-ip-refresh")
                    yield RichLog(id="scan-log", markup=True)

                with Vertical(id="view-crypto", classes="hidden"):
                    yield Label("𓋹  Módulo Criptografia", classes="card-title")
                    yield Input(placeholder="Texto ou caminho de arquivo", id="crypto-input")
                    yield Select(
                        [("SHA-256", "sha256"), ("SHA-512", "sha512"), ("MD5", "md5"), ("Base64 Encode", "b64e"), ("Base64 Decode", "b64d")],
                        value="sha256",
                        id="crypto-algo",
                    )
                    yield Button("Executar", id="btn-crypto")
                    yield Static(id="crypto-result")

                with Vertical(id="view-recon", classes="hidden"):
                    yield Label("𓂋  Módulo Recon / OSINT", classes="card-title")
                    yield Input(placeholder="domínio ou IP", id="recon-input")
                    yield Button("WHOIS", id="btn-whois")
                    yield Button("GeoIP", id="btn-geo")
                    yield Button("DNS", id="btn-dns")
                    yield RichLog(id="recon-log", markup=True)

                with Vertical(id="view-ancestral", classes="hidden"):
                    yield Label("𓆙  Módulo Ancestral", classes="card-title")
                    yield Static(id="ancestral-content")
                    yield Button("Mostrar Ouroboros", id="btn-ouro")
                    yield Button("Olho de Hórus", id="btn-eye")
                    yield Button("Lore", id="btn-lore")

        yield Footer()

    def on_mount(self) -> None:
        self.query_one("#nav-overview").add_class("-active")
        self.hide_all_views()
        self.query_one("#view-overview").remove_class("hidden")

        # Initial data
        self.hostname = socket.gethostname()
        try:
            self.local_ip = socket.gethostbyname(self.hostname)
        except Exception:
            self.local_ip = "N/A"

        self.log_activity("Sistema carregado com sucesso.")
        self.term_print("[bold #4ade80]WEDJAT v2.0[/] iniciado. Digite [bold]ajuda[/] para comandos.")
        self.update_stats()
        self.set_interval(2.0, self.update_stats)
        self.fetch_public_ip()

    def hide_all_views(self) -> None:
        for vid in ("overview", "system", "network", "crypto", "recon", "ancestral"):
            try:
                self.query_one(f"#view-{vid}").add_class("hidden")
            except Exception:
                pass
        for btn in self.query("NavButton"):
            btn.remove_class("-active")

    def show_view(self, name: str) -> None:
        self.hide_all_views()
        self.query_one(f"#view-{name}").remove_class("hidden")
        try:
            self.query_one(f"#nav-{name}").add_class("-active")
        except Exception:
            pass
        self.current_view = name
        self.log_activity(f"Módulo [bold]{name}[/] ativado.")

    def action_show_overview(self) -> None:
        self.show_view("overview")

    def action_show_system(self) -> None:
        self.show_view("system")
        self.refresh_system_detail()

    def action_show_network(self) -> None:
        self.show_view("network")

    def action_show_crypto(self) -> None:
        self.show_view("crypto")

    def action_show_recon(self) -> None:
        self.show_view("recon")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        bid = event.button.id or ""
        if isinstance(event.button, NavButton):
            self.show_view(event.button.view)
            if event.button.view == "system":
                self.refresh_system_detail()
            elif event.button.view == "ancestral":
                self.show_ancestral_default()
            return

        if bid == "btn-hash":
            self.do_hash()
        elif bid == "btn-sys-refresh":
            self.refresh_system_detail()
        elif bid == "btn-scan":
            self.run_port_scan()
        elif bid == "btn-ip-refresh":
            self.fetch_public_ip()
            self.update_net_info()
        elif bid == "btn-crypto":
            self.do_crypto()
        elif bid == "btn-whois":
            self.do_whois()
        elif bid == "btn-geo":
            self.do_geo()
        elif bid == "btn-dns":
            self.do_dns()
        elif bid == "btn-ouro":
            self.show_ouroboros()
        elif bid == "btn-eye":
            self.show_eye()
        elif bid == "btn-lore":
            self.show_lore()

    def on_input_submitted(self, event: Input.Submitted) -> None:
        if event.input.id == "term-input":
            cmd = event.value.strip()
            event.input.value = ""
            self.handle_term_command(cmd)
        elif event.input.id == "hash-input":
            self.do_hash()

    # ── Stats live ──
    def update_stats(self) -> None:
        self.cpu = psutil.cpu_percent(interval=None)
        self.ram = psutil.virtual_memory().percent
        try:
            self.disk = psutil.disk_usage("/").percent
        except Exception:
            self.disk = 0.0

        boot = datetime.fromtimestamp(psutil.boot_time())
        delta = datetime.now() - boot
        h, rem = divmod(int(delta.total_seconds()), 3600)
        m, s = divmod(rem, 60)
        self.uptime_str = f"{h}h {m:02d}m"

        # Update gauges
        try:
            self.query_one("#gauge-cpu", Gauge).value = self.cpu
            self.query_one("#gauge-ram", Gauge).value = self.ram
            self.query_one("#gauge-disk", Gauge).value = self.disk
        except Exception:
            pass

        self.update_sys_info()
        self.update_net_info()

        # Header subtitle
        self.sub_title = f"CPU {self.cpu:.0f}%  ·  RAM {self.ram:.0f}%  ·  DISK {self.disk:.0f}%"

    def update_sys_info(self) -> None:
        try:
            widget = self.query_one("#sys-info", Static)
            widget.update(
                f"[dim]SO:[/] {platform.system()} {platform.release()}\n"
                f"[dim]Arch:[/] {platform.machine()}\n"
                f"[dim]Uptime:[/] {self.uptime_str}\n"
                f"[dim]User:[/] {psutil.Process().username() if hasattr(psutil.Process(), 'username') else '—'}\n"
                f"[dim]Host:[/] {self.hostname}"
            )
        except Exception:
            pass

    def update_net_info(self) -> None:
        try:
            widget = self.query_one("#net-info", Static)
            widget.update(
                f"[dim]Status:[/] [bold #4ade80]Online[/]\n"
                f"[dim]IP Local:[/] {self.local_ip}\n"
                f"[dim]IP Público:[/] {self.public_ip}\n"
                f"[dim]DNS:[/] 1.1.1.1"
            )
        except Exception:
            pass

    @work(exclusive=True, thread=True)
    def fetch_public_ip(self) -> None:
        try:
            import requests
            r = requests.get("https://api.ipify.org?format=json", timeout=4)
            ip = r.json().get("ip", "—")
            self.public_ip = ip
            self.call_from_thread(self.log_activity, f"IP público: {ip}")
        except Exception:
            self.public_ip = "indisponível"

    def log_activity(self, msg: str) -> None:
        try:
            log = self.query_one("#activity-log", RichLog)
            ts = datetime.now().strftime("%H:%M:%S")
            log.write(f"[dim]{ts}[/]  {msg}")
        except Exception:
            pass

    def term_print(self, msg: str) -> None:
        try:
            log = self.query_one("#term-log", RichLog)
            log.write(msg)
        except Exception:
            pass

    def action_clear_term(self) -> None:
        try:
            self.query_one("#term-log", RichLog).clear()
        except Exception:
            pass

    # ── Hash ──
    def do_hash(self) -> None:
        try:
            text = self.query_one("#hash-input", Input).value
            algo = self.query_one("#hash-algo", Select).value
            if not text:
                return
            data = text.encode()
            if algo == "sha256":
                h = hashlib.sha256(data).hexdigest()
            elif algo == "sha1":
                h = hashlib.sha1(data).hexdigest()
            elif algo == "md5":
                h = hashlib.md5(data).hexdigest()
            else:
                h = hashlib.blake2b(data).hexdigest()
            self.query_one("#hash-result", Static).update(f"[bold #4ade80]{h}[/]")
            self.log_activity(f"Hash {algo.upper()} calculado.")
        except Exception as e:
            self.log_activity(f"[red]Erro hash: {e}[/]")

    # ── System detail ──
    def refresh_system_detail(self) -> None:
        mem = psutil.virtual_memory()
        try:
            disk = psutil.disk_usage("/")
            disk_str = f"{disk.used/1024**3:.1f}/{disk.total/1024**3:.1f} GB ({disk.percent}%)"
        except Exception:
            disk_str = "—"

        text = (
            f"[bold #c9a227]Sistema Operacional[/]\n"
            f"  {platform.system()} {platform.release()} ({platform.machine()})\n"
            f"  Python {platform.python_version()}\n\n"
            f"[bold #c9a227]Recursos[/]\n"
            f"  CPU: {psutil.cpu_percent()}%  ({psutil.cpu_count()} cores)\n"
            f"  RAM: {mem.used/1024**3:.1f}/{mem.total/1024**3:.1f} GB ({mem.percent}%)\n"
            f"  Disco: {disk_str}\n\n"
            f"[bold #c9a227]Uptime[/]  {self.uptime_str}\n"
            f"[bold #c9a227]Hostname[/]  {self.hostname}"
        )
        try:
            self.query_one("#system-detail", Static).update(text)
        except Exception:
            pass

    # ── Port scan ──
    @work(exclusive=True, thread=True)
    def run_port_scan(self) -> None:
        ports = [22, 80, 443, 3306, 5432, 8080, 8443, 25, 53, 3389]
        self.call_from_thread(self._scan_log, "[bold #c9a227]Iniciando scan em 127.0.0.1...[/]")
        open_ports = []
        for p in ports:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.3)
            try:
                if sock.connect_ex(("127.0.0.1", p)) == 0:
                    open_ports.append(p)
                    self.call_from_thread(self._scan_log, f"[green]  {p:5}  ABERTA[/]")
                else:
                    self.call_from_thread(self._scan_log, f"[dim]  {p:5}  fechada[/]")
            except Exception:
                pass
            finally:
                sock.close()
        self.call_from_thread(self._scan_log, f"\n[bold]{len(open_ports)} porta(s) aberta(s)[/]")
        self.call_from_thread(self.log_activity, f"Scan concluído: {len(open_ports)} abertas")

    def _scan_log(self, msg: str) -> None:
        try:
            self.query_one("#scan-log", RichLog).write(msg)
        except Exception:
            pass

    # ── Crypto ──
    def do_crypto(self) -> None:
        text = self.query_one("#crypto-input", Input).value
        algo = self.query_one("#crypto-algo", Select).value
        if not text:
            return
        try:
            if algo == "b64e":
                import base64
                result = base64.b64encode(text.encode()).decode()
            elif algo == "b64d":
                import base64
                result = base64.b64decode(text).decode()
            else:
                data = text.encode()
                fn = getattr(hashlib, algo)
                result = fn(data).hexdigest()
            self.query_one("#crypto-result", Static).update(f"[bold #4ade80]{result}[/]")
            self.log_activity(f"Crypto {algo} executado.")
        except Exception as e:
            self.query_one("#crypto-result", Static).update(f"[red]Erro: {e}[/]")

    # ── Recon ──
    @work(exclusive=True, thread=True)
    def do_whois(self) -> None:
        domain = self.query_one("#recon-input", Input).value.strip() or "example.com"
        self.call_from_thread(self._recon_log, f"[bold]WHOIS {domain}[/]")
        try:
            import requests
            r = requests.get(f"https://api.whois.vu/?q={domain}", timeout=8)
            data = r.json()
            for k, v in list(data.items())[:12]:
                if v:
                    self.call_from_thread(self._recon_log, f"  [dim]{k}:[/] {v}")
            self.call_from_thread(self.log_activity, f"WHOIS {domain} concluído")
        except Exception as e:
            self.call_from_thread(self._recon_log, f"[red]Falha: {e}[/]")

    @work(exclusive=True, thread=True)
    def do_geo(self) -> None:
        target = self.query_one("#recon-input", Input).value.strip()
        self.call_from_thread(self._recon_log, "[bold]GeoIP...[/]")
        try:
            import requests
            if not target:
                r = requests.get("https://ipapi.co/json/", timeout=6)
            else:
                r = requests.get(f"https://ipapi.co/{target}/json/", timeout=6)
            data = r.json()
            for k in ("ip", "city", "region", "country_name", "org", "timezone"):
                if data.get(k):
                    self.call_from_thread(self._recon_log, f"  [dim]{k}:[/] {data[k]}")
            self.call_from_thread(self.log_activity, "GeoIP concluído")
        except Exception as e:
            self.call_from_thread(self._recon_log, f"[red]Falha: {e}[/]")

    @work(exclusive=True, thread=True)
    def do_dns(self) -> None:
        host = self.query_one("#recon-input", Input).value.strip() or "google.com"
        self.call_from_thread(self._recon_log, f"[bold]DNS {host}[/]")
        try:
            ips = socket.getaddrinfo(host, None)
            seen = set()
            for item in ips:
                ip = item[4][0]
                if ip not in seen:
                    seen.add(ip)
                    self.call_from_thread(self._recon_log, f"  → {ip}")
            self.call_from_thread(self.log_activity, f"DNS {host} resolvido")
        except Exception as e:
            self.call_from_thread(self._recon_log, f"[red]Falha: {e}[/]")

    def _recon_log(self, msg: str) -> None:
        try:
            self.query_one("#recon-log", RichLog).write(msg)
        except Exception:
            pass

    # ── Ancestral ──
    def show_ancestral_default(self) -> None:
        self.query_one("#ancestral-content", Static).update(
            "[bold #c9a227]Módulo Ancestral[/]\n\n"
            "Escolha uma opção abaixo para ver o Ouroboros,\n"
            "o Olho de Hórus ou a lore do projeto."
        )

    def show_ouroboros(self) -> None:
        art = """[bold #c9a227]
            ╭──────────────────╮
         ╭──╯                  ╰──╮
       ╭─╯                        ╰─╮
      ╱          𓆙  OUROBOROS  𓆙     ╲
     │                                │
     │      A serpente que devora     │
     │      a própria cauda.          │
     │      Ciclo eterno.             │
     │      Observar → Compreender    │
     │      → Retornar → Observar.    │
      ╲                              ╱
       ╰─╮                        ╭─╯
         ╰──╮                  ╭──╯
            ╰──────────────────╯
[/]"""
        self.query_one("#ancestral-content", Static).update(art)
        self.log_activity("Ouroboros invocado.")

    def show_eye(self) -> None:
        art = """[bold #c9a227]
                 𓂀
            ╭─────────────╮
            │  OLHO DE    │
            │  HÓRUS      │
            │  (WEDJAT)   │
            ╰─────────────╯

  Símbolo de proteção, poder e
  percepção completa.
  O olho que foi ferido e restaurado.
[/]"""
        self.query_one("#ancestral-content", Static).update(art)
        self.log_activity("Olho de Hórus revelado.")

    def show_lore(self) -> None:
        text = """[bold #c9a227]LORE — O OLHO QUE TUDO VÊ[/]

Não é o olho da conspiração moderna.
É o [bold]Wedjat[/] — o olho que foi ferido e restaurado.
É o [bold]Ouroboros[/] — o ciclo que se fecha sobre si.

Este terminal é um canivete suíço de observação.
Ele não "hackeia" o mundo.
Ele [italic]olha[/] para o mundo e mostra o que está ali.

[bold]Ver com clareza é o primeiro ato de poder.[/]
"""
        self.query_one("#ancestral-content", Static).update(text)

    # ── Terminal commands ──
    def handle_term_command(self, raw: str) -> None:
        if not raw:
            return
        self.term_print(f"[bold #2dd4bf]WEDJAT >[/] {escape(raw)}")
        parts = raw.split(maxsplit=1)
        cmd = parts[0].lower()
        arg = parts[1] if len(parts) > 1 else ""

        if cmd in ("ajuda", "help", "?"):
            self.term_print(
                "[bold #c9a227]Comandos:[/]\n"
                "  ajuda, clear, ip, scan, hash <texto>, sys, geo, whois <dom>\n"
                "  olho, ouro, sair"
            )
        elif cmd in ("clear", "limpar"):
            self.action_clear_term()
        elif cmd == "ip":
            self.term_print(f"Local: {self.local_ip}  |  Público: {self.public_ip}")
        elif cmd == "scan":
            self.term_print("[dim]Iniciando scan... (veja módulo Network)[/]")
            self.show_view("network")
            self.run_port_scan()
        elif cmd == "hash":
            if arg:
                h = hashlib.sha256(arg.encode()).hexdigest()
                self.term_print(f"[green]{h}[/]")
            else:
                self.term_print("Uso: hash <texto>")
        elif cmd == "sys":
            self.term_print(
                f"CPU {self.cpu:.0f}%  RAM {self.ram:.0f}%  DISK {self.disk:.0f}%  Uptime {self.uptime_str}"
            )
        elif cmd == "olho":
            self.term_print("[bold #c9a227]𓂀  O Olho que Tudo Vê está aberto.[/]")
        elif cmd == "ouro":
            self.term_print("[bold #c9a227]𓆙  O ciclo continua.[/]")
        elif cmd in ("sair", "exit", "quit"):
            self.exit()
        else:
            self.term_print(f"[red]Comando desconhecido:[/] {cmd}")


def run():
    app = WedjatApp()
    app.run()


if __name__ == "__main__":
    run()
