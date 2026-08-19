from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter


class FormatadorExcel:

    def formatar(self, caminho):

        wb = load_workbook(caminho)
        azul = PatternFill("solid", fgColor="1F4E78")
        verde = PatternFill("solid", fgColor="C6EFCE")
        amarelo = PatternFill("solid", fgColor="FFEB9C")
        vermelho = PatternFill("solid", fgColor="FFC7CE")

        for ws in wb.worksheets:

            self._formatar_cabecalho(ws, azul)
            self._formatar_larguras(ws)
            self._formatar_status(ws, verde, amarelo, vermelho)
            self._formatar_valores_monetarios(ws)

        wb.save(caminho)

    @staticmethod
    def _formatar_cabecalho(ws, preenchimento):

        for cell in ws[1]:

            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = preenchimento
            cell.alignment = Alignment(horizontal="center", vertical="center")

        ws.freeze_panes = "A2"

        if ws.max_row > 1:
            ws.auto_filter.ref = ws.dimensions

    @staticmethod
    def _formatar_larguras(ws):

        for coluna in ws.columns:

            tamanho = 0
            letra = get_column_letter(coluna[0].column)

            for cell in coluna:
                try:
                    tamanho = max(tamanho, len(str(cell.value or "")))
                except Exception:
                    pass

            ws.column_dimensions[letra].width = min(max(tamanho + 2, 12), 50)

    @staticmethod
    def _formatar_status(ws, verde, amarelo, vermelho):

        headers = {cell.value: cell.column for cell in ws[1]}
        if "Status" not in headers:
            return

        coluna_status = headers["Status"]
        for row in range(2, ws.max_row + 1):

            status = str(ws.cell(row, coluna_status).value or "").upper()
            if status == "OK":
                preenchimento = verde

            elif "DIVERGENTE" in status or "SEM PREÇO" in status:
                preenchimento = amarelo

            else:
                preenchimento = vermelho

            for coluna in range(1, ws.max_column + 1):
                ws.cell(row, coluna).fill = preenchimento

    @staticmethod
    def _formatar_valores_monetarios(ws):

        headers = {cell.value: cell.column for cell in ws[1]}
        colunas_monetarias = [
            "Valor Unitário NF",
            "Preço Cotado",
            "Diferença Preço",
            "Valor Unitário",
            "Valor Total",
        ]
        for nome_coluna in colunas_monetarias:
            if nome_coluna not in headers:
                continue

            coluna = headers[nome_coluna]
            for row in range(2, ws.max_row + 1):

                ws.cell(row, coluna).number_format = "R$ #,##0.00"
