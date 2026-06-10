import tkinter as tk
from tkinter import ttk

from app_feedback import registrar_status
from botao_exportar import botao_exportar
from botao_pesquisar import botao_pesquisar
from frame_data import frame_data
from frame_filial import frame_filial
from frame_forn_comp import frame_forn_comp
from frame_status import frame_status
from frame_tipo import frame_tipo
from label_assinatura import label_assinatura
from treeview import treeview
from ui_theme import aplicar_tema, centralizar_janela


def frame_aba_1(parent, status_var):
    frame = ttk.Frame(parent, padding=16, style="App.TFrame")
    frame.columnconfigure(0, weight=1)
    frame.rowconfigure(2, weight=1)

    cabecalho = ttk.Frame(frame, style="App.TFrame")
    cabecalho.grid(row=0, column=0, sticky="ew")
    cabecalho.columnconfigure(0, weight=1)

    ttk.Label(cabecalho, text="Follow Up de Compras", style="Title.TLabel").grid(
        row=0,
        column=0,
        sticky="w",
    )
    ttk.Label(
        cabecalho,
        text="Acompanhamento de pedidos, entregas, faturamento e exportacao para Excel",
        style="Subtitle.TLabel",
    ).grid(row=1, column=0, sticky="w", pady=(2, 0))

    filtros = ttk.Frame(frame, padding=12, style="Panel.TFrame")
    filtros.grid(row=1, column=0, sticky="ew", pady=(14, 12))
    filtros.columnconfigure(0, weight=1)
    filtros.columnconfigure(1, weight=1)
    filtros.columnconfigure(2, weight=1)
    filtros.columnconfigure(3, weight=1)
    filtros.columnconfigure(4, weight=0)

    grupo_principal = ttk.LabelFrame(filtros, text="Identificacao", padding=10)
    grupo_principal.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
    frame_filial(grupo_principal)
    frame_forn_comp(grupo_principal)

    grupo_periodo = ttk.LabelFrame(filtros, text="Periodo", padding=10)
    grupo_periodo.grid(row=0, column=1, sticky="nsew", padx=(0, 10))
    frame_data(grupo_periodo)

    grupo_tipo = ttk.LabelFrame(filtros, text="Tipo do pedido", padding=10)
    grupo_tipo.grid(row=0, column=2, sticky="nsew", padx=(0, 10))
    frame_tipo(grupo_tipo)

    grupo_status = ttk.LabelFrame(filtros, text="Status do pedido", padding=10)
    grupo_status.grid(row=0, column=3, sticky="nsew", padx=(0, 10))
    frame_status(grupo_status)

    grupo_acoes = ttk.LabelFrame(filtros, text="Acoes", padding=10)
    grupo_acoes.grid(row=0, column=4, sticky="nsew")
    botao_pesquisar(grupo_acoes)
    botao_exportar(grupo_acoes)

    resultado = ttk.LabelFrame(frame, text="Resultado da consulta", padding=8)
    resultado.grid(row=2, column=0, sticky="nsew")
    resultado.columnconfigure(0, weight=1)
    resultado.rowconfigure(0, weight=1)
    treeview(resultado)

    rodape = ttk.Frame(frame, style="Footer.TFrame")
    rodape.grid(row=3, column=0, sticky="ew", pady=(10, 0))
    rodape.columnconfigure(0, weight=1)

    status_label = ttk.Label(rodape, textvariable=status_var, style="Status.TLabel")
    status_label.pack(side="left")
    registrar_status(status_var, status_label)
    label_assinatura(rodape)

    return frame


def frame_aba_2(parent):
    frame = ttk.Frame(parent, padding=24, style="App.TFrame")
    ttk.Label(frame, text="Pedidos Pendentes", style="Title.TLabel").pack(anchor="w")
    ttk.Label(frame, text="Area reservada para proximas melhorias.", style="Subtitle.TLabel").pack(
        anchor="w",
        pady=(4, 0),
    )
    return frame


def criar_app():
    root = tk.Tk()
    root.title("Follow Up - Setor de Compras")
    root.minsize(1040, 680)
    centralizar_janela(root, 1180, 720)
    aplicar_tema(root)

    status_var = tk.StringVar(value="Pronto para consultar.")

    notebook = ttk.Notebook(root)
    notebook.pack(expand=True, fill="both")
    notebook.add(frame_aba_1(notebook, status_var), text="Informacoes Gerais")
    notebook.add(frame_aba_2(notebook), text="Pedidos Pendentes")

    return root


if __name__ == "__main__":
    criar_app().mainloop()
