from tkinter import TclError, ttk


PALETTE = {
    "background": "#f3f6fa",
    "surface": "#ffffff",
    "surface_alt": "#eef3f8",
    "border": "#cbd5e1",
    "text": "#172033",
    "muted": "#64748b",
    "primary": "#2563eb",
    "primary_dark": "#1d4ed8",
    "success": "#15803d",
    "warning": "#b45309",
    "error": "#b91c1c",
}

FONT_FAMILY = "Segoe UI"


def centralizar_janela(janela, largura, altura, referencia=None):
    referencia = referencia or janela
    janela.update_idletasks()
    largura_screen = referencia.winfo_screenwidth()
    altura_screen = referencia.winfo_screenheight()
    posx = int(largura_screen / 2 - largura / 2)
    posy = int(altura_screen / 2 - altura / 2)
    janela.geometry(f"{largura}x{altura}+{posx}+{posy}")


def aplicar_tema(root):
    root.configure(bg=PALETTE["background"])
    style = ttk.Style(root)

    try:
        style.theme_use("clam")
    except TclError:
        pass

    style.configure(
        ".",
        font=(FONT_FAMILY, 9),
        background=PALETTE["background"],
        foreground=PALETTE["text"],
    )
    style.configure("TFrame", background=PALETTE["surface"])
    style.configure("App.TFrame", background=PALETTE["background"])
    style.configure("Panel.TFrame", background=PALETTE["surface"], relief="solid", borderwidth=1)
    style.configure("Footer.TFrame", background=PALETTE["background"])

    style.configure(
        "Title.TLabel",
        font=(FONT_FAMILY, 18, "bold"),
        background=PALETTE["background"],
        foreground=PALETTE["text"],
    )
    style.configure(
        "Subtitle.TLabel",
        font=(FONT_FAMILY, 9),
        background=PALETTE["background"],
        foreground=PALETTE["muted"],
    )
    style.configure("TLabel", background=PALETTE["surface"], foreground=PALETTE["text"])
    style.configure("Muted.TLabel", background=PALETTE["surface"], foreground=PALETTE["muted"])
    style.configure("Status.TLabel", background=PALETTE["background"], foreground=PALETTE["muted"])
    style.configure("Link.TLabel", background=PALETTE["background"], foreground=PALETTE["primary"])

    style.configure(
        "TLabelframe",
        background=PALETTE["surface"],
        bordercolor=PALETTE["border"],
        relief="solid",
        borderwidth=1,
    )
    style.configure(
        "TLabelframe.Label",
        background=PALETTE["surface"],
        foreground=PALETTE["muted"],
        font=(FONT_FAMILY, 9, "bold"),
    )
    style.configure("TCheckbutton", background=PALETTE["surface"], foreground=PALETTE["text"])
    style.configure("TEntry", fieldbackground="#ffffff", foreground=PALETTE["text"])

    style.configure(
        "TButton",
        padding=(10, 6),
        background=PALETTE["surface_alt"],
        foreground=PALETTE["text"],
        bordercolor=PALETTE["border"],
        focusthickness=0,
    )
    style.map(
        "TButton",
        background=[("active", "#e2e8f0"), ("disabled", "#e5e7eb")],
        foreground=[("disabled", "#94a3b8")],
    )
    style.configure(
        "Accent.TButton",
        background=PALETTE["primary"],
        foreground="#ffffff",
        bordercolor=PALETTE["primary_dark"],
        font=(FONT_FAMILY, 9, "bold"),
    )
    style.map(
        "Accent.TButton",
        background=[("active", PALETTE["primary_dark"]), ("disabled", "#93c5fd")],
        foreground=[("disabled", "#eff6ff")],
    )
    style.configure("Icon.TButton", padding=(5, 3))

    style.configure(
        "Treeview",
        background="#ffffff",
        fieldbackground="#ffffff",
        foreground=PALETTE["text"],
        rowheight=26,
        bordercolor=PALETTE["border"],
        borderwidth=1,
    )
    style.configure(
        "Treeview.Heading",
        background=PALETTE["surface_alt"],
        foreground=PALETTE["text"],
        relief="flat",
        font=(FONT_FAMILY, 9, "bold"),
    )
    style.map("Treeview.Heading", background=[("active", "#dbe7f4")])
