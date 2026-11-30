# -*- coding: utf-8 -*-
"""Criptografia e encoding"""

import hashlib
import base64
import uuid
import secrets
import string
from pathlib import Path

from olho.ui.console import (
    section, table_kv, info, success, error, prompt, console
)
from olho.core.theme import GOLD, GREEN

def hash_text(texto: str = None):
    section("HASH", "𓋹")
    if not texto:
        texto = prompt("Texto")
    
    data = texto.encode("utf-8")
    rows = [
        ("MD5", hashlib.md5(data).hexdigest()),
        ("SHA-1", hashlib.sha1(data).hexdigest()),
        ("SHA-256", hashlib.sha256(data).hexdigest()),
        ("SHA-512", hashlib.sha512(data).hexdigest()),
        ("BLAKE2b", hashlib.blake2b(data).hexdigest()),
    ]
    table_kv(rows)

def hash_file(caminho: str = None):
    section("HASH DE ARQUIVO", "𓋹")
    if not caminho:
        caminho = prompt("Caminho do arquivo")
    
    path = Path(caminho)
    if not path.is_file():
        error("Arquivo não encontrado")
        return

    info(f"Calculando hashes de {path.name}...")
    h_md5 = hashlib.md5()
    h_sha1 = hashlib.sha1()
    h_sha256 = hashlib.sha256()

    with open(path, "rb") as f:
        while chunk := f.read(8192):
            h_md5.update(chunk)
            h_sha1.update(chunk)
            h_sha256.update(chunk)

    table_kv([
        ("Arquivo", str(path)),
        ("Tamanho", f"{path.stat().st_size} bytes"),
        ("MD5", h_md5.hexdigest()),
        ("SHA-1", h_sha1.hexdigest()),
        ("SHA-256", h_sha256.hexdigest()),
    ])
    success("Hashes calculados")

def base64_tool():
    section("BASE64", "𓋹")
    console.print("""
  [bold #2dd4bf]1[/]  Encode
  [bold #2dd4bf]2[/]  Decode
    """)
    op = prompt("Opção", "1")
    texto = prompt("Texto")
    try:
        if op == "1":
            result = base64.b64encode(texto.encode()).decode()
            console.print(f"\n[bold {GREEN}]{result}[/]")
        else:
            result = base64.b64decode(texto).decode()
            console.print(f"\n[bold {GREEN}]{result}[/]")
    except Exception as e:
        error(f"Erro: {e}")

def gerar_senha(tamanho: int = 20, simbolos: bool = True):
    section("GERADOR DE SENHA", "𓎛")
    if tamanho < 8:
        tamanho = 8
    alphabet = string.ascii_letters + string.digits
    if simbolos:
        alphabet += "!@#$%^&*()-_=+[]{}|;:,.<>?"
    
    senha = ''.join(secrets.choice(alphabet) for _ in range(tamanho))
    console.print(f"\n[bold {GREEN}]{senha}[/]\n")
    info(f"Tamanho: {tamanho} | Entropia aproximada alta")

def gerar_uuid():
    section("UUID", "𓏛")
    console.print(f"[bold {GREEN}]{uuid.uuid4()}[/]")

def analisar_senha(senha: str = None):
    section("ANÁLISE DE SENHA", "𓎛")
    if not senha:
        senha = prompt("Senha (não será salva)")
    
    score = 0
    tips = []
    
    if len(senha) >= 8: score += 1
    else: tips.append("Use pelo menos 8 caracteres")
    if len(senha) >= 12: score += 1
    if len(senha) >= 16: score += 1
    if any(c.isupper() for c in senha): score += 1
    else: tips.append("Adicione letras maiúsculas")
    if any(c.islower() for c in senha): score += 1
    else: tips.append("Adicione letras minúsculas")
    if any(c.isdigit() for c in senha): score += 1
    else: tips.append("Adicione números")
    if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in senha): score += 1
    else: tips.append("Adicione símbolos")

    RED = "#f87171"
    labels = {
        0: ("Muito fraca", RED),
        1: ("Fraca", RED),
        2: ("Fraca", RED),
        3: ("Razoável", "#fbbf24"),
        4: ("Boa", GREEN),
        5: ("Forte", GREEN),
        6: ("Muito forte", GREEN),
        7: ("Excelente", GREEN),
    }
    label, color = labels.get(score, ("?", GREEN))
    console.print(f"Força: [bold {color}]{label}[/] ({score}/7)")
    if tips:
        console.print("\nSugestões:")
        for t in tips:
            console.print(f"  • {t}")

def menu_crypto():
    while True:
        section("MÓDULO CRIPTOGRAFIA", "𓋹")
        console.print("""
  [bold #2dd4bf]1[/]  Hash de texto
  [bold #2dd4bf]2[/]  Hash de arquivo
  [bold #2dd4bf]3[/]  Base64 encode/decode
  [bold #2dd4bf]4[/]  Gerar senha forte
  [bold #2dd4bf]5[/]  Analisar senha
  [bold #2dd4bf]6[/]  Gerar UUID
  [bold #2dd4bf]0[/]  Voltar
        """)
        op = prompt("Opção").strip()
        if op == "1":
            hash_text()
        elif op == "2":
            hash_file()
        elif op == "3":
            base64_tool()
        elif op == "4":
            t = prompt("Tamanho", "20")
            gerar_senha(int(t) if t.isdigit() else 20)
        elif op == "5":
            analisar_senha()
        elif op == "6":
            gerar_uuid()
        elif op == "0":
            break
        else:
            error("Opção inválida")
