from tkinter import ttk

from toplevel_filial import toplevel_filial


def frame_filial(root):
    frame = ttk.Frame(root)
    frame.pack(anchor="w", fill="x", pady=(0, 10))
    frame.columnconfigure(0, weight=1)

    ttk.Label(frame, text="FILIAL").grid(row=0, column=0, columnspan=2, sticky="w")

    global campo_filial
    campo_filial = ttk.Entry(frame, width=18)
    campo_filial.grid(row=1, column=0, sticky="ew", pady=(3, 0))

    botao_filial = ttk.Button(
        frame,
        text="...",
        width=3,
        style="Icon.TButton",
        command=lambda: toplevel_filial(root),
    )
    botao_filial.grid(row=1, column=1, padx=(6, 0), pady=(3, 0))

    return frame


def atualiza_campo_filial(campo, valor):
    campo.delete(0, "end")
    campo.insert(0, valor)
