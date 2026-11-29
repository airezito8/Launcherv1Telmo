#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TELMO — Launcher v3.0 VISUAL PREMIUM
Login 123 / 123  ->  Painel CHEATS / FREEFIRE / CONFIGURAÇÃO
Visual redesenhado: split login, hero gradiente, cards neon, switches, presets
"""

import tkinter as tk
from tkinter import messagebox
import hashlib
import json
import os
import sys
import threading
import time
import random

# ─────────────────────────────────────────────
# PALETA v3 — PREMIUM
# ─────────────────────────────────────────────
BG_DEEP       = "#05070D"
BG_PANEL      = "#0A0F1C"
BG_CARD       = "#0E1626"
BG_CARD_2     = "#121C31"
BORDER        = "#1E2A44"
BORDER_LIGHT  = "#2A3A5E"
ACCENT_CYAN   = "#00E5FF"
ACCENT_BLUE   = "#2E7DFF"
ACCENT_PURPLE = "#A855F7"
ACCENT_PINK   = "#EC4899"
ACCENT_GREEN  = "#00FF9D"
ACCENT_ORANGE = "#FF6B00"
ACCENT_ORANGE_2 = "#FF2D55"
ACCENT_RED    = "#FF2D55"
ACCENT_YELLOW = "#FFC107"
TEXT_BRIGHT   = "#F2F6FF"
TEXT_MAIN     = "#D6DEEE"
TEXT_DIM      = "#8A9BB5"
TEXT_MUTED    = "#5A6B84"

FONT_MONO = "Consolas"
FONT_UI   = "Segoe UI"

# ─────────────────────────────────────────────
# CONFIG
# ─────────────────────────────────────────────
def hash_password(p: str) -> str:
    return hashlib.sha256(("telmo_launcher_2026" + p).encode()).hexdigest()

VERIFIED_HASH = hash_password("123")
CONFIG_FILE = "config_freefire.json"

DEFAULT_CONFIG = {
    "sensibilidade_geral": 85, "sensibilidade_red_dot": 80,
    "sensibilidade_mira_2x": 70, "sensibilidade_mira_4x": 60,
    "sensibilidade_sniper": 55, "dpi": 420,
    "graficos": "Suave", "fps": "60", "layout": "4 Dedos",
    "tamanho_botoes": 80, "opacidade_hud": 85,
    "mostrar_fps": True, "mostrar_ping": True,
    "vibracao": True, "auto_pickup": True,
    "modo_daltonico": False, "volume": 70,
}
PRESETS = {
    "EQUILIBRADO": {"sensibilidade_geral": 85, "sensibilidade_red_dot": 80, "sensibilidade_mira_2x": 70, "sensibilidade_mira_4x": 60, "sensibilidade_sniper": 55, "dpi": 420, "graficos": "Suave", "fps": "60"},
    "RUSH 🔥": {"sensibilidade_geral": 110, "sensibilidade_red_dot": 105, "sensibilidade_mira_2x": 95, "sensibilidade_mira_4x": 80, "sensibilidade_sniper": 60, "dpi": 480, "graficos": "Suave", "fps": "90"},
    "SNIPER 🎯": {"sensibilidade_geral": 65, "sensibilidade_red_dot": 60, "sensibilidade_mira_2x": 55, "sensibilidade_mira_4x": 45, "sensibilidade_sniper": 38, "dpi": 360, "graficos": "Padrão", "fps": "60"},
    "FPS MÁXIMO ⚡": {"sensibilidade_geral": 90, "sensibilidade_red_dot": 85, "sensibilidade_mira_2x": 75, "sensibilidade_mira_4x": 65, "sensibilidade_sniper": 55, "dpi": 420, "graficos": "Suave", "fps": "90"},
}

def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                d = json.load(f)
            m = dict(DEFAULT_CONFIG); m.update(d); return m
        except Exception:
            return dict(DEFAULT_CONFIG)
    return dict(DEFAULT_CONFIG)

def save_config(d):
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=2, ensure_ascii=False)

def verify_password(stored, pwd): return stored == hash_password(pwd)

# ─────────────────────────────────────────────
# HELPERS VISUAIS
# ─────────────────────────────────────────────
def hex_to_rgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
def rgb_to_hex(r, g, b): return f"#{int(r):02x}{int(g):02x}{int(b):02x}"
def mix(c1, c2, t):
    a, b = hex_to_rgb(c1), hex_to_rgb(c2)
    return rgb_to_hex(a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t)
def lighten(c, f): return mix(c, "#FFFFFF", f)
def darken(c, f): return mix(c, "#000000", f)

def draw_v_gradient(canvas, w, h, c1, c2):
    canvas.delete("grad")
    for y in range(h):
        t = y / max(1, h)
        col = mix(c1, c2, t)
        canvas.create_line(0, y, w, y, fill=col, tags="grad")

def draw_h_gradient(canvas, w, h, c1, c2):
    canvas.delete("grad")
    for x in range(w):
        t = x / max(1, w)
        col = mix(c1, c2, t)
        canvas.create_line(x, 0, x, h, fill=col, tags="grad")

# ─────────────────────────────────────────────
# WIDGETS PREMIUM
# ─────────────────────────────────────────────
class PremiumButton(tk.Button):
    def __init__(self, master, text, command=None, bg=BG_CARD, fg=TEXT_BRIGHT, accent=ACCENT_CYAN, bold=True, **kw):
        self.base_bg = bg; self.accent = accent
        super().__init__(master, text=text, command=command,
            font=(FONT_UI, kw.pop("fontsize", 10), "bold" if bold else "normal"),
            bg=bg, fg=fg, activebackground=lighten(bg, 0.12), activeforeground=fg,
            relief="flat", bd=0, cursor="hand2",
            padx=kw.pop("padx", 18), pady=kw.pop("pady", 11), **kw)
        self.bind("<Enter>", lambda e: self.configure(bg=lighten(bg, 0.12)))
        self.bind("<Leave>", lambda e: self.configure(bg=self.base_bg))
        self.bind("<ButtonPress-1>", lambda e: self.configure(bg=darken(bg, 0.08)))
        self.bind("<ButtonRelease-1>", lambda e: self.configure(bg=lighten(bg, 0.12)))

class Pill(tk.Label):
    def __init__(self, master, text, bg="#13203A", fg=ACCENT_CYAN, **kw):
        super().__init__(master, text=text, bg=bg, fg=fg,
            font=(FONT_MONO, kw.pop("size", 8), "bold"), padx=10, pady=4, **kw)

class Card(tk.Frame):
    """Card com borda + linha de accent no topo"""
    def __init__(self, master, accent=ACCENT_CYAN, **kw):
        super().__init__(master, bg=BG_CARD, highlightthickness=1,
                         highlightbackground=BORDER, highlightcolor=BORDER, **kw)
        # linha de accent
        top = tk.Frame(self, bg=accent, height=3)
        top.pack(fill="x")
        self.bind("<Enter>", lambda e: self.configure(highlightbackground=BORDER_LIGHT))
        self.bind("<Leave>", lambda e: self.configure(highlightbackground=BORDER))
    def header(self, icon, title, badge=None):
        h = tk.Frame(self, bg=BG_CARD); h.pack(fill="x", padx=16, pady=(14, 6))
        tk.Label(h, text=f"{icon}  {title}", bg=BG_CARD, fg=TEXT_BRIGHT,
                 font=(FONT_UI, 11, "bold"), anchor="w").pack(side="left")
        if badge:
            Pill(h, text=badge, bg="#0A2E2E" if badge == "ATIVO" else "#1A1428",
                 fg=ACCENT_GREEN if badge == "ATIVO" else ACCENT_PURPLE).pack(side="right")
        return h

class Switch(tk.Canvas):
    def __init__(self, master, value=False, on_change=None, **kw):
        super().__init__(master, width=54, height=28, bg=BG_CARD, highlightthickness=0, cursor="hand2", **kw)
        self.value = bool(value); self.on_change = on_change
        self.bind("<Button-1>", lambda e: self.toggle())
        self._draw()
    def _draw(self):
        self.delete("all")
        bg = ACCENT_GREEN if self.value else "#1E2A44"
        # pill
        self.create_oval(2, 2, 28, 26, fill=bg, outline=bg)
        self.create_oval(26, 2, 52, 26, fill=bg, outline=bg)
        self.create_rectangle(14, 2, 40, 26, fill=bg, outline=bg)
        # knob
        x = 38 if self.value else 16
        self.create_oval(x-10, 5, x+10, 23, fill="white", outline="")
        txt = "ON" if self.value else "OFF"
        self.create_text(27, 32, text="", fill="")
    def toggle(self):
        self.value = not self.value
        self._draw()
        if self.on_change: self.on_change(self.value)

class Segmented(tk.Frame):
    def __init__(self, master, options, value, on_change, **kw):
        super().__init__(master, bg=BG_PANEL, **kw)
        self.on_change = on_change; self.var = value; self.btns = {}
        for opt in options:
            b = tk.Button(self, text=opt, font=(FONT_UI, 9, "bold"),
                          bg=BG_PANEL, fg=TEXT_DIM, relief="flat", bd=0, cursor="hand2",
                          padx=12, pady=7, command=lambda o=opt: self.select(o))
            b.pack(side="left", padx=2, pady=2, fill="x", expand=True)
            self.btns[opt] = b
        self._refresh()
    def select(self, opt):
        self.var = opt; self._refresh()
        if self.on_change: self.on_change(opt)
    def _refresh(self):
        for opt, b in self.btns.items():
            if opt == self.var:
                b.configure(bg=ACCENT_CYAN, fg="#05070D")
            else:
                b.configure(bg=BG_PANEL, fg=TEXT_DIM)

class SliderRow(tk.Frame):
    def __init__(self, master, label, key, frm, to, value, on_change, icon=""):
        super().__init__(master, bg=BG_CARD)
        self.key = key; self.on_change = on_change
        top = tk.Frame(self, bg=BG_CARD); top.pack(fill="x", padx=2, pady=(6, 2))
        tk.Label(top, text=f"{icon} {label}", bg=BG_CARD, fg=TEXT_MAIN, font=(FONT_UI, 10)).pack(side="left")
        self.val = tk.Label(top, text=str(value), bg="#0A2E2E", fg=ACCENT_CYAN,
                             font=(FONT_MONO, 10, "bold"), padx=10, pady=2)
        self.val.pack(side="right")
        self.scale = tk.Scale(self, from_=frm, to=to, orient="horizontal",
                              bg=BG_CARD, fg=TEXT_DIM, troughcolor=BG_PANEL,
                              activebackground=ACCENT_CYAN, highlightthickness=0, bd=0,
                              length=320, showvalue=False, sliderlength=18,
                              command=self._cb)
        self.scale.set(value); self.scale.pack(fill="x", padx=2, pady=(0, 4))
        # barra de progresso fina
        self.bar = tk.Canvas(self, height=4, bg=BG_PANEL, highlightthickness=0)
        self.bar.pack(fill="x", padx=2, pady=(0, 8))
        self._draw_bar(value, frm, to)
        self._frm, self._to = frm, to
    def _draw_bar(self, v, frm, to):
        self.bar.delete("all")
        w = self.bar.winfo_width() or 320
        pct = (v - frm) / max(1, (to - frm))
        self.bar.create_rectangle(0, 0, w*pct, 4, fill=ACCENT_CYAN, outline="")
    def _cb(self, v):
        iv = int(float(v)); self.val.configure(text=str(iv))
        self._draw_bar(iv, self._frm, self._to)
        if self.on_change: self.on_change(self.key, iv)

# ─────────────────────────────────────────────
# LOGIN — SPLIT PREMIUM
# ─────────────────────────────────────────────
class TelmoLoginWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("TELMO // ACESSO RESTRITO")
        self.geometry("920x600"); self.resizable(False, False); self.configure(bg=BG_DEEP)
        self.update_idletasks()
        x = (self.winfo_screenwidth()//2)-460; y = (self.winfo_screenheight()//2)-300
        self.geometry(f"+{x}+{y}")
        self._build()

    def _build(self):
        main = tk.Frame(self, bg=BG_DEEP); main.pack(fill="both", expand=True)

        # ── ESQUERDA: branding com gradiente ──
        left = tk.Frame(main, bg="#0B0F1E", width=340); left.pack(side="left", fill="y"); left.pack_propagate(False)
        cv = tk.Canvas(left, width=340, height=600, bg="#0B0F1E", highlightthickness=0); cv.pack(fill="both", expand=True)
        draw_v_gradient(cv, 340, 600, "#2A0A4A", "#021A2E")
        # círculos decorativos
        cv.create_oval(-60, -60, 140, 140, outline="#A855F7", width=1)
        cv.create_oval(220, 460, 420, 660, outline="#00E5FF", width=1)
        cv.create_oval(40, 480, 110, 550, fill="#00E5FF", outline="")
        cv.create_text(28, 52, text="TELMO", anchor="w", fill="white", font=(FONT_UI, 38, "bold"))
        cv.create_text(28, 86, text="▲  DESIGNER  FUTURISTA  ▲", anchor="w", fill=ACCENT_CYAN, font=(FONT_MONO, 9, "bold"))
        cv.create_text(28, 150, text="O teu launcher.\nA tua configuração.\nO teu jogo.", anchor="w", fill="white", font=(FONT_UI, 16, "bold"), justify="left")
        feats = ["✓  Login em 1 segundo", "✓  Config FreeFire guardada", "✓  Presets: Rush / Sniper / FPS", "✓  Interface premium, sem lag"]
        yy = 260
        for f in feats:
            cv.create_text(28, yy, text=f, anchor="w", fill="#D6DEEE", font=(FONT_UI, 10)); yy += 32
        cv.create_rectangle(28, 430, 158, 462, fill="#00E5FF", outline="")
        cv.create_text(93, 446, text="v3.0  •  PREMIUM", fill="#05070D", font=(FONT_MONO, 9, "bold"))
        cv.create_text(28, 490, text="CHEATS  •  FREEFIRE", anchor="w", fill=ACCENT_ORANGE, font=(FONT_MONO, 10, "bold"))
        cv.create_text(28, 515, text="Categoria FreeFire pronta\na seguir ao login.", anchor="w", fill=TEXT_DIM, font=(FONT_UI, 9))

        # ── DIREITA: formulário ──
        right = tk.Frame(main, bg=BG_DEEP); right.pack(side="left", fill="both", expand=True, padx=36, pady=28)
        tk.Label(right, text="●  SISTEMA ONLINE", bg=BG_DEEP, fg=ACCENT_GREEN, font=(FONT_MONO, 8, "bold"), anchor="w").pack(fill="x")
        tk.Label(right, text="Bem-vindo de volta", bg=BG_DEEP, fg=TEXT_BRIGHT, font=(FONT_UI, 26, "bold"), anchor="w").pack(fill="x", pady=(14, 2))
        tk.Label(right, text="Entra para abrires a configuração FreeFire.", bg=BG_DEEP, fg=TEXT_DIM, font=(FONT_UI, 11), anchor="w").pack(fill="x", pady=(0, 22))

        self.username_entry, self.password_entry = self._field(right, "👤  IDENTIFICADOR", "123")
        self.password_entry, self.show_btn = self._field(right, "🔒  CÓDIGO DE ACESSO", "123", show="●", is_pass=True)

        # barra de progresso (login)
        self.progress = tk.Canvas(right, height=4, bg=BG_PANEL, highlightthickness=0); self.progress.pack(fill="x", pady=(6, 14))

        self.login_btn = PremiumButton(right, text="▶   ENTRAR NO PAINEL", command=self._do_login,
                                       bg=ACCENT_CYAN, fg="#05070D", fontsize=12, pady=14)
        self.login_btn.pack(fill="x", pady=(2, 10))
        # botão secundário
        PremiumButton(right, text="✖  ENCERRAR", command=self._confirm_exit,
                      bg=BG_CARD, fg=TEXT_DIM, fontsize=10).pack(fill="x")

        # divisor
        div = tk.Frame(right, bg=BG_DEEP); div.pack(fill="x", pady=18)
        tk.Frame(div, bg=BORDER, height=1).pack(side="left", fill="x", expand=True, padx=(0, 10))
        tk.Label(div, text="CREDENCIAIS DE TESTE", bg=BG_DEEP, fg=TEXT_MUTED, font=(FONT_MONO, 7, "bold")).pack(side="left")
        tk.Frame(div, bg=BORDER, height=1).pack(side="left", fill="x", expand=True, padx=(10, 0))
        tk.Label(right, text="Utilizador:  123    •    Palavra-passe:  123", bg="#0E1626", fg=TEXT_DIM,
                 font=(FONT_MONO, 9), pady=8).pack(fill="x")
        tk.Label(right, text="TELMO LAUNCHER v3.0  //  BUILD: VISUAL PREMIUM", bg=BG_DEEP, fg=TEXT_MUTED, font=(FONT_MONO, 7)).pack(fill="x", pady=(14, 0))
        self.status_label = tk.Label(right, text="", bg=BG_DEEP, fg=ACCENT_RED, font=(FONT_MONO, 8, "bold"))
        self.status_label.pack(fill="x", pady=(6, 0))
        self.bind("<Return>", lambda e: self._do_login())
        self.username_entry.focus()

    def _field(self, parent, label, default, show=None, is_pass=False):
        tk.Label(parent, text=label, bg=BG_DEEP, fg=TEXT_DIM, font=(FONT_MONO, 8, "bold"), anchor="w").pack(fill="x", pady=(0, 6))
        box = tk.Frame(parent, bg=BG_CARD, highlightthickness=1, highlightbackground=BORDER, highlightcolor=ACCENT_CYAN)
        box.pack(fill="x", pady=(0, 16))
        e = tk.Entry(box, show=show, font=(FONT_UI, 13), bg=BG_CARD, fg=TEXT_BRIGHT,
                     insertbackground=ACCENT_CYAN, relief="flat", bd=0)
        e.pack(fill="x", padx=14, pady=12, ipadx=2)
        e.insert(0, default)
        if is_pass:
            def toggle():
                if e.cget("show") == "●": e.configure(show=""); btn.configure(text="🙈")
                else: e.configure(show="●"); btn.configure(text="👁")
            btn = tk.Button(box, text="👁", bg=BG_CARD, fg=TEXT_DIM, relief="flat", bd=0, cursor="hand2", command=toggle)
            btn.place(relx=1.0, rely=0.5, anchor="e", x=-8)
            return e, btn
        return e, None

    def _animate_progress(self, pct=0):
        self.progress.delete("all")
        w = self.progress.winfo_width() or 400
        self.progress.create_rectangle(0, 0, w*pct/100, 4, fill=ACCENT_CYAN, outline="")
        if pct < 100:
            self.after(18, lambda: self._animate_progress(pct+4))

    def _do_login(self):
        u = self.username_entry.get().strip(); p = self.password_entry.get()
        if not u or not p:
            self.status_label.configure(text="●  PREENCHE UTILIZADOR E PALAVRA-PASSE"); return
        self.login_btn.configure(text="⟳  A VERIFICAR...", state="disabled")
        self._animate_progress(0)
        def verify():
            time.sleep(0.9)
            ok = (u == "123" and verify_password(VERIFIED_HASH, p))
            self.after(0, lambda: self._result(ok, u))
        threading.Thread(target=verify, daemon=True).start()

    def _result(self, ok, u):
        if ok:
            self.login_btn.configure(text="✓  BEM-VINDO!", bg=ACCENT_GREEN, fg="#05070D")
            self.after(600, lambda: self._launch(u))
        else:
            self.login_btn.configure(text="▶   ENTRAR NO PAINEL", state="normal", bg=ACCENT_CYAN)
            self.status_label.configure(text="●  ACESSO NEGADO — USA 123 / 123")
            messagebox.showerror("ACESSO NEGADO", "Credenciais inválidas.\n\nUsa: 123 / 123")

    def _launch(self, u):
        self.destroy()
        TelmoMainApp(username=u).mainloop()
    def _confirm_exit(self):
        if messagebox.askyesno("CONFIRMAR", "Encerrar TELMO LAUNCHER?"):
            self.destroy(); sys.exit(0)

# ─────────────────────────────────────────────
# PAINEL PRINCIPAL v3
# ─────────────────────────────────────────────
class TelmoMainApp(tk.Tk):
    def __init__(self, username="telmo"):
        super().__init__()
        self.title("TELMO // CHEATS - FREEFIRE - CONFIGURAÇÃO")
        self.geometry("1120x720"); self.resizable(False, False); self.configure(bg=BG_DEEP)
        self.username = username; self.config_data = load_config(); self.current = "FREEFIRE"; self.widgets = {}
        self.update_idletasks()
        x = (self.winfo_screenwidth()//2)-560; y = (self.winfo_screenheight()//2)-360
        self.geometry(f"+{x}+{y}")
        self._build(); self._show_freefire()

    def _build(self):
        # Topbar
        top = tk.Frame(self, bg=BG_PANEL, height=62); top.pack(fill="x"); top.pack_propagate(False)
        tk.Label(top, text="TELMO", bg=BG_PANEL, fg=ACCENT_CYAN, font=(FONT_UI, 18, "bold")).pack(side="left", padx=18)
        tk.Label(top, text="PAINEL  /  CHEATS  /  FREEFIRE", bg=BG_PANEL, fg=TEXT_DIM, font=(FONT_MONO, 9, "bold")).pack(side="left", padx=8)
        # search fake
        search = tk.Frame(top, bg=BG_CARD, highlightthickness=1, highlightbackground=BORDER)
        search.pack(side="left", padx=20, pady=14)
        tk.Label(search, text="🔍", bg=BG_CARD, fg=TEXT_DIM, font=(FONT_UI, 10)).pack(side="left", padx=8)
        se = tk.Entry(search, font=(FONT_UI, 10), bg=BG_CARD, fg=TEXT_DIM, relief="flat", bd=0, width=22)
        se.insert(0, "Pesquisar configuração..."); se.pack(side="left", padx=(0, 10), pady=6)
        # user pill
        user = tk.Frame(top, bg=BG_CARD); user.pack(side="right", padx=14, pady=12)
        tk.Label(user, text="●", bg=BG_CARD, fg=ACCENT_GREEN, font=(FONT_UI, 10)).pack(side="left", padx=(10, 4))
        tk.Label(user, text=self.username.upper(), bg=BG_CARD, fg=TEXT_BRIGHT, font=(FONT_UI, 10, "bold")).pack(side="left")
        tk.Label(user, text="PREMIUM", bg="#0A2E2E", fg=ACCENT_GREEN, font=(FONT_MONO, 7, "bold"), padx=6, pady=2).pack(side="left", padx=8)
        PremiumButton(top, text="SAIR", command=self._logout, bg=BG_CARD, fg=ACCENT_RED, fontsize=9, padx=14, pady=6).pack(side="right", padx=(0, 6))

        body = tk.Frame(self, bg=BG_DEEP); body.pack(fill="both", expand=True)

        # Sidebar
        sb = tk.Frame(body, bg=BG_PANEL, width=250); sb.pack(side="left", fill="y"); sb.pack_propagate(False)
        tk.Label(sb, text="CATEGORIAS", bg=BG_PANEL, fg=TEXT_MUTED, font=(FONT_MONO, 8, "bold"), anchor="w").pack(fill="x", padx=18, pady=(20, 8))
        tk.Label(sb, text="▸  CHEATS", bg=BG_PANEL, fg=ACCENT_PURPLE, font=(FONT_UI, 11, "bold"), anchor="w").pack(fill="x", padx=18, pady=(2, 6))
        # FREEFIRE ativo — com barra neon
        ff_wrap = tk.Frame(sb, bg=ACCENT_CYAN); ff_wrap.pack(fill="x", padx=14, pady=2)
        self.btn_ff = tk.Button(ff_wrap, text="🔥   FREEFIRE", anchor="w", bg=ACCENT_CYAN, fg="#05070D",
                                font=(FONT_UI, 11, "bold"), relief="flat", bd=0, cursor="hand2", padx=12, pady=12,
                                command=self._show_freefire)
        self.btn_ff.pack(fill="x", padx=(3, 0))
        tk.Label(sb, text="EM BREVE", bg=BG_PANEL, fg=TEXT_MUTED, font=(FONT_MONO, 8, "bold"), anchor="w").pack(fill="x", padx=18, pady=(16, 6))
        for n in ["PUBG MOBILE  🔒", "COD MOBILE  🔒", "BLOOD STRIKE  🔒"]:
            tk.Label(sb, text="    " + n, bg=BG_PANEL, fg=TEXT_DIM, font=(FONT_UI, 9), anchor="w").pack(fill="x", padx=14, pady=4)
        tk.Label(sb, text="GERAL", bg=BG_PANEL, fg=TEXT_MUTED, font=(FONT_MONO, 8, "bold"), anchor="w").pack(fill="x", padx=18, pady=(18, 6))
        self.btn_inicio = tk.Button(sb, text="⌂   INÍCIO", anchor="w", bg=BG_CARD, fg=TEXT_MAIN, font=(FONT_UI, 10, "bold"), relief="flat", bd=0, cursor="hand2", padx=12, pady=10, command=self._show_inicio)
        self.btn_inicio.pack(fill="x", padx=14, pady=2)
        self.btn_def = tk.Button(sb, text="⚙   DEFINIÇÕES", anchor="w", bg=BG_CARD, fg=TEXT_MAIN, font=(FONT_UI, 10, "bold"), relief="flat", bd=0, cursor="hand2", padx=12, pady=10, command=self._show_definicoes)
        self.btn_def.pack(fill="x", padx=14, pady=2)
        # perfil em baixo
        prof = tk.Frame(sb, bg=BG_CARD); prof.pack(side="bottom", fill="x", padx=14, pady=14)
        av = tk.Canvas(prof, width=44, height=44, bg=BG_CARD, highlightthickness=0); av.pack(side="left", padx=10, pady=10)
        av.create_oval(2, 2, 42, 42, fill=ACCENT_PURPLE, outline="")
        av.create_text(22, 22, text=self.username[0].upper(), fill="white", font=(FONT_UI, 16, "bold"))
        tk.Label(prof, text=self.username.upper(), bg=BG_CARD, fg=TEXT_BRIGHT, font=(FONT_UI, 10, "bold"), anchor="w").pack(fill="x", pady=(10, 0))
        tk.Label(prof, text="●  ONLINE  •  v3.0 PREMIUM", bg=BG_CARD, fg=ACCENT_GREEN, font=(FONT_MONO, 7, "bold"), anchor="w").pack(fill="x", pady=(0, 10))

        # Conteúdo + barra de guardar
        right = tk.Frame(body, bg=BG_DEEP); right.pack(side="left", fill="both", expand=True)
        self.content = tk.Frame(right, bg=BG_DEEP); self.content.pack(fill="both", expand=True, padx=18, pady=14)
        savebar = tk.Frame(right, bg=BG_PANEL, height=58); savebar.pack(fill="x", side="bottom"); savebar.pack_propagate(False)
        self.status = tk.Label(savebar, text="●  PRONTO  •  CATEGORIA: FREEFIRE", bg=BG_PANEL, fg=TEXT_DIM, font=(FONT_MONO, 9, "bold"), anchor="w")
        self.status.pack(side="left", padx=16)
        PremiumButton(savebar, text="↺  REPOR", command=self._reset_config, bg=BG_CARD, fg=TEXT_DIM, fontsize=9, padx=14, pady=7).pack(side="right", padx=8)
        self.save_btn = PremiumButton(savebar, text="💾  GUARDAR CONFIGURAÇÃO", command=self._save, bg=ACCENT_GREEN, fg="#05070D", fontsize=10, padx=18, pady=8)
        self.save_btn.pack(side="right", padx=12)

    def _clear(self):
        for w in self.content.winfo_children(): w.destroy()

    def _mark_dirty(self):
        self.status.configure(text="●  ALTERAÇÃO POR GUARDAR  •  FREEFIRE", fg=ACCENT_CYAN)
        self.save_btn.configure(bg=ACCENT_GREEN)

    # ── INÍCIO / DEFINIÇÕES ──
    def _show_inicio(self):
        self.current = "INICIO"; self._clear()
        tk.Label(self.content, text="Bem-vindo, " + self.username.upper(), bg=BG_DEEP, fg=TEXT_BRIGHT, font=(FONT_UI, 22, "bold"), anchor="w").pack(fill="x")
        tk.Label(self.content, text="Escolhe a categoria FreeFire para configurares tudo.", bg=BG_DEEP, fg=TEXT_DIM, font=(FONT_UI, 11), anchor="w").pack(fill="x", pady=(4, 16))
        c = Card(self.content, accent=ACCENT_ORANGE); c.pack(fill="x")
        c.header("🔥", "CHEATS  •  CATEGORIA: FREEFIRE", badge="ATIVO")
        tk.Label(c, text="Sensibilidade, gráficos, HUD e controlos.\nTudo guardado em config_freefire.json.", bg=BG_CARD, fg=TEXT_DIM, font=(FONT_UI, 10), justify="left", anchor="w").pack(fill="x", padx=16, pady=(0, 10))
        PremiumButton(c, text="▶  ABRIR CONFIGURAÇÃO FREEFIRE", command=self._show_freefire, bg=ACCENT_CYAN, fg="#05070D").pack(padx=16, pady=(0, 16), anchor="w")

    def _show_definicoes(self):
        self.current = "DEFINICOES"; self._clear()
        tk.Label(self.content, text="Definições", bg=BG_DEEP, fg=TEXT_BRIGHT, font=(FONT_UI, 22, "bold"), anchor="w").pack(fill="x")
        tk.Label(self.content, text="Conta e launcher", bg=BG_DEEP, fg=TEXT_DIM, font=(FONT_UI, 11), anchor="w").pack(fill="x", pady=(4, 16))
        c = Card(self.content, accent=ACCENT_PURPLE); c.pack(fill="x")
        c.header("⚙", "CONTA")
        tk.Label(c, text=f"Utilizador: {self.username}\nFicheiro: {CONFIG_FILE}\nVersão: v3.0 PREMIUM", bg=BG_CARD, fg=TEXT_MAIN, font=(FONT_UI, 10), justify="left", anchor="w").pack(fill="x", padx=16, pady=(0, 12))
        PremiumButton(c, text="REPOR TUDO PARA PADRÃO", command=self._reset_config, bg=BG_CARD, fg=ACCENT_RED).pack(padx=16, pady=(0, 16), anchor="w")

    # ── FREEFIRE ──
    def _show_freefire(self):
        self.current = "FREEFIRE"; self._clear()
        # Scroll
        canvas = tk.Canvas(self.content, bg=BG_DEEP, highlightthickness=0)
        sb = tk.Scrollbar(self.content, orient="vertical", command=canvas.yview)
        sf = tk.Frame(canvas, bg=BG_DEEP)
        sf.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=sf, anchor="nw"); canvas.configure(yscrollcommand=sb.set)
        canvas.pack(side="left", fill="both", expand=True); sb.pack(side="right", fill="y")
        canvas.bind_all("<MouseWheel>", lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), "units"))

        # HERO — gradiente FreeFire
        hero = tk.Canvas(sf, height=148, bg=BG_CARD, highlightthickness=0); hero.pack(fill="x", pady=(0, 12))
        draw_h_gradient(hero, 820, 148, "#FF6B00", "#7C0A9A")
        hero.create_text(22, 28, text="CHEATS  •  FREEFIRE", anchor="w", fill="white", font=(FONT_MONO, 10, "bold"))
        hero.create_text(22, 62, text="CONFIGURAÇÃO", anchor="w", fill="white", font=(FONT_UI, 30, "bold"))
        hero.create_text(22, 92, text="CATEGORIA: FREEFIRE  —  Sensibilidade • Gráficos • HUD", anchor="w", fill="#FFE8D6", font=(FONT_UI, 11))
        hero.create_text(22, 122, text="●  ONLINE    •    PRESET ATUAL: EQUILIBRADO    •    v3.0", anchor="w", fill="white", font=(FONT_MONO, 8, "bold"))
        # badge FPS no hero
        hero.create_rectangle(640, 28, 800, 62, fill="white", outline="")
        hero.create_text(720, 45, text=f"FPS  {self.config_data.get('fps')}  •  DPI {self.config_data.get('dpi')}", fill="#05070D", font=(FONT_MONO, 10, "bold"))

        # PRESETS
        tk.Label(sf, text="PRESETS RÁPIDOS", bg=BG_DEEP, fg=TEXT_MUTED, font=(FONT_MONO, 8, "bold"), anchor="w").pack(fill="x", pady=(2, 6))
        prow = tk.Frame(sf, bg=BG_DEEP); prow.pack(fill="x", pady=(0, 14))
        for name in PRESETS.keys():
            PremiumButton(prow, text=name, command=lambda n=name: self._apply_preset(n),
                          bg=BG_CARD, fg=TEXT_BRIGHT, fontsize=9, padx=14, pady=8).pack(side="left", padx=(0, 8))

        # Linha 1: 2 cards lado a lado
        row1 = tk.Frame(sf, bg=BG_DEEP); row1.pack(fill="x", pady=(0, 12))
        c1 = Card(row1, accent=ACCENT_CYAN); c1.pack(side="left", fill="both", expand=True, padx=(0, 6))
        c1.header("🎯", "SENSIBILIDADE", badge="ATIVO")
        for lbl, key, frm, to, icon in [
            ("Geral", "sensibilidade_geral", 0, 200, "◎"), ("Red Dot", "sensibilidade_red_dot", 0, 200, "⊙"),
            ("Mira 2x", "sensibilidade_mira_2x", 0, 200, "◐"), ("Mira 4x", "sensibilidade_mira_4x", 0, 200, "◑"),
            ("Sniper", "sensibilidade_sniper", 0, 200, "⌖"), ("DPI", "dpi", 200, 800, "📱")]:
            SliderRow(c1, lbl, key, frm, to, self.config_data.get(key, 0), self._on_slider, icon).pack(fill="x", padx=14)

        c2 = Card(row1, accent=ACCENT_PURPLE); c2.pack(side="left", fill="both", expand=True, padx=(6, 0))
        c2.header("🖥️", "GRÁFICOS & PERFORMANCE")
        tk.Label(c2, text="Gráficos", bg=BG_CARD, fg=TEXT_MAIN, font=(FONT_UI, 10), anchor="w").pack(fill="x", padx=14, pady=(10, 4))
        Segmented(c2, ["Suave", "Padrão", "Ultra", "HD"], self.config_data.get("graficos"), lambda v: self._on_opt("graficos", v)).pack(fill="x", padx=14)
        tk.Label(c2, text="FPS", bg=BG_CARD, fg=TEXT_MAIN, font=(FONT_UI, 10), anchor="w").pack(fill="x", padx=14, pady=(14, 4))
        Segmented(c2, ["30", "60", "90", "120"], self.config_data.get("fps"), lambda v: self._on_opt("fps", v)).pack(fill="x", padx=14)
        SliderRow(c2, "Volume", "volume", 0, 100, self.config_data.get("volume", 70), self._on_slider, "🔊").pack(fill="x", padx=14, pady=(10, 0))
        tk.Label(c2, text="💡  Dica: Suave + 90 FPS = mais fluidez\nem telemóveis médios.", bg=BG_CARD, fg=TEXT_DIM, font=(FONT_UI, 9), justify="left", anchor="w").pack(fill="x", padx=14, pady=12)

        # Linha 2: Controlos
        c3 = Card(sf, accent=ACCENT_GREEN); c3.pack(fill="x")
        c3.header("🎮", "CONTROLOS & HUD")
        tk.Label(c3, text="Layout de Controlos", bg=BG_CARD, fg=TEXT_MAIN, font=(FONT_UI, 10), anchor="w").pack(fill="x", padx=14, pady=(8, 4))
        Segmented(c3, ["2 Dedos", "3 Dedos", "4 Dedos", "Personalizado"], self.config_data.get("layout"), lambda v: self._on_opt("layout", v)).pack(fill="x", padx=14)
        # sliders 2 colunas
        srow = tk.Frame(c3, bg=BG_CARD); srow.pack(fill="x", padx=14, pady=8)
        SliderRow(srow, "Tamanho Botões", "tamanho_botoes", 40, 120, self.config_data.get("tamanho_botoes"), self._on_slider, "🔘").pack(side="left", fill="x", expand=True, padx=(0, 8))
        SliderRow(srow, "Opacidade HUD", "opacidade_hud", 20, 100, self.config_data.get("opacidade_hud"), self._on_slider, "👁").pack(side="left", fill="x", expand=True, padx=(8, 0))
        # toggles em grelha 2 col
        tgrid = tk.Frame(c3, bg=BG_CARD); tgrid.pack(fill="x", padx=14, pady=(4, 14))
        toggles = [("Vibração", "vibracao", "📳"), ("Auto-Pickup", "auto_pickup", "🧲"), ("Mostrar FPS", "mostrar_fps", "⚡"), ("Mostrar Ping", "mostrar_ping", "📶"), ("Modo Daltónico", "modo_daltonico", "🎨")]
        for i, (lbl, key, icon) in enumerate(toggles):
            cell = tk.Frame(tgrid, bg=BG_CARD_2); cell.grid(row=i//2, column=i%2, padx=4, pady=4, sticky="ew")
            tgrid.grid_columnconfigure(0, weight=1); tgrid.grid_columnconfigure(1, weight=1)
            tk.Label(cell, text=f"{icon}  {lbl}", bg=BG_CARD_2, fg=TEXT_MAIN, font=(FONT_UI, 10), anchor="w").pack(side="left", padx=12, pady=10)
            Switch(cell, value=self.config_data.get(key, False), on_change=lambda v, k=key: self._on_toggle(k, v)).pack(side="right", padx=10)

        tk.Label(sf, text="Guardado em  config_freefire.json  •  Carrega automaticamente no próximo login.", bg=BG_DEEP, fg=TEXT_MUTED, font=(FONT_MONO, 8), anchor="w").pack(fill="x", pady=(8, 10))

    # ── Callbacks ──
    def _on_slider(self, k, v): self.config_data[k] = v; self._mark_dirty()
    def _on_opt(self, k, v): self.config_data[k] = v; self._mark_dirty()
    def _on_toggle(self, k, v): self.config_data[k] = v; self._mark_dirty()
    def _apply_preset(self, name):
        self.config_data.update(PRESETS[name])
        self.status.configure(text=f"✓  PRESET {name} APLICADO  •  GUARDA PARA MANTER", fg=ACCENT_ORANGE)
        self._show_freefire()
    def _save(self):
        save_config(self.config_data)
        self.status.configure(text=f"✓  CONFIGURAÇÃO FREEFIRE GUARDADA  •  {CONFIG_FILE}", fg=ACCENT_GREEN)
        messagebox.showinfo("GUARDADO", "Configuração FreeFire guardada!\n\nFicheiro: " + CONFIG_FILE)
    def _reset_config(self):
        self.config_data = dict(DEFAULT_CONFIG); save_config(self.config_data)
        self.status.configure(text="↺  REPOSTO PARA PADRÃO", fg=ACCENT_CYAN)
        if self.current == "FREEFIRE": self._show_freefire()
        elif self.current == "DEFINICOES": self._show_definicoes()
        else: self._show_inicio()
    def _logout(self):
        if messagebox.askyesno("SAIR", "Voltar ao login?"):
            self.destroy(); TelmoLoginWindow().mainloop()

if __name__ == "__main__":
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║    TELMO LAUNCHER v3.0  //  BUILD: VISUAL PREMIUM             ║
    ║    CREDENCIAIS: 123 / 123                                     ║
    ╚══════════════════════════════════════════════════════════════╝
    """)
    TelmoLoginWindow().mainloop()
