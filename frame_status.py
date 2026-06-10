from tkinter import IntVar, ttk

from variaveis import atualizar_resultado_status_sql


def frame_status(root):
    frame = ttk.Frame(root)
    frame.pack(anchor="w", fill="x")

    var_total = IntVar(value=1)
    var_parcial = IntVar(value=1)
    var_aguardando_faturamento = IntVar(value=1)
    var_aguardando_entrega = IntVar(value=1)

    def exibir_valores_status():
        valores = [
            status
            for status, var in zip(
                ["TOTAL", "PARCIAL", "AGUARDANDO FATURAMENTO", "AGUARDANDO ENTREGA"],
                [var_total, var_parcial, var_aguardando_faturamento, var_aguardando_entrega],
            )
            if var.get()
        ]
        atualizar_resultado_status_sql(valores)

    ttk.Checkbutton(
        frame,
        text="AGUARDANDO FATURAMENTO",
        variable=var_aguardando_faturamento,
        command=exibir_valores_status,
    ).pack(anchor="w", pady=(0, 4))
    ttk.Checkbutton(
        frame,
        text="AGUARDANDO ENTREGA",
        variable=var_aguardando_entrega,
        command=exibir_valores_status,
    ).pack(anchor="w", pady=(0, 4))
    ttk.Checkbutton(
        frame,
        text="ENTREGA PARCIAL",
        variable=var_parcial,
        command=exibir_valores_status,
    ).pack(anchor="w", pady=(0, 4))
    ttk.Checkbutton(
        frame,
        text="ENTREGA TOTAL",
        variable=var_total,
        command=exibir_valores_status,
    ).pack(anchor="w")

    exibir_valores_status()
    return frame
