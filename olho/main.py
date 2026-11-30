# -*- coding: utf-8 -*-
"""
O OLHO QUE TUDO VÊ
Canivete Suíço de Vigilância Ancestral
"""

import sys
from datetime import datetime

from olho.ui.console import clear, banner, section, prompt, error, console, success
from olho.ui.art import BANNER_FULL, SMALL_BANNER, MENU_HEADER
from olho.core.theme import GOLD, TURQUOISE, DIM

from olho.tools.system import menu_sistema
from olho.tools.network import menu_rede
from olho.tools.recon import menu_recon
from olho.tools.crypto import menu_crypto
from olho.tools.ancestral import menu_ancestral


def mostrar_menu():
    console.print(MENU_HEADER)
    console.print(f"""
  [bold {TURQUOISE}]1[/]  𓃭  Sistema          [dim]info, memória, disco, processos[/]
  [bold {TURQUOISE}]2[/]  𓊖  Rede             [dim]IP, DNS, port scan, ping, headers[/]
  [bold {TURQUOISE}]3[/]  𓂋  Recon / OSINT    [dim]whois, geoip, reverse, tech detect[/]
  [bold {TURQUOISE}]4[/]  𓋹  Criptografia     [dim]hashes, base64, senhas, UUID[/]
  [bold {TURQUOISE}]5[/]  𓆙  Ancestral        [dim]Ouroboros, Olho de Hórus, hieróglifos[/]
  [bold {TURQUOISE}]0[/]  𓁹  Sair
""")


def main():
    clear()
    banner(BANNER_FULL)
    console.print(f"[dim]Sessão iniciada em {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}[/]")
    console.print(f"[dim]Ambiente: GitHub Codespaces / Linux / Terminal[/]\n")

    while True:
        mostrar_menu()
        try:
            op = prompt("Escolha").strip()
        except (KeyboardInterrupt, EOFError):
            console.print("\n")
            break

        if op == "1":
            menu_sistema()
        elif op == "2":
            menu_rede()
        elif op == "3":
            menu_recon()
        elif op == "4":
            menu_crypto()
        elif op == "5":
            menu_ancestral()
        elif op == "0":
            console.print(f"\n[bold {GOLD}]𓂀  O Olho se fecha. O ciclo continua.  𓆙[/]\n")
            break
        else:
            error("Opção inválida. Escolha de 0 a 5.")


if __name__ == "__main__":
    main()
