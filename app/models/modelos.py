from dataclasses import dataclass, field
from decimal import Decimal
from typing import List


@dataclass
class ItemNF:
    ordem_nf: int
    nf: str
    pedido_nf: str
    codigo: str
    descricao: str
    quantidade: Decimal = Decimal("0")
    valor_unitario: Decimal = Decimal("0")
    valor_total: Decimal = Decimal("0")


@dataclass
class DadosNF:
    numero_nf: str
    pedidos_nf: List[str] = field(default_factory=list)
    itens: List[ItemNF] = field(default_factory=list)

    @property
    def pedido_nf(self):
        """
        Mantém compatibilidade com código que ainda
        precise acessar o primeiro pedido.
        """
        if self.pedidos_nf:
            return self.pedidos_nf[0]

        return ""


@dataclass
class CandidatoOC:
    indice: int
    pedido: str
    oc: str
    item_interno: str
    descricao: str
    saldo: Decimal
    preco: Decimal
    comprador: str
    data_pedido: str
    data_entrega: str


@dataclass
class Distribuicao:
    candidato: CandidatoOC
    quantidade_utilizada: Decimal
    preco_ok: bool
