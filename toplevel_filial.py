from tkinter import Canvas, IntVar, Toplevel, ttk

from app_feedback import mostrar_erro
from conecta_banco import executar_consulta
from ui_theme import PALETTE, centralizar_janela
from variaveis import atualiza_codigo_filial_sql


def _consultar_filiais():
    sql = "SELECT codigo, razaosocial FROM pcfilial WHERE dtexclusao IS NULL ORDER BY codigo"
    dados, _ = executar_consulta(sql)
    return dados


def toplevel_filial(root):
    janela = Toplevel(root)
    janela.title("Filiais")
    janela.configure(bg=PALETTE["background"])
    centralizar_janela(janela, 430, 460, root)
    janela.grab_set()

    try:
        resultado_filial = _consultar_filiais()
    except Exception as erro:
        janela.destroy()
        mostrar_erro(
            "Erro ao carregar filiais",
            "Nao foi possivel carregar a lista de filiais. Confira a conexao com o banco.",
            erro,
        )
        return None

    conteudo = ttk.Frame(janela, padding=12)
    conteudo.pack(fill="both", expand=True)
    conteudo.columnconfigure(0, weight=1)
    conteudo.rowconfigure(1, weight=1)

    ttk.Label(conteudo, text="Selecione uma ou mais filiais").grid(row=0, column=0, sticky="w", pady=(0, 8))

    canvas = Canvas(conteudo, borderwidth=0, highlightthickness=0, background="#ffffff")
    frame_canvas = ttk.Frame(canvas)
    scrollbar = ttk.Scrollbar(conteudo, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.grid(row=1, column=0, sticky="nsew")
    scrollbar.grid(row=1, column=1, sticky="ns")
    canvas.create_window((0, 0), window=frame_canvas, anchor="nw")

    def atualizar_scroll(event=None):
        canvas.configure(scrollregion=canvas.bbox("all"))

    frame_canvas.bind("<Configure>", atualizar_scroll)

    checkbox_vars = []
    for i, (codigo, razaosocial) in enumerate(resultado_filial):
        var = IntVar()
        checkbox_vars.append(var)
        ttk.Checkbutton(frame_canvas, text=f"{codigo} - {razaosocial}", variable=var).grid(
            row=i,
            column=0,
            sticky="w",
            padx=(8, 18),
            pady=2,
        )

    acoes = ttk.Frame(conteudo)
    acoes.grid(row=2, column=0, columnspan=2, sticky="e", pady=(12, 0))

    def atualizar_selecao():
        lista_filiais = [
            resultado_filial[i][0]
            for i, checkbox_var in enumerate(checkbox_vars)
            if checkbox_var.get()
        ]
        atualiza_codigo_filial_sql(", ".join(map(str, lista_filiais)))
        janela.destroy()

    ttk.Button(acoes, text="Confirmar", style="Accent.TButton", command=atualizar_selecao).pack(
        side="left",
        padx=(0, 8),
    )
    ttk.Button(acoes, text="Cancelar", command=janela.destroy).pack(side="left")

    return janela
