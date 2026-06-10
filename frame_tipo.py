from tkinter import IntVar, ttk

from variaveis import atualizar_resultado_tipo_sql


def frame_tipo(root):
    frame = ttk.Frame(root)
    frame.pack(anchor="w", fill="x")

    var_venda = IntVar(value=1)
    var_bonificacao = IntVar(value=1)

    def exibir_valores_tipo():
        valores = [
            status
            for status, var in zip(
                ["VENDA", "BONIFICADO"],
                [var_venda, var_bonificacao],
            )
            if var.get()
        ]
        atualizar_resultado_tipo_sql(valores)

    ttk.Checkbutton(frame, text="VENDA", variable=var_venda, command=exibir_valores_tipo).pack(
        anchor="w", pady=(0, 4)
    )
    ttk.Checkbutton(
        frame,
        text="BONIFICACAO",
        variable=var_bonificacao,
        command=exibir_valores_tipo,
    ).pack(anchor="w")

    exibir_valores_tipo()
    return frame
