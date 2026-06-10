from datetime import datetime

from conecta_banco import executar_consulta


TIPOS_VALIDOS = {"VENDA", "BONIFICADO"}
STATUS_VALIDOS = {"TOTAL", "PARCIAL", "AGUARDANDO FATURAMENTO", "AGUARDANDO ENTREGA"}

resultado_tipo_sql = []
resultado_status_sql = []
codigo_fornecedor_sql = ""
codigo_filial_sql = ""
codigo_comprador_sql = ""
data_inicial_sql = ""
data_final_sql = ""
dados = []
colunas_dados = []
sql_geral = ""


class ValidacaoErro(ValueError):
    pass


def _normalizar_opcoes(valor):
    if isinstance(valor, str):
        itens = [item.strip().strip("'").strip('"') for item in valor.split(",")]
    else:
        itens = [str(item).strip().strip("'").strip('"') for item in valor]

    return [item.upper() for item in itens if item]


def atualizar_resultado_tipo_sql(novo_valor):
    global resultado_tipo_sql
    resultado_tipo_sql = _normalizar_opcoes(novo_valor)


def atualizar_resultado_status_sql(novo_valor):
    global resultado_status_sql
    resultado_status_sql = _normalizar_opcoes(novo_valor)


def atualizar_codigo_fornecedor_sql(novo_valor):
    from frame_forn_comp import atualiza_campo_fornecedor, campo_fornecedor

    global codigo_fornecedor_sql
    codigo_fornecedor_sql = str(novo_valor or "").strip()
    atualiza_campo_fornecedor(campo_fornecedor, codigo_fornecedor_sql)


def atualiza_codigo_filial_sql(novo_valor):
    from frame_filial import atualiza_campo_filial, campo_filial

    global codigo_filial_sql
    codigo_filial_sql = str(novo_valor or "").strip()
    atualiza_campo_filial(campo_filial, codigo_filial_sql)


def atualiza_codigo_comprador_sql(novo_valor):
    from frame_forn_comp import atualiza_campo_comprador, campo_comprador

    global codigo_comprador_sql
    codigo_comprador_sql = str(novo_valor or "").strip()
    atualiza_campo_comprador(campo_comprador, codigo_comprador_sql)


def atualizar_data_inicial_sql(novo_valor):
    global data_inicial_sql
    data_inicial_sql = str(novo_valor or "").strip()


def atualizar_data_final_sql(novo_valor):
    global data_final_sql
    data_final_sql = str(novo_valor or "").strip()


def atualizar_resultado_consulta_geral(novo_valor):
    global dados
    dados = list(novo_valor or [])
    from treeview import preencher_tree

    preencher_tree(dados)


def _ler_campo(nome_modulo, nome_campo):
    modulo = __import__(nome_modulo, fromlist=[nome_campo])
    campo = getattr(modulo, nome_campo)
    return campo.get().strip()


def _parse_lista_numerica(valor, nome_campo, obrigatorio=True):
    valor = str(valor or "").strip()
    if not valor:
        if obrigatorio:
            raise ValidacaoErro(f"Informe ao menos um codigo no campo {nome_campo}.")
        return []

    itens = [item.strip() for item in valor.split(",") if item.strip()]
    invalidos = [item for item in itens if not item.isdigit()]
    if invalidos:
        exemplo = "1, 2, 3"
        raise ValidacaoErro(
            f"O campo {nome_campo} aceita apenas numeros separados por virgula. "
            f"Valor invalido: {', '.join(invalidos)}. Exemplo: {exemplo}."
        )

    return [int(item) for item in itens]


def _validar_opcoes(opcoes, permitidas, nome_campo):
    if not opcoes:
        raise ValidacaoErro(f"Selecione ao menos uma opcao em {nome_campo}.")

    invalidas = [opcao for opcao in opcoes if opcao not in permitidas]
    if invalidas:
        raise ValidacaoErro(f"Opcao invalida em {nome_campo}: {', '.join(invalidas)}.")

    return opcoes


def _validar_data(valor, nome_campo):
    if not valor:
        raise ValidacaoErro(f"Informe a data de {nome_campo}.")

    formatos = ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y")
    for formato in formatos:
        try:
            return datetime.strptime(valor, formato).date()
        except ValueError:
            pass

    raise ValidacaoErro(
        f"Data de {nome_campo} invalida. Use o calendario do campo ou digite no formato dd/mm/aaaa."
    )


def _adicionar_lista_parametros(prefixo, valores, parametros):
    placeholders = []
    for indice, valor in enumerate(valores):
        chave = f"{prefixo}_{indice}"
        parametros[chave] = valor
        placeholders.append(f":{chave}")
    return ", ".join(placeholders)


def _montar_sql():
    filiais = _parse_lista_numerica(_ler_campo("frame_filial", "campo_filial"), "FILIAL")
    fornecedores = _parse_lista_numerica(
        _ler_campo("frame_forn_comp", "campo_fornecedor"),
        "FORNECEDOR",
        obrigatorio=False,
    )
    compradores = _parse_lista_numerica(_ler_campo("frame_forn_comp", "campo_comprador"), "COMPRADOR")
    tipos = _validar_opcoes(resultado_tipo_sql, TIPOS_VALIDOS, "TIPO DO PEDIDO")
    statuses = _validar_opcoes(resultado_status_sql, STATUS_VALIDOS, "STATUS DO PEDIDO")

    data_inicial = _validar_data(data_inicial_sql, "inicio")
    data_final = _validar_data(data_final_sql, "fim")
    if data_inicial > data_final:
        raise ValidacaoErro("A data inicial nao pode ser maior que a data final.")

    parametros = {
        "data_inicial": data_inicial.strftime("%Y-%m-%d"),
        "data_final": data_final.strftime("%Y-%m-%d"),
    }

    filiais_sql = _adicionar_lista_parametros("filial", filiais, parametros)
    compradores_sql = _adicionar_lista_parametros("comprador", compradores, parametros)
    tipos_sql = _adicionar_lista_parametros("tipo", tipos, parametros)
    statuses_sql = _adicionar_lista_parametros("status", statuses, parametros)

    fornecedores_sql = ""
    if fornecedores:
        fornecedores_sql = (
            "AND codfornec IN ("
            + _adicionar_lista_parametros("fornecedor", fornecedores, parametros)
            + ")"
        )

    sql = f"""
        SELECT
            dtemissao,
            codfilial,
            numped,
            codfornec,
            fornecedor,
            codcomprador,
            vltotal,
            tipo_pedido,
            status_entrega,
            COALESCE(NULLIF(LISTAGG(NUMNOTA, ', ') WITHIN GROUP (ORDER BY NUMNOTA), ''), ' ') AS notas_fiscais,
            TO_CHAR(prev_entrega, 'DD/MM/YYYY') AS prev_ent,
            TRUNC(SYSDATE - dtemissao) AS dias,
            COALESCE(obs, ' ') AS obs,
            dtfatur
        FROM (
            SELECT
                p.codfornec,
                f.fornecedor,
                p.numped,
                p.dtemissao,
                p.vltotal,
                p.codfilial,
                p.codcomprador,
                pn.numnota,
                f.prazoentrega,
                MAX(CASE
                    WHEN ABS(p.vltotal - p.vlentregue) <= 0.1 THEN 'TOTAL'
                    WHEN p.vlentregue = 0 AND EXISTS (
                        SELECT 1 FROM pcmovpreent WHERE numped = p.numped
                    ) THEN 'AGUARDANDO ENTREGA'
                    WHEN p.vlentregue = 0 AND NOT EXISTS (
                        SELECT 1 FROM pcmovpreent WHERE numped = p.numped
                    ) THEN 'AGUARDANDO FATURAMENTO'
                    ELSE 'PARCIAL'
                END) AS status_entrega,
                MAX(CASE
                    WHEN p.tipobonific = 'B' THEN 'BONIFICADO'
                    WHEN p.tipobonific = 'N' THEN 'VENDA'
                END) AS tipo_pedido,
                (p.dtemissao + f.prazoentrega + 1) AS prev_entrega,
                p.obs,
                p.dtfatur
            FROM
                pcpedido p
                LEFT JOIN pcfornec f ON p.codfornec = f.codfornec
                LEFT JOIN pcmovpreent pn ON p.numped = pn.numped
                LEFT JOIN pcnfent n ON pn.numtransent = n.numtransent
            WHERE
                p.codfilial IN ({filiais_sql})
                AND p.dtemissao BETWEEN TO_DATE(:data_inicial, 'YYYY-MM-DD') AND TO_DATE(:data_final, 'YYYY-MM-DD')
                AND p.codcomprador IN ({compradores_sql})
            GROUP BY
                p.codfornec,
                f.fornecedor,
                p.numped,
                p.dtemissao,
                p.vltotal,
                p.codfilial,
                p.codcomprador,
                pn.numnota,
                f.prazoentrega,
                p.obs,
                p.dtfatur
        ) subquery
        WHERE
            status_entrega IN ({statuses_sql})
            AND tipo_pedido IN ({tipos_sql})
            {fornecedores_sql}
        GROUP BY
            codfornec,
            fornecedor,
            numped,
            dtemissao,
            vltotal,
            codfilial,
            codcomprador,
            status_entrega,
            tipo_pedido,
            prev_entrega,
            obs,
            dtfatur
        ORDER BY
            dtemissao
    """

    return sql, parametros


def gera_sql_geral():
    global sql_geral, dados, colunas_dados

    sql_geral, parametros = _montar_sql()
    dados, colunas_dados = executar_consulta(sql_geral, parametros)

    from treeview import preencher_tree

    preencher_tree(dados)
    return dados


def obter_ultima_consulta():
    return list(dados), list(colunas_dados)
