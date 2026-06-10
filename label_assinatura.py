import webbrowser
from tkinter import ttk


def abrir_site(event):
    webbrowser.open_new("https://github.com/Sipauba/relatorio-setor-compras")


def label_assinatura(root):
    label = ttk.Label(root, text="By Sipauba", cursor="hand2", style="Link.TLabel")
    label.bind("<Button-1>", abrir_site)
    label.pack(side="right")
    return label
