from pathlib import Path


class Identidade:

    NOME_APLICACAO = "Automação NF × Pedido × Ordem de Compra"
    SUBTITULO = "Conferência automática de Nota Fiscal"
    DESENVOLVIDO_POR = "Desenvolvido por Gustavo Goulart da Silva"
    BASE_DIR = Path(__file__).resolve().parent.parent
    CAMINHO_LOGO = BASE_DIR / "assets" / "hermes.jpeg"
