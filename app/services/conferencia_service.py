import pandas as pd

from app.services.distribuicao_service import DistribuicaoService
from app.services.nf_service import NFService
from app.services.planilha_service import PlanilhaService
from app.utils.conversores import Conversor


class ConferenciaService:

    def __init__(self):

        self.planilha_service = PlanilhaService()

        self.nf_service = NFService()

        self.distribuicao_service = DistribuicaoService()

    def processar(self, caminho_planilha, caminho_nf):

        print("=" * 70)
        print("LENDO PLANILHA")
        print("=" * 70)

        df, aba = self.planilha_service.carregar(caminho_planilha)

        self.planilha_service.validar(df)

        print(f"Aba: {aba}")

        print(f"Linhas: {len(df)}")

        print("=" * 70)
        print("LENDO NOTA FISCAL")
        print("=" * 70)

        dados_nf = self.nf_service.extrair_itens(caminho_nf)

        print(f"NF: {dados_nf.numero_nf}")
        print(f"Pedidos encontrados: " f"{', '.join(dados_nf.pedidos_nf)}")
        print(f"Itens: {len(dados_nf.itens)}")

        resultados = []

        for item_nf in dados_nf.itens:
            codigo_nf = item_nf.codigo
            descricao_nf = item_nf.descricao
            quantidade_nf = item_nf.quantidade
            pedido_nf = item_nf.pedido_nf
            preco_nf = Conversor.dinheiro(item_nf.valor_unitario)
            print(
                f"\n[{item_nf.ordem_nf + 1}] "
                f"{codigo_nf} "
                f"| Pedido: {pedido_nf} "
                f"| Qtd: {quantidade_nf} "
                f"| Preço: {preco_nf}"
            )
            candidatos = self.distribuicao_service.encontrar_candidatos(
                df=df, codigo_nf=codigo_nf, pedido_nf=pedido_nf
            )

            print(f"OCs encontradas: " f"{len(candidatos)}")
            if not candidatos:

                resultados.append(self._resultado_nao_encontrado(item_nf))

                continue

            distribuicoes, restante = self.distribuicao_service.distribuir(
                quantidade_nf, preco_nf, candidatos
            )

            saldo_total = sum(candidato.saldo for candidato in candidatos)

            for distribuicao in distribuicoes:

                candidato = distribuicao.candidato
                quantidade_utilizada = distribuicao.quantidade_utilizada
                preco_pedido = Conversor.dinheiro(candidato.preco)
                diferenca = preco_nf - preco_pedido
                if restante > 0:
                    status = "SALDO INSUFICIENTE"
                    observacao = (
                        f"NF: {quantidade_nf} | "
                        f"Atendido: "
                        f"{quantidade_nf - restante} | "
                        f"Faltante: {restante}"
                    )

                elif not distribuicao.preco_ok:
                    status = "VALOR DIVERGENTE"
                    observacao = (
                        f"NF: R$ {preco_nf:.2f} | " f"Pedido: R$ {preco_pedido:.2f}"
                    )

                else:
                    status = "OK"
                    observacao = "OC relacionada " "automaticamente."

                resultados.append(
                    self._resultado_distribuicao(
                        item_nf=item_nf,
                        candidato=candidato,
                        quantidade_utilizada=(quantidade_utilizada),
                        preco_pedido=preco_pedido,
                        diferenca=diferenca,
                        status=status,
                        observacao=observacao,
                    )
                )

            if not distribuicoes:

                resultados.append(
                    self._resultado_saldo_insuficiente(
                        item_nf=item_nf, saldo_total=saldo_total
                    )
                )

        resultado = pd.DataFrame(resultados)

        if not resultado.empty:

            resultado = resultado.sort_values(
                by=["Ordem NF"], kind="stable"
            ).reset_index(drop=True)

        return resultado, dados_nf

    @staticmethod
    def _resultado_nao_encontrado(item_nf):

        return {
            "Ordem NF": item_nf.ordem_nf + 1,
            "NF": item_nf.nf,
            "Pedido NF": item_nf.pedido_nf,
            "Código NF": item_nf.codigo,
            "Descrição NF": item_nf.descricao,
            "Qtd NF": float(item_nf.quantidade),
            "Valor Unitário NF": float(Conversor.dinheiro(item_nf.valor_unitario)),
            "Pedido": "",
            "Ordem Compra": "",
            "Item Interno": "",
            "Descrição Pedido": "",
            "Saldo OC": "",
            "Qtd Utilizada": "",
            "Preço Cotado": "",
            "Diferença Preço": "",
            "Status": "NÃO ENCONTRADO",
            "Observação": (
                "Código não encontrado " "em pedido aberto " "para o pedido da NF."
            ),
        }

    @staticmethod
    def _resultado_distribuicao(
        item_nf,
        candidato,
        quantidade_utilizada,
        preco_pedido,
        diferenca,
        status,
        observacao,
    ):

        return {
            "Ordem NF": item_nf.ordem_nf + 1,
            "NF": item_nf.nf,
            "Pedido NF": item_nf.pedido_nf,
            "Código NF": item_nf.codigo,
            "Descrição NF": item_nf.descricao,
            "Qtd NF": float(item_nf.quantidade),
            "Valor Unitário NF": float(Conversor.dinheiro(item_nf.valor_unitario)),
            "Pedido": candidato.pedido,
            "Ordem Compra": candidato.oc,
            "Item Interno": candidato.item_interno,
            "Descrição Pedido": candidato.descricao,
            "Saldo OC": float(candidato.saldo),
            "Qtd Utilizada": float(quantidade_utilizada),
            "Preço Cotado": float(preco_pedido),
            "Diferença Preço": float(diferenca),
            "Status": status,
            "Observação": observacao,
        }

    @staticmethod
    def _resultado_saldo_insuficiente(item_nf, saldo_total):

        return {
            "Ordem NF": item_nf.ordem_nf + 1,
            "NF": item_nf.nf,
            "Pedido NF": item_nf.pedido_nf,
            "Código NF": item_nf.codigo,
            "Descrição NF": item_nf.descricao,
            "Qtd NF": float(item_nf.quantidade),
            "Valor Unitário NF": float(Conversor.dinheiro(item_nf.valor_unitario)),
            "Pedido": "",
            "Ordem Compra": "",
            "Item Interno": "",
            "Descrição Pedido": "",
            "Saldo OC": float(saldo_total),
            "Qtd Utilizada": 0,
            "Preço Cotado": "",
            "Diferença Preço": "",
            "Status": "SALDO INSUFICIENTE",
            "Observação": ("Não foi possível " "distribuir a quantidade."),
        }
