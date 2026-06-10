from tkinter import ttk

from toplevel_comprador import toplevel_comprador
from toplevel_fornecedor import toplevel_fornecedor


def frame_forn_comp(root):
    frame = ttk.Frame(root)
    frame.pack(anchor="w", fill="x")
    frame.columnconfigure(0, weight=1)

    ttk.Label(frame, text="FORNECEDOR").grid(row=0, column=0, columnspan=2, sticky="w")

    global campo_fornecedor
    campo_fornecedor = ttk.Entry(frame, width=18)
    campo_fornecedor.grid(row=1, column=0, sticky="ew", pady=(3, 8))

    botao_fornecedor = ttk.Button(
        frame,
        text="...",
        width=3,
        style="Icon.TButton",
        command=lambda: toplevel_fornecedor(root),
    )
    botao_fornecedor.grid(row=1, column=1, padx=(6, 0), pady=(3, 8))

    ttk.Label(frame, text="COMPRADOR").grid(row=2, column=0, columnspan=2, sticky="w")

    global campo_comprador
    campo_comprador = ttk.Entry(frame, width=18)
    campo_comprador.grid(row=3, column=0, sticky="ew", pady=(3, 0))

    botao_comprador = ttk.Button(
        frame,
        text="...",
        width=3,
        style="Icon.TButton",
        command=lambda: toplevel_comprador(root),
    )
    botao_comprador.grid(row=3, column=1, padx=(6, 0), pady=(3, 0))

    return frame


def atualiza_campo_fornecedor(campo, valor):
    campo.delete(0, "end")
    campo.insert(0, valor)


def atualiza_campo_comprador(campo, valor):
    campo.delete(0, "end")
    campo.insert(0, valor)
