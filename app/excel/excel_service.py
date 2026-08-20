import pandas as pd

from app.excel.formatador_excel import FormatadorExcel


class ExcelService:

    def __init__(self):
        self.formatador = FormatadorExcel()

    def salvar(self, resultado, dados_nf, caminho_saida):
        resumo = self._criar_resumo(resultado)
        lancamento = self._criar_lancamento(resultado)
        divergencias = self._criar_divergencias(resultado)
        df_itens_nf = self._criar_itens_nf(dados_nf)

        with pd.ExcelWriter(caminho_saida, engine="openpyxl") as writer:

            resultado.to_excel(writer, sheet_name="Conferência NF", index=False)
            df_itens_nf.to_excel(writer, sheet_name="Itens NF", index=False)
            resumo.to_excel(writer, sheet_name="Resumo", index=False)
            lancamento.to_excel(writer, sheet_name="Lançamento", index=False)
            divergencias.to_excel(writer, sheet_name="Divergências", index=False)

        self.formatador.formatar(caminho_saida)

    @staticmethod
    def _criar_resumo(resultado):

        if resultado.empty:

            return pd.DataFrame({"Status": ["NENHUM ITEM"], "Quantidade": [0]})

        resumo = resultado["Status"].value_counts().reset_index()
        resumo.columns = ["Status", "Quantidade"]
        return resumo

    @staticmethod
    def _criar_lancamento(resultado):

        if resultado.empty:
            return resultado.copy()

        colunas = [
            "Ordem NF",
            "NF",
            "Pedido NF",
            "Código NF",
            "Ordem Compra",
            "Item Interno",
            "Qtd Utilizada",
            "Preço Cotado",
            "Status",
        ]

        lancamento = resultado[colunas].copy()
        lancamento = lancamento[lancamento["Qtd Utilizada"].notna()]
        lancamento["Qtd Utilizada"] = pd.to_numeric(
            lancamento["Qtd Utilizada"],
            errors="coerce"
        )
        lancamento = lancamento[lancamento["Qtd Utilizada"] > 0]

        return lancamento.sort_values(by=["Ordem NF"], kind="stable")

    @staticmethod
    def _criar_divergencias(resultado):

        if resultado.empty:
            return resultado.copy()

        return resultado[resultado["Status"].astype(str).str.upper() != "OK"].copy()

    @staticmethod
    def _criar_itens_nf(dados_nf):

        itens_nf = []

        for item in dados_nf.itens:

            itens_nf.append(
                {
                    "Ordem NF": item.ordem_nf + 1,
                    "NF": item.nf,
                    "Pedido": item.pedido_nf,
                    "Código": item.codigo,
                    "Descrição": item.descricao,
                    "Quantidade": float(item.quantidade),
                    "Valor Unitário": float(item.valor_unitario),
                    "Valor Total": float(item.valor_total),
                }
            )

        return pd.DataFrame(itens_nf)
