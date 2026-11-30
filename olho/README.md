# 𓂀 WEDJAT v3.0 — O Olho que Tudo Vê

WEDJAT é um **aplicativo desktop de janela própria**, inspirado no painel cyber-egípcio enviado. Não usa um terminal como interface visual: a interface é gráfica e o terminal não fica embutido como tela principal.

## Recursos incluídos nesta versão

- Dashboard preto / ouro / turquesa com animação de selo, relógio e timeline.
- Métricas reais do computador onde o aplicativo desktop está executando (CPU, RAM, disco, sistema, arquitetura, uptime e hostname).
- Hash SHA-256, SHA-512, SHA3-256, SHA3-512, MD5 e SHA-1.
- DNS lookup.
- Verificação de uma porta TCP **somente em 127.0.0.1**.
- Base64 encode/decode, UUID v4 e estatísticas de texto.
- Registro de atividades na interface.

## Rodar como aplicativo desktop

O Codespaces é uma máquina Linux remota. Para ter uma **janela de aplicativo nativa no seu computador**, clone o repositório privado no seu computador e rode o cliente local:

### Windows

1. Instale Python 3.11+.
2. Abra PowerShell nesta pasta.
3. Execute:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

O WEDJAT abre em janela própria. O terminal serve apenas para iniciar o programa; não é a interface.

### Linux (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip python3-gi gir1.2-gtk-3.0 gir1.2-webkit2-4.1
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

### macOS

Instale Python 3.11+ e execute:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## GitHub Codespaces e privacidade

- Mantenha o repositório **Private** e restrinja os colaboradores.
- Não coloque tokens, senhas ou chaves no código; use GitHub Codespaces Secrets.
- Não publique portas do Codespace desnecessariamente.
- O Codespace remoto não consegue criar uma janela desktop diretamente no seu computador. Use-o para editar e manter o código; execute `app.py` localmente para a janela nativa. Se você abrir uma porta no Codespaces, isso será uma prévia web, não uma janela desktop local.
- Privado não significa invisível ao proprietário da organização, administradores autorizados ou ao provedor de hospedagem. Revise permissões e políticas do GitHub.

## Estrutura

```text
app.py          cliente desktop + API local
ui/index.html   interface gráfica WEDJAT
requirements.txt dependências
```

## Limites de segurança

As funções são utilitários de diagnóstico e criptografia. O verificador de portas foi limitado ao loopback (`127.0.0.1`); não há varredura de redes externas, exploração, persistência ou ocultação de atividade.
