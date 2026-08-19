from tkinter import filedialog

from app.config.configuracoes import Configuracoes


class SelecaoArquivos:

    @staticmethod
    def arquivo(parent, titulo, tipos):

        return filedialog.askopenfilename(parent=parent, title=titulo, filetypes=tipos)

    @staticmethod
    def planilha(parent):

        return SelecaoArquivos.arquivo(
            parent,
            "Selecione a planilha de pedidos",
            [("Planilhas Excel", "*.xlsx *.xls")],
        )

    @staticmethod
    def nota_fiscal(parent):

        return SelecaoArquivos.arquivo(
            parent, "Selecione a Nota Fiscal", [("Nota Fiscal em PDF", "*.pdf")]
        )

    @staticmethod
    def saida(parent):

        return filedialog.asksaveasfilename(
            parent=parent,
            title="Salvar resultado da conferência",
            defaultextension=".xlsx",
            filetypes=[("Arquivo Excel", "*.xlsx")],
            initialfile=(Configuracoes.NOME_ARQUIVO_SAIDA),
        )
