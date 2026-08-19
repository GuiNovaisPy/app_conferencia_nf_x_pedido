import pandas as pd

from app.config.configuracoes import Configuracoes


class PlanilhaService:

    def carregar(self, caminho):
        excel = pd.ExcelFile(caminho)

        melhor_df = None
        melhor_aba = None
        maior_numero_linhas = -1

        for aba in excel.sheet_names:

            df = pd.read_excel(caminho, sheet_name=aba)
            df = df.dropna(how="all")

            if len(df) > maior_numero_linhas:
                maior_numero_linhas = len(df)
                melhor_df = df
                melhor_aba = aba

        if melhor_df is None:
            raise Exception("Não foi possível encontrar dados na planilha.")

        melhor_df.columns = [str(c).strip() for c in melhor_df.columns]
        return melhor_df, melhor_aba

    def validar(self, df):
        faltantes = [
            coluna
            for coluna in Configuracoes.COLUNAS_OBRIGATORIAS
            if coluna not in df.columns
        ]

        if faltantes:
            raise Exception(
                "A planilha não possui as colunas esperadas:\n\n" + "\n".join(faltantes)
            )
