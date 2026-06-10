from tkinter import Canvas, IntVar, StringVar, Toplevel, ttk

from app_feedback import mostrar_aviso, mostrar_erro
from conecta_banco import executar_consulta
from ui_theme import PALETTE, centralizar_janela
from variaveis import atualizar_codigo_fornecedor_sql


LIMITE_RESULTADOS = 200


def toplevel_fornecedor(root):
    janela = Toplevel(root)
    janela.title("Fornecedores")
    janela.configure(bg=PALETTE["background"])
    centralizar_janela(janela, 520, 500, root)
    janela.grab_set()

    resultado_fornecedor = []
    checkbox_vars = []
    status_var = StringVar(value="Digite um codigo ou parte do nome para pesquisar.")

    conteudo = ttk.Frame(janela, padding=12)
    conteudo.pack(fill="both", expand=True)
    conteudo.columnconfigure(0, weight=1)
    conteudo.rowconfigure(2, weight=1)

    filtros = ttk.LabelFrame(conteudo, text="Pesquisa", padding=10)
    filtros.grid(row=0, column=0, sticky="ew")
    filtros.columnconfigure(1, weight=1)

    ttk.Label(filtros, text="CODIGO").grid(row=0, column=0, sticky="w")
    campo_codigo = ttk.Entry(filtros, width=12)
    campo_codigo.grid(row=1, column=0, sticky="w", pady=(3, 0), padx=(0, 10))

    ttk.Label(filtros, text="FORNECEDOR").grid(row=0, column=1, sticky="w")
    campo_fornecedor = ttk.Entry(filtros)
    campo_fornecedor.grid(row=1, column=1, sticky="ew", pady=(3, 0), padx=(0, 10))

    canvas = Canvas(conteudo, borderwidth=0, highlightthickness=0, background="#ffffff")
    frame_canvas = ttk.Frame(canvas)
    scrollbar = ttk.Scrollbar(conteudo, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    ttk.Label(conteudo, textvariable=status_var, style="Muted.TLabel").grid(
        row=1,
        column=0,
        sticky="w",
        pady=(10, 6),
    )
    canvas.grid(row=2, column=0, sticky="nsew")
    scrollbar.grid(row=2, column=1, sticky="ns")
    canvas.create_window((0, 0), window=frame_canvas, anchor="nw")

    def atualizar_scroll(event=None):
        canvas.configure(scrollregion=canvas.bbox("all"))

    frame_canvas.bind("<Configure>", atualizar_scroll)

    def limpar_resultados():
        for widget in frame_canvas.winfo_children():
            widget.destroy()
        checkbox_vars.clear()
        resultado_fornecedor.clear()

    def desenhar_resultados():
        for i, (codigo, fornecedor) in enumerate(resultado_fornecedor):
            var = IntVar()
            checkbox_vars.append(var)
            ttk.Checkbutton(frame_canvas, text=f"{codigo} - {fornecedor}", variable=var).grid(
                row=i,
                column=0,
                sticky="w",
                padx=(8, 18),
                pady=2,
            )
        atualizar_scroll()

    def nova_consulta():
        codfornec = campo_codigo.get().strip()
        fornecedor = campo_fornecedor.get().strip()

        if codfornec and not codfornec.isdigit():
            mostrar_aviso("Codigo invalido", "O codigo do fornecedor deve conter apenas numeros.")
            return

        if not codfornec and not fornecedor:
            mostrar_aviso(
                "Filtro necessario",
                "Informe o codigo ou parte do nome do fornecedor antes de pesquisar.",
            )
            return

        if codfornec:
            sql = """
                SELECT codfornec, fornecedor
                FROM pcfornec
                WHERE codfornec = :codfornec
                ORDER BY fornecedor
            """
            parametros = {"codfornec": int(codfornec)}
        else:
            sql = """
                SELECT *
                FROM (
                    SELECT codfornec, fornecedor
                    FROM pcfornec
                    WHERE UPPER(fornecedor) LIKE '%' || UPPER(:fornecedor) || '%'
                    ORDER BY fornecedor
                )
                WHERE ROWNUM <= :limite
            """
            parametros = {"fornecedor": fornecedor, "limite": LIMITE_RESULTADOS}

        try:
            dados, _ = executar_consulta(sql, parametros)
        except Exception as erro:
            mostrar_erro(
                "Erro ao pesquisar fornecedor",
                "Nao foi possivel consultar fornecedores. Confira a conexao com o banco.",
                erro,
            )
            return

        limpar_resultados()
        resultado_fornecedor.extend(dados)
        desenhar_resultados()

        if resultado_fornecedor:
            status_var.set(f"{len(resultado_fornecedor)} fornecedor(es) encontrado(s).")
        else:
            status_var.set("Nenhum fornecedor encontrado para esse filtro.")

    ttk.Button(filtros, text="Pesquisar", style="Accent.TButton", command=nova_consulta).grid(
        row=1,
        column=2,
        sticky="e",
        pady=(3, 0),
    )

    acoes = ttk.Frame(conteudo)
    acoes.grid(row=3, column=0, columnspan=2, sticky="e", pady=(12, 0))

    def atualizar_selecao():
        lista_fornecedores = [
            resultado_fornecedor[i][0]
            for i, checkbox_var in enumerate(checkbox_vars)
            if checkbox_var.get()
        ]
        atualizar_codigo_fornecedor_sql(", ".join(map(str, lista_fornecedores)))
        janela.destroy()

    ttk.Button(acoes, text="Confirmar", style="Accent.TButton", command=atualizar_selecao).pack(
        side="left",
        padx=(0, 8),
    )
    ttk.Button(acoes, text="Cancelar", command=janela.destroy).pack(side="left")

    campo_fornecedor.bind("<Return>", lambda event: nova_consulta())
    campo_codigo.bind("<Return>", lambda event: nova_consulta())
    campo_codigo.focus_set()

    return janela
