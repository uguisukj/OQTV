# -*- coding: utf-8 -*-
"""Ferramentas ancestrais / temáticas"""

from olho.ui.console import section, info, console, prompt
from olho.ui.art import OUROBOROS, OUROBOROS_CLASSIC, EYE
from olho.core.theme import GOLD, TURQUOISE

HIERO_MAP = {
    'a': '𓄿', 'b': '𓃀', 'c': '𓎡', 'd': '𓂧', 'e': '𓇋', 'f': '𓆑',
    'g': '𓎼', 'h': '𓉔', 'i': '𓇋', 'j': '𓆓', 'k': '𓎡', 'l': '𓃭',
    'm': '𓅓', 'n': '𓈖', 'o': '𓍯', 'p': '𓊪', 'q': '𓈎', 'r': '𓂋',
    's': '𓋴', 't': '𓏏', 'u': '𓅱', 'v': '𓆑', 'w': '𓅱', 'x': '𓐍',
    'y': '𓇌', 'z': '𓊃', ' ': ' ',
    'á': '𓄿', 'é': '𓇋', 'í': '𓇋', 'ó': '𓍯', 'ú': '𓅱',
}

def mostrar_ouroboros():
    section("OUROBOROS", "𓆙")
    console.print(OUROBOROS_CLASSIC)
    console.print()
    console.print(f"[bold {GOLD}]Ouroboros[/] — a serpente que devora a própria cauda.")
    console.print("[dim]Símbolo do eterno retorno, do ciclo que não tem fim, da unidade de começo e fim. No contexto do Olho, representa a vigilância que se alimenta de si mesma:[/]")
    console.print("[italic]observar, compreender, retornar, observar novamente.[/]")

def mostrar_olho():
    section("OLHO DE HÓRUS (WEDJAT)", "𓂀")
    console.print(EYE)
    console.print()
    console.print(f"[bold {GOLD}]Wedjat[/] — o Olho de Hórus.")
    console.print("[dim]Símbolo de proteção, poder real, saúde e percepção completa. Cada parte do olho antigo correspondia a uma fração matemática. Aqui ele representa a capacidade de ver além do óbvio.[/]")

def hieroglifo(texto: str = None):
    section("CÓDIGO ANCESTRAL", "𓂋")
    if not texto:
        texto = prompt("Texto para traduzir")
    
    resultado = ''.join(HIERO_MAP.get(c.lower(), c) for c in texto)
    console.print()
    console.print(f"[bold {GOLD}]{resultado}[/]")
    console.print()
    info("Tradução aproximada (alfabeto → hieróglifos fonéticos)")

def lore():
    section("LORE", "𓁹")
    console.print(f"""
[bold {GOLD}]O OLHO QUE TUDO VÊ[/]

Não é o olho da conspiração moderna.
É o Wedjat — o olho que foi ferido e restaurado.
É o Ouroboros — o ciclo que se fecha sobre si.

Este terminal é um canivete suíço de observação.
Ele não "hackeia" o mundo.
Ele [italic]olha[/] para o mundo e mostra o que está ali.

Ferramentas de rede, de sistema, de criptografia, de recon —
todas a serviço de uma ideia antiga:

[bold]Ver com clareza é o primeiro ato de poder.[/]
""")

def menu_ancestral():
    while True:
        section("MÓDULO ANCESTRAL", "𓆙")
        console.print("""
  [bold #2dd4bf]1[/]  Mostrar Ouroboros
  [bold #2dd4bf]2[/]  Mostrar Olho de Hórus
  [bold #2dd4bf]3[/]  Tradutor Hieróglifo
  [bold #2dd4bf]4[/]  Lore do projeto
  [bold #2dd4bf]0[/]  Voltar
        """)
        op = prompt("Opção").strip()
        if op == "1":
            mostrar_ouroboros()
        elif op == "2":
            mostrar_olho()
        elif op == "3":
            hieroglifo()
        elif op == "4":
            lore()
        elif op == "0":
            break
        else:
            from olho.ui.console import error
            error("Opção inválida")
