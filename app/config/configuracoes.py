from decimal import Decimal


class Configuracoes:
    """
    Configurações gerais da aplicação.
    """

    TOLERANCIA_PRECO = Decimal("0.01")
    COLUNAS_OBRIGATORIAS = [
        "Pedido",
        "Ordem Compra",
        "Descrição",
        "Saldo",
        "Preço Cotado",
    ]
    NOME_ARQUIVO_SAIDA = "resultado_conferencia_NF.xlsx"
