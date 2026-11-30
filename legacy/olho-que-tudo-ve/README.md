# 𓂀 WEDJAT v2.0 — O Olho que Tudo Vê

**Dashboard TUI de vigilância ancestral + canivete suíço hacker**

Roda 100% no terminal (GitHub Codespaces, Linux, WSL, macOS).

```
            ╭──────────────────╮
         ╭──╯                  ╰──╮
       ╭─╯      𓆙  𓆙  𓆙      ╰─╮
      ╱                            ╲
     │      ╭────────────────╮      │
     │      │     𓂀         │      │
     │      │   WEDJAT       │      │
     │      ╰────────────────╯      │
      ╲                            ╱
       ╰─╮                      ╭─╯
         ╰──╮                ╭──╯
            ╰──────────────────╯
```

## O que é

Um **dashboard interativo em terminal** inspirado em estética egípcia + cyber, com:

- Layout de painéis (sidebar + cards + terminal embutido)
- Atualização ao vivo de CPU / RAM / Disco
- Logo central com Ouroboros + Olho de Hórus
- Módulos: Sistema, Rede, Recon/OSINT, Criptografia, Ancestral
- Terminal interno com comandos
- Timeline de atividades
- Tema dark + gold + turquesa

Não chega no nível de um site gráfico (impossível no terminal puro), mas é o máximo que dá pra chegar com Textual + Rich.

## Instalação (Codespaces / Linux)

```bash
git clone <seu-repo>
cd olho-que-tudo-ve

pip install -r requirements.txt

python olho.py
```

## Atalhos

| Tecla | Ação |
|-------|------|
| `1` | Overview |
| `2` | System |
| `3` | Network |
| `4` | Crypto |
| `5` | Recon |
| `q` | Sair |
| `Ctrl+L` | Limpar terminal |

## Comandos do terminal interno

```
ajuda, clear, ip, scan, hash <texto>, sys, olho, ouro, sair
```

## Dependências

- `textual` — framework TUI
- `rich` — renderização rica
- `psutil` — métricas de sistema
- `requests` — APIs públicas (IP, WHOIS, GeoIP)

## Filosofia

> Conhecimento é poder.  
> E observar, é sobreviver.  
> — WEDJAT

𓂀 **O Olho que Tudo Vê** · 𓆙 **Ouroboros**
