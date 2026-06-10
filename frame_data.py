from datetime import date
from tkinter import ttk

from variaveis import atualizar_data_final_sql, atualizar_data_inicial_sql

try:
    from tkcalendar import DateEntry
except ImportError:
    DateEntry = None


def frame_data(root):
    frame = ttk.Frame(root)
    frame.pack(anchor="w", fill="x")

    hoje = date.today()
    primeiro_dia = hoje.replace(day=1)

    def valor_data(campo):
        if hasattr(campo, "get_date"):
            return campo.get_date().strftime("%Y-%m-%d")
        return campo.get().strip()

    def salvar_datas(event=None):
        atualizar_data_inicial_sql(valor_data(data_inicial))
        atualizar_data_final_sql(valor_data(data_final))

    ttk.Label(frame, text="EMISSAO").grid(row=0, column=0, columnspan=3, sticky="w")

    if DateEntry is None:
        ttk.Label(
            frame,
            text="tkcalendar ausente: digite dd/mm/aaaa",
            style="Muted.TLabel",
        ).grid(row=1, column=0, columnspan=3, sticky="w", pady=(3, 0))
        data_inicial = ttk.Entry(frame, width=14)
        data_inicial.insert(0, primeiro_dia.strftime("%d/%m/%Y"))
        linha_campos = 2
    else:
        data_inicial = DateEntry(frame, date_pattern="dd/mm/yyyy", width=12)
        data_inicial.set_date(primeiro_dia)
        data_inicial.bind("<<DateEntrySelected>>", salvar_datas)
        linha_campos = 1

    data_inicial.grid(row=linha_campos, column=0, pady=(3, 0), sticky="w")
    data_inicial.bind("<FocusOut>", salvar_datas)
    data_inicial.bind("<KeyRelease>", salvar_datas)

    ttk.Label(frame, text="a").grid(row=linha_campos, column=1, padx=8, pady=(3, 0))

    if DateEntry is None:
        data_final = ttk.Entry(frame, width=14)
        data_final.insert(0, hoje.strftime("%d/%m/%Y"))
    else:
        data_final = DateEntry(frame, date_pattern="dd/mm/yyyy", width=12)
        data_final.set_date(hoje)
        data_final.bind("<<DateEntrySelected>>", salvar_datas)

    data_final.grid(row=linha_campos, column=2, pady=(3, 0), sticky="w")
    data_final.bind("<FocusOut>", salvar_datas)
    data_final.bind("<KeyRelease>", salvar_datas)

    salvar_datas()
    return frame
