from tkinter import ttk

from app_feedback import mostrar_aviso, mostrar_erro, mostrar_sucesso, set_status
from exporta_excell import exporta_excell


def botao_exportar(root):
    botao = ttk.Button(root, text="Exportar Excel")

    def executar_exportacao():
        botao.state(["disabled"])
        set_status("Preparando exportacao...", "info")
        botao.update_idletasks()

        try:
            arquivo = exporta_excell()
        except ValueError as erro:
            mostrar_aviso("Nada para exportar", str(erro))
        except PermissionError as erro:
            mostrar_erro(
                "Arquivo em uso",
                "Nao foi possivel salvar a planilha. Feche o arquivo Excel se ele estiver aberto e tente novamente.",
                erro,
            )
        except Exception as erro:
            mostrar_erro(
                "Erro na exportacao",
                "Nao foi possivel gerar a planilha. O detalhe tecnico abaixo ajuda a localizar a causa.",
                erro,
            )
        else:
            if arquivo:
                mostrar_sucesso("Exportacao concluida", f"Planilha salva em: {arquivo}", exibir_popup=True)
            else:
                set_status("Exportacao cancelada pelo usuario.", "info")
        finally:
            botao.state(["!disabled"])

    botao.configure(command=executar_exportacao)
    botao.pack(fill="x")

    return botao
