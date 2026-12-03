<div align="center">

# 🎯 TELMO — Launcher v3.0

**Launcher desktop em Python/Tkinter para configurar perfis de jogo — login, presets e painel visual premium**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-00E5FF?style=for-the-badge)](https://docs.python.org/3/library/tkinter.html)
[![Zero Deps](https://img.shields.io/badge/dependencies-stdlib%20only-00FF9D?style=for-the-badge)](#-requisitos)
[![License](https://img.shields.io/badge/license-Apache%202.0-blue?style=for-the-badge)](LICENSE)

</div>

---

## 📖 Sobre

**TELMO Launcher** é uma aplicação desktop de ficheiro único (`launcher_telmo.py`) que apresenta um ecrã de login e um painel visual em tema *dark neon* para gerir definições de jogo: sensibilidade, DPI, gráficos, HUD e presets rápidos.

Toda a interface é construída em **Tkinter** puro, sem dependências externas, com componentes custom desenhados sobre `Canvas`:

- Botões com estados *hover* / *press*
- Cards com linha de acento
- Switches, segmented controls e sliders
- Gradientes verticais e horizontais gerados em runtime

---

## ✨ Funcionalidades

| Área | Detalhes |
| :--- | :--- |
| 🔐 **Login** | Ecrã de autenticação com hash SHA-256 (nunca guarda a password em claro) |
| 🎮 **Painel** | Abas de **CHEATS**, **FREEFIRE** e **CONFIGURAÇÃO** |
| 🎚 **Presets** | `EQUILIBRADO`, `RUSH 🔥`, `SNIPER 🎯` e `FPS MÁXIMO ⚡` |
| ⚙️ **Configuração** | Sensibilidade geral / red dot / 2x / 4x / sniper, DPI, gráficos, FPS, layout, tamanho de botões, opacidade HUD |
| 💾 **Persistência** | Definições guardadas em `config_freefire.json` (criado automaticamente) |
| 🎨 **UI** | Paleta neon configurável por constantes no topo do ficheiro |

---

## 🚀 Utilização

### Requisitos

- **Python 3.10+**
- **Windows / Linux / macOS** com Tkinter disponível (`python -m tkinter` para testar)
- Sem `pip install` — apenas biblioteca padrão

### Executar

```bash
git clone https://github.com/airezito8/Launcherv1Telmo.git
cd Launcherv1Telmo
python launcher_telmo.py
```

> 🔑 Credenciais de demonstração: **`123` / `123`**
> Para alterar, edita `VERIFIED_HASH = hash_password("123")` no topo do ficheiro.

### Gerar executável (opcional)

```bash
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --name TelmoLauncher launcher_telmo.py
```

---

## 🗂 Estrutura

```
Launcherv1Telmo/
├── launcher_telmo.py   # aplicação completa (UI, login, config, presets)
├── LICENSE             # Apache License 2.0
└── README.md
```

### Ficheiros gerados em runtime

`config_freefire.json` — perfil de configuração do utilizador. Não é versionado.

---

## 🧩 Personalização

As cores e fontes estão centralizadas no topo do ficheiro:

```python
BG_DEEP      = "#05070D"
ACCENT_CYAN  = "#00E5FF"
ACCENT_BLUE  = "#2E7DFF"
FONT_MONO    = "Consolas"
FONT_UI      = "Segoe UI"
```

Para adicionar um preset novo, basta acrescentar uma entrada ao dicionário `PRESETS`.

---

## ⚖️ Licença

Distribuído sob a **Apache License 2.0** — ver [`LICENSE`](LICENSE).

<div align="center">

*UI first. Config fast.*

</div>
