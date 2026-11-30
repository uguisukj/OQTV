# 𓂀 O OLHO QUE TUDO VÊ

**Terminal de Vigilância Ancestral — Canivete Suíço Hacker**

```
                    𓂀
    ╔══════════════════════════════════════════════════════╗
    ║           O   O L H O   Q U E   T U D O   V Ê        ║
    ║              Terminal de Vigilância Ancestral        ║
    ║                     WEDJAT  v1.0                     ║
    ╚══════════════════════════════════════════════════════╝
```

> *"Aquele que observa o que os outros não veem"*

Ferramenta completa de terminal com estética do **Egito Antigo** + **Ouroboros**, pensada para rodar em **GitHub Codespaces**, Linux, WSL ou qualquer terminal moderno.

---

## O que tem dentro

| Módulo | Ferramentas |
|--------|-------------|
| **Sistema** | Info do host, memória, disco, top processos |
| **Rede** | IP local/público, DNS lookup, Port Scan, Ping, HTTP Headers |
| **Recon / OSINT** | WHOIS, GeoIP, Reverse DNS, Tech Detect |
| **Criptografia** | Hash (MD5/SHA/BLAKE2), hash de arquivo, Base64, gerador e analisador de senha, UUID |
| **Ancestral** | Ouroboros, Olho de Hórus (Wedjat), tradutor hieróglifo, lore |

---

## Instalação (Codespaces / Linux)

```bash
# 1. Clone ou abra o repo no Codespace
git clone <seu-repo>
cd olho-que-tudo-ve

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Rode
python olho.py
```

Ou de forma modular:

```bash
python -m olho.main
```

---

## Dependências

- `rich` — interface rica no terminal
- `requests` — chamadas a APIs públicas
- `psutil` — informações de sistema

Tudo leve e compatível com Codespaces.

---

## Filosofia

Não é um framework de ataque.  
É um **canivete suíço de observação**.

O **Olho de Hórus (Wedjat)** representa proteção e percepção completa.  
O **Ouroboros** representa o ciclo eterno de olhar → compreender → voltar a olhar.

Use com responsabilidade.

---

## Estrutura

```
olho-que-tudo-ve/
├── olho.py                 # launcher
├── requirements.txt
├── README.md
└── olho/
    ├── main.py             # menu principal
    ├── core/
    │   └── theme.py        # cores
    ├── ui/
    │   ├── art.py          # banners + Ouroboros
    │   └── console.py      # helpers rich
    └── tools/
        ├── system.py
        ├── network.py
        ├── recon.py
        ├── crypto.py
        └── ancestral.py
```

---

𓂀 **O Olho que Tudo Vê** • 𓆙 **Ouroboros**
