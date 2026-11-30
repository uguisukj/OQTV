# -*- coding: utf-8 -*-
"""Recon e OSINT leve (APIs públicas)"""

import json
import socket
import requests

from olho.ui.console import (
    section, table_kv, info, success, warn, error, prompt, console
)
from olho.core.theme import GOLD, GREEN

def whois_lookup(domain: str = None):
    section("WHOIS", "𓂋")
    if not domain:
        domain = prompt("Domínio", "example.com")
    
    info(f"Consultando {domain}...")
    try:
        # API pública simples
        r = requests.get(f"https://api.whois.vu/?q={domain}", timeout=10)
        data = r.json()
        rows = []
        for k, v in data.items():
            if v and str(v).strip():
                rows.append((str(k), str(v)[:90]))
        if rows:
            table_kv(rows)
            success("Consulta concluída")
        else:
            warn("Resposta vazia da API")
    except Exception as e:
        warn(f"API falhou ({e}). Tentando só DNS...")
        try:
            ip = socket.gethostbyname(domain)
            table_kv([("Domínio", domain), ("IP", ip)])
        except Exception as e2:
            error(str(e2))

def geoip(ip: str = None):
    section("GEOIP / LOCALIZAÇÃO", "𓈖")
    if not ip:
        # pega o IP público primeiro
        try:
            r = requests.get("https://api.ipify.org?format=json", timeout=5)
            ip = r.json()["ip"]
            info(f"Usando seu IP público: {ip}")
        except:
            ip = prompt("IP", "8.8.8.8")

    info(f"Consultando {ip}...")
    try:
        r = requests.get(f"https://ipapi.co/{ip}/json/", timeout=8)
        data = r.json()
        if data.get("error"):
            error(data.get("reason", "Erro na API"))
            return

        rows = [
            ("IP", data.get("ip")),
            ("Cidade", data.get("city")),
            ("Região", data.get("region")),
            ("País", f"{data.get('country_name')} ({data.get('country_code')})"),
            ("CEP", data.get("postal")),
            ("Latitude", str(data.get("latitude"))),
            ("Longitude", str(data.get("longitude"))),
            ("ASN / Org", data.get("org")),
            ("Timezone", data.get("timezone")),
            ("Moeda", data.get("currency")),
        ]
        table_kv([(k, v) for k, v in rows if v])
        success("Localização obtida")
    except Exception as e:
        error(f"Falha: {e}")

def reverse_dns(ip: str = None):
    section("REVERSE DNS", "𓁹")
    if not ip:
        ip = prompt("IP", "8.8.8.8")
    try:
        host, aliases, ips = socket.gethostbyaddr(ip)
        table_kv([
            ("IP", ip),
            ("Hostname", host),
            ("Aliases", ", ".join(aliases) if aliases else "—"),
        ])
        success("Resolvido")
    except Exception as e:
        error(f"Não encontrado: {e}")

def tech_detect(url: str = None):
    section("TECH DETECT (básico)", "𓏛")
    if not url:
        url = prompt("URL", "https://example.com")
    if not url.startswith("http"):
        url = "https://" + url

    info(f"Analisando {url}...")
    try:
        r = requests.get(url, timeout=10, allow_redirects=True)
        headers = {k.lower(): v for k, v in r.headers.items()}

        techs = []
        if "server" in headers:
            techs.append(("Server", headers["server"]))
        if "x-powered-by" in headers:
            techs.append(("X-Powered-By", headers["x-powered-by"]))
        if "x-generator" in headers:
            techs.append(("Generator", headers["x-generator"]))
        if "cf-ray" in headers:
            techs.append(("CDN", "Cloudflare"))
        if "x-github-request-id" in headers:
            techs.append(("Host", "GitHub"))
        if "x-served-by" in headers:
            techs.append(("Served-By", headers["x-served-by"]))

        # Cookies simples
        if r.cookies:
            techs.append(("Cookies", str(len(r.cookies))))

        if techs:
            table_kv(techs)
        else:
            warn("Poucos indícios encontrados nos headers")

        console.print(f"\nStatus: [bold {GREEN}]{r.status_code}[/] | Tamanho: {len(r.content)} bytes")
    except Exception as e:
        error(str(e))

def menu_recon():
    while True:
        section("MÓDULO RECON / OSINT", "𓂋")
        console.print("""
  [bold #2dd4bf]1[/]  WHOIS
  [bold #2dd4bf]2[/]  GeoIP / Localização
  [bold #2dd4bf]3[/]  Reverse DNS
  [bold #2dd4bf]4[/]  Tech Detect (headers)
  [bold #2dd4bf]0[/]  Voltar
        """)
        op = prompt("Opção").strip()
        if op == "1":
            whois_lookup()
        elif op == "2":
            geoip()
        elif op == "3":
            reverse_dns()
        elif op == "4":
            tech_detect()
        elif op == "0":
            break
        else:
            error("Opção inválida")
