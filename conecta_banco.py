import os

from credenciais_oracle import host, senha, servico, usuario


try:
    import oracledb as oracle_db
except ImportError as exc_oracledb:
    try:
        import cx_Oracle as oracle_db
    except ImportError:
        oracle_db = None
        _erro_importacao = exc_oracledb
    else:
        _erro_importacao = None
else:
    _erro_importacao = None


CLIENT_ORACLE_PADRAO = r"P://instantclient_21_10"

_cliente_iniciado = False
_conexao = None


class BancoErro(RuntimeError):
    pass


def _validar_configuracao():
    if oracle_db is None:
        raise BancoErro(
            "A biblioteca oracledb nao esta instalada neste ambiente. "
            "Instale com: python -m pip install oracledb"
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
            oracle_db.init_oracle_client(lib_dir=diretorio_client)
        else:
            oracle_db.init_oracle_client()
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
            _conexao = oracle_db.connect(user=usuario, password=senha, dsn=f"{host}/{servico}")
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
    return oracle_db is not None and isinstance(valor, oracle_db.LOB)
