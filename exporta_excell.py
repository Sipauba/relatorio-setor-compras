from tkinter import filedialog

from conecta_banco import eh_lob
from variaveis import obter_ultima_consulta


CORES_STATUS = {
    "TOTAL": "C6EFCE",
    "PARCIAL": "DCEBFF",
    "AGUARDANDO FATURAMENTO": "FFC7CE",
    "AGUARDANDO ENTREGA": "FFF2CC",
}


def _normalizar_coluna(nome):
    return str(nome or "").strip().upper()


def _indice_colunas(ws):
    return {_normalizar_coluna(cell.value): cell.column for cell in ws[1]}


def _valor_exportavel(valor):
    if eh_lob(valor):
        return ""
    return valor


def _ajustar_larguras(ws):
    for coluna in ws.columns:
        tamanho = 0
        letra = coluna[0].column_letter
        for cell in coluna:
            tamanho = max(tamanho, len(str(cell.value or "")))
        ws.column_dimensions[letra].width = min(max(tamanho + 2, 10), 55)


def _formatar_planilha(arquivo):
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill

    wb = openpyxl.load_workbook(arquivo)
    ws = wb.active
    colunas = _indice_colunas(ws)

    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    header_fill = PatternFill(start_color="E8EEF7", end_color="E8EEF7", fill_type="solid")
    header_font = Font(bold=True, color="172033")
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")

    status_col = colunas.get("STATUS_ENTREGA")
    if status_col:
        for row in range(2, ws.max_row + 1):
            cell = ws.cell(row=row, column=status_col)
            cor = CORES_STATUS.get(str(cell.value or "").upper())
            if cor:
                cell.fill = PatternFill(start_color=cor, end_color=cor, fill_type="solid")

    vltotal_col = colunas.get("VLTOTAL")
    if vltotal_col:
        for row in range(2, ws.max_row + 1):
            cell = ws.cell(row=row, column=vltotal_col)
            cell.number_format = '#,##0.00'

    for nome_coluna in ("DTEMISSAO", "DTFATUR"):
        coluna = colunas.get(nome_coluna)
        if coluna:
            for row in range(2, ws.max_row + 1):
                ws.cell(row=row, column=coluna).number_format = "DD/MM/YYYY"

    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=1, max_col=ws.max_column):
        for cell in row:
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

    for nome_coluna in ("FORNECEDOR", "OBS"):
        coluna = colunas.get(nome_coluna)
        if coluna:
            for row in range(2, ws.max_row + 1):
                ws.cell(row=row, column=coluna).alignment = Alignment(
                    horizontal="left",
                    vertical="center",
                    wrap_text=True,
                )

    _ajustar_larguras(ws)
    wb.save(arquivo)


def exporta_excell():
    try:
        import pandas as pd
    except ImportError as exc:
        raise RuntimeError(
            "Dependencia ausente para exportar Excel. Instale pandas e openpyxl neste ambiente."
        ) from exc

    dados, colunas = obter_ultima_consulta()
    if not dados:
        raise ValueError("Faca uma pesquisa antes de exportar a planilha.")

    output_file = filedialog.asksaveasfilename(
        title="Escolha o local e o nome do arquivo Excel",
        defaultextension=".xlsx",
        filetypes=[("Planilha Excel", "*.xlsx")],
    )
    if not output_file:
        return None

    linhas = [[_valor_exportavel(cell) for cell in row] for row in dados]
    df = pd.DataFrame(linhas, columns=colunas)
    df.to_excel(output_file, index=False, engine="openpyxl")

    _formatar_planilha(output_file)
    return output_file
