import os

from credenciais_oracle import host, senha, servico, usuario


try:
    import cx_Oracle
except ImportError as exc:
    cx_Oracle = None
    _erro_importacao = exc
else:
    _erro_importacao = None


CLIENT_ORACLE_PADRAO = r"P://instantclient_21_10"

_cliente_iniciado = False
_conexao = None


class BancoErro(RuntimeError):
    pass


def _validar_configuracao():
    if cx_Oracle is None:
        raise BancoErro(
            "A biblioteca cx_Oracle nao esta instalada neste ambiente. "
            "Instale a dependencia ou execute o programa no computador onde ela ja esta configurada."
        ) from _erro_importacao

    campos_vazios = [
        nome
        for nome, valor in {
            "host": host,
            "servico": servico,
            "usuario": usuario,
            "senha": senha,
        }.items()
        if not str(valor or "").strip()
    ]
    if campos_vazios:
        campos = ", ".join(campos_vazios)
        raise BancoErro(f"Configuracao do Oracle incompleta em credenciais_oracle.py: {campos}.")


def _iniciar_cliente_oracle():
    global _cliente_iniciado

    if _cliente_iniciado:
        return

    diretorio_client = os.getenv("ORACLE_CLIENT_DIR", CLIENT_ORACLE_PADRAO)
    if diretorio_client and not os.path.exists(diretorio_client):
        raise BancoErro(
            "Oracle Instant Client nao encontrado. "
            f"Diretorio configurado: {diretorio_client}. "
            "Ajuste o mapeamento da unidade P: ou defina a variavel ORACLE_CLIENT_DIR."
        )

    try:
        if diretorio_client:
            cx_Oracle.init_oracle_client(lib_dir=diretorio_client)
        else:
            cx_Oracle.init_oracle_client()
    except Exception as exc:
        mensagem = str(exc)
        if "already been initialized" not in mensagem:
            raise BancoErro("Nao foi possivel iniciar o Oracle Instant Client.") from exc

    _cliente_iniciado = True


def get_connection():
    global _conexao

    _validar_configuracao()
    _iniciar_cliente_oracle()

    if _conexao is None:
        try:
            _conexao = cx_Oracle.connect(usuario, senha, f"{host}/{servico}")
        except Exception as exc:
            raise BancoErro(
                "Nao foi possivel conectar ao banco Oracle. "
                "Confira rede/VPN, credenciais e disponibilidade do servico."
            ) from exc

    return _conexao


def executar_consulta(sql, parametros=None):
    parametros = parametros or {}
    cursor = get_connection().cursor()
    try:
        cursor.execute(sql, parametros)
        colunas = [descricao[0] for descricao in (cursor.description or [])]
        dados = cursor.fetchall()
    except Exception as exc:
        raise BancoErro("Erro ao executar a consulta no banco de dados.") from exc
    finally:
        cursor.close()

    return dados, colunas


def eh_lob(valor):
    return cx_Oracle is not None and isinstance(valor, cx_Oracle.LOB)
