from tkinter import messagebox

from ui_theme import PALETTE


_status_var = None
_status_label = None


def registrar_status(status_var, status_label=None):
    global _status_var, _status_label
    _status_var = status_var
    _status_label = status_label


def set_status(mensagem, nivel="info"):
    if _status_var is not None:
        _status_var.set(mensagem)

    if _status_label is not None:
        cores = {
            "info": PALETTE["muted"],
            "success": PALETTE["success"],
            "warning": PALETTE["warning"],
            "error": PALETTE["error"],
        }
        _status_label.configure(foreground=cores.get(nivel, PALETTE["muted"]))


def _detalhes_tecnicos(erro):
    if erro is None:
        return ""

    linhas = [f"{type(erro).__name__}: {erro}"]
    causa = getattr(erro, "__cause__", None)
    while causa is not None:
        linhas.append(f"Causado por {type(causa).__name__}: {causa}")
        causa = getattr(causa, "__cause__", None)

    return "\n\nDetalhes tecnicos:\n" + "\n".join(linhas)


def mostrar_erro(titulo, mensagem, erro=None):
    set_status(mensagem, "error")
    messagebox.showerror(titulo, mensagem + _detalhes_tecnicos(erro))


def mostrar_aviso(titulo, mensagem):
    set_status(mensagem, "warning")
    messagebox.showwarning(titulo, mensagem)


def mostrar_sucesso(titulo, mensagem, exibir_popup=False):
    set_status(mensagem, "success")
    if exibir_popup:
        messagebox.showinfo(titulo, mensagem)
