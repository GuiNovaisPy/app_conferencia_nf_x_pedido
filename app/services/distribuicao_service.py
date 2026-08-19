from app.models.modelos import CandidatoOC, Distribuicao
from app.utils.conversores import Conversor
from app.utils.normalizadores import Normalizador


class DistribuicaoService:

    def encontrar_candidatos(self, df, codigo_nf, pedido_nf):

        candidatos = []
        for indice, linha in df.iterrows():

            pedido = Conversor.numero_excel(linha["Pedido"])
            if pedido_nf:
                if pedido != str(pedido_nf):
                    continue

            descricao = linha["Descrição"]
            if not Normalizador.codigo_existe_na_descricao(codigo_nf, descricao):
                continue

            saldo = Conversor.decimal(linha["Saldo"])
            if saldo <= 0:
                continue

            preco = Conversor.dinheiro(linha["Preço Cotado"])
            candidato = CandidatoOC(
                indice=indice,
                pedido=pedido,
                oc=Conversor.numero_excel(linha["Ordem Compra"]),
                item_interno=(
                    Conversor.numero_excel(linha["Item"])
                    if "Item" in df.columns
                    else ""
                ),
                descricao=str(descricao),
                saldo=saldo,
                preco=preco,
                comprador=(
                    str(linha["Comprador"]) if "Comprador" in df.columns else ""
                ),
                data_pedido=(
                    str(linha["Dt. Pedido"]) if "Dt. Pedido" in df.columns else ""
                ),
                data_entrega=(
                    str(linha["Dt.Entrega"]) if "Dt.Entrega" in df.columns else ""
                ),
            )

            candidatos.append(candidato)

        return candidatos

    def distribuir(self, quantidade_nf, preco_nf, candidatos):

        quantidade_restante = quantidade_nf
        candidatos = sorted(
            candidatos,
            key=lambda c: (
                0 if Conversor.dinheiro(c.preco) == Conversor.dinheiro(preco_nf) else 1,
                -c.saldo,
                c.indice,
            ),
        )

        distribuicoes = []
        for candidato in candidatos:

            if quantidade_restante <= 0:
                break

            quantidade_utilizada = min(quantidade_restante, candidato.saldo)
            if quantidade_utilizada <= 0:
                continue

            preco_ok = Conversor.dinheiro(candidato.preco) == Conversor.dinheiro(
                preco_nf
            )
            distribuicoes.append(
                Distribuicao(
                    candidato=candidato,
                    quantidade_utilizada=(quantidade_utilizada),
                    preco_ok=preco_ok,
                )
            )

            quantidade_restante -= quantidade_utilizada

        return (distribuicoes, quantidade_restante)
