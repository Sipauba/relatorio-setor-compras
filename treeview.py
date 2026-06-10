from datetime import date, datetime
from decimal import Decimal
from tkinter import ttk


COLUNAS = (
    "dtemissao",
    "codfilial",
    "numped",
    "codfornec",
    "fornecedor",
    "codcomprador",
    "vltotal",
    "tipo_pedido",
    "status_entrega",
    "notas_fiscais",
    "prev_ent",
    "dias",
    "obs",
    "dtfatur",
)

CABECALHOS = (
    "DT EMISSAO",
    "FILIAL",
    "PEDIDO",
    "COD FORN",
    "FORNECEDOR",
    "COMPRADOR",
    "VL PEDIDO",
    "TIPO",
    "SITUACAO",
    "NF",
    "PREV ENT.",
    "DIAS",
    "OBS",
    "DT FATUR.",
)

LARGURAS = (90, 62, 82, 82, 250, 92, 105, 110, 175, 125, 95, 62, 260, 95)

tree = None


def _formatar_moeda(valor):
    try:
        numero = float(valor)
    except (TypeError, ValueError):
        return "" if valor is None else str(valor)

    texto = f"{numero:,.2f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def _formatar_data(valor):
    if valor is None:
        return ""
    if isinstance(valor, (datetime, date)):
        return valor.strftime("%d/%m/%Y")
    return str(valor)


def _formatar_valor(valor, indice):
    if indice in (0, 10, 13):
        return _formatar_data(valor)
    if indice == 6:
        return _formatar_moeda(valor)
    if isinstance(valor, Decimal):
        return str(valor)
    return "" if valor is None else str(valor)


def _tag_status(linha):
    if len(linha) < 9:
        return ""

    status = str(linha[8]).upper()
    return {
        "TOTAL": "status_total",
        "PARCIAL": "status_parcial",
        "AGUARDANDO FATURAMENTO": "status_faturamento",
        "AGUARDANDO ENTREGA": "status_entrega",
    }.get(status, "")


def treeview(root):
    global tree

    container = ttk.Frame(root)
    container.pack(expand=True, fill="both")
    container.columnconfigure(0, weight=1)
    container.rowconfigure(0, weight=1)

    tree = ttk.Treeview(container, columns=COLUNAS, show="headings", selectmode="browse")

    for coluna, cabecalho, largura in zip(COLUNAS, CABECALHOS, LARGURAS):
        tree.heading(coluna, text=cabecalho)
        tree.column(coluna, width=largura, minwidth=55, anchor="center", stretch=False)

    tree.column("fornecedor", anchor="w")
    tree.column("obs", anchor="w")

    scrollbar_y = ttk.Scrollbar(container, orient="vertical", command=tree.yview)
    scrollbar_x = ttk.Scrollbar(container, orient="horizontal", command=tree.xview)
    tree.configure(yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)

    tree.grid(row=0, column=0, sticky="nsew")
    scrollbar_y.grid(row=0, column=1, sticky="ns")
    scrollbar_x.grid(row=1, column=0, sticky="ew")

    tree.tag_configure("status_total", background="#ecfdf3", foreground="#166534")
    tree.tag_configure("status_parcial", background="#eff6ff", foreground="#1d4ed8")
    tree.tag_configure("status_faturamento", background="#fef2f2", foreground="#991b1b")
    tree.tag_configure("status_entrega", background="#fffbeb", foreground="#92400e")

    return tree


def preencher_tree(linhas):
    if tree is None:
        return

    tree.delete(*tree.get_children())

    for linha in linhas:
        valores = [_formatar_valor(valor, indice) for indice, valor in enumerate(linha[: len(COLUNAS)])]
        tag = _tag_status(linha)
        tags = (tag,) if tag else ()
        tree.insert("", "end", values=valores, tags=tags)
