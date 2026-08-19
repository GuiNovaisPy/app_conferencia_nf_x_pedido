import re
from decimal import Decimal

import pdfplumber

from app.models.modelos import DadosNF, ItemNF
from app.utils.conversores import Conversor
from app.utils.normalizadores import Normalizador


class NFService:

    def extrair_numero_nf(self, texto):

        padroes = [
            r"N\s*[º°o.]?\s*\.?\s*" r"((?:\d{3}\.)+\d{3})" r"\s*S[ÉE]RIE\b",
            r"N\s*[º°o.]?\s*\.?\s*" r"(\d{5,})" r"\s*S[ÉE]RIE\b",
            r"N\s*[º°o.]?\s*\.?\s*" r"((?:\d{3}\.)+\d{3})" r"\s*SERIE\b",
            r"N\s*[º°o.]?\s*\.?\s*" r"(\d{5,})" r"\s*SERIE\b",
        ]

        for padrao in padroes:

            resultado = re.search(padrao, texto, re.IGNORECASE)
            if resultado:

                numero = resultado.group(1)
                numero = numero.replace(".", "")
                numero = numero.lstrip("0")

                if numero:
                    return numero

        return ""

    def extrair_pedidos(self, texto):

        padroes = [
            r"Pedido:\s*([0-9]+)-[0-9]+",
            r"PEDIDO:\s*([0-9]+)-[0-9]+",
            r"Pedido:\s*([0-9]+)",
            r"PEDIDO:\s*([0-9]+)",
        ]

        pedidos = []

        for padrao in padroes:

            encontrados = re.findall(padrao, texto, re.IGNORECASE)
            for pedido in encontrados:
                pedido = str(pedido).strip()
                if pedido and pedido not in pedidos:
                    pedidos.append(pedido)

        return pedidos

    def _extrair_pedido_por_posicao(self, texto, posicao_item, pedidos_posicoes):
        """
        Descobre o pedido associado ao item.

        Regra:

        - Se houver apenas um pedido na NF,
          todos os itens usam esse pedido.
        - Se houver vários pedidos, utiliza o
          último pedido encontrado antes do item.
        """

        if not pedidos_posicoes:
            return ""

        if len(pedidos_posicoes) == 1:
            return pedidos_posicoes[0][1]

        pedido_atual = ""
        for posicao, pedido in pedidos_posicoes:

            if posicao > posicao_item:
                break
            pedido_atual = pedido

        return pedido_atual

    def extrair_itens(self, caminho_pdf):

        paginas = []

        with pdfplumber.open(caminho_pdf) as pdf:

            for pagina in pdf.pages:

                texto = pagina.extract_text() or ""
                paginas.append(texto)

        texto = "\n".join(paginas)
        numero_nf = self.extrair_numero_nf(texto)
        pedidos_nf = self.extrair_pedidos(texto)
        linhas = texto.splitlines()
        itens = []
        item_atual = None
        pedidos_posicoes = []
        posicao_texto = 0

        for linha in linhas:

            linha_original = linha
            linha = linha.strip()

            if not linha:
                posicao_texto += len(linha_original) + 1
                continue

            padroes_pedido = [
                r"Pedido:\s*([0-9]+)-[0-9]+",
                r"PEDIDO:\s*([0-9]+)-[0-9]+",
                r"Pedido:\s*([0-9]+)",
                r"PEDIDO:\s*([0-9]+)",
            ]

            for padrao in padroes_pedido:

                resultado_pedido = re.search(padrao, linha, re.IGNORECASE)

                if resultado_pedido:

                    pedido = resultado_pedido.group(1)
                    if pedido:

                        pedidos_posicoes.append((posicao_texto, pedido))

                    break

            match_item = re.match(r"^(\d{2}[A-Z]\d{4})\s+(.+)$", linha)

            if match_item:

                codigo = Normalizador.codigo(match_item.group(1))
                descricao = match_item.group(2).strip()

                if codigo:

                    item_atual = ItemNF(
                        ordem_nf=len(itens),
                        nf=numero_nf,
                        pedido_nf="",
                        codigo=codigo,
                        descricao=descricao,
                        quantidade=Decimal("0"),
                        valor_unitario=Decimal("0"),
                        valor_total=Decimal("0"),
                    )

                    itens.append(item_atual)

                    pedido_item = self._extrair_pedido_por_posicao(
                        texto, posicao_texto, pedidos_posicoes
                    )

                    item_atual.pedido_nf = pedido_item

            if item_atual is None:

                posicao_texto += len(linha_original) + 1
                continue

            match_quantidade = re.search(r"Quant:\s*([\d.,]+)", linha, re.IGNORECASE)
            if match_quantidade:

                item_atual.quantidade = Conversor.decimal(match_quantidade.group(1))

            match_valores = re.search(
                r"\bUN\s+" r"([\d.]+,\d{4})\s+" r"([\d.]+,\d{4})\s*" r"([\d.]+,\d{2})",
                linha,
                re.IGNORECASE,
            )

            if match_valores:

                item_atual.quantidade = Conversor.decimal(match_valores.group(1))
                item_atual.valor_unitario = Conversor.dinheiro(match_valores.group(2))
                item_atual.valor_total = Conversor.dinheiro(match_valores.group(3))
            posicao_texto += len(linha_original) + 1

        resultado = []
        vistos = set()

        for item in itens:

            chave = (item.codigo, item.quantidade, item.valor_unitario, item.pedido_nf)
            if chave not in vistos:

                vistos.add(chave)
                item.ordem_nf = len(resultado)
                resultado.append(item)

        if len(pedidos_nf) == 1:

            pedido_unico = pedidos_nf[0]
            for item in resultado:

                if not item.pedido_nf:
                    item.pedido_nf = pedido_unico

        return DadosNF(numero_nf=numero_nf, pedidos_nf=pedidos_nf, itens=resultado)
