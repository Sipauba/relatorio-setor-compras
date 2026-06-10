from tkinter import ttk

from app_feedback import mostrar_aviso, mostrar_erro, mostrar_sucesso, set_status
from conecta_banco import BancoErro
from variaveis import ValidacaoErro, gera_sql_geral


def botao_pesquisar(root):
    botao = ttk.Button(root, text="Pesquisar", style="Accent.TButton")

    def executar_pesquisa():
        botao.state(["disabled"])
        set_status("Consultando pedidos...", "info")
        botao.update_idletasks()

        try:
            resultado = gera_sql_geral()
        except ValidacaoErro as erro:
            mostrar_aviso("Filtros incompletos", str(erro))
        except BancoErro as erro:
            mostrar_erro(
                "Erro na consulta",
                "Nao foi possivel consultar os pedidos. Confira a configuracao do banco e tente novamente.",
                erro,
            )
        except Exception as erro:
            mostrar_erro(
                "Erro inesperado",
                "A pesquisa falhou antes de concluir. O detalhe tecnico abaixo ajuda a localizar a causa.",
                erro,
            )
        else:
            mostrar_sucesso("Pesquisa concluida", f"{len(resultado)} registro(s) encontrado(s).")
        finally:
            botao.state(["!disabled"])

    botao.configure(command=executar_pesquisa)
    botao.pack(fill="x", pady=(0, 8))

    return botao
