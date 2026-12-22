from datetime import datetime
from cliente import Cliente
from item_encomenda import ItemEncomenda


class Encomenda:
    """Encomenda de um cliente, composta por um ou vários itens."""

    def __init__(self, cliente: Cliente, data_encomenda: datetime,
                 data_entrega: datetime, observacao: str = "",
                 tipo_de_prioridade: str = "Normal") -> None:
        if data_entrega < data_encomenda:
            raise ValueError("A data de entrega não pode anteceder a encomenda.")
        self.__cliente = cliente
        self.__data_encomenda = data_encomenda
        self.__data_entrega = data_entrega
        self.__valor_total = 0.0
        self.__observacao = observacao
        self.__tipo_de_prioridade = tipo_de_prioridade
        self.__itens: list[ItemEncomenda] = []
        self.__estado = "Pendente de pagamento"

    def get_cliente(self) -> Cliente:
        return self.__cliente

    def set_cliente(self, valor: Cliente) -> None:
        if not isinstance(valor, Cliente):
            raise TypeError("A encomenda deve pertencer a um Cliente.")
        self.__cliente = valor

    def get_data_encomenda(self) -> datetime:
        return self.__data_encomenda

    def set_data_encomenda(self, valor: datetime) -> None:
        if not isinstance(valor, datetime):
            raise TypeError("A data da encomenda deve ser datetime.")
        self.__data_encomenda = valor

    def get_data_entrega(self) -> datetime:
        return self.__data_entrega

    def set_data_entrega(self, valor: datetime) -> None:
        if valor < self.__data_encomenda:
            raise ValueError("A entrega não pode anteceder a encomenda.")
        self.__data_entrega = valor

    def get_valor_total(self) -> float:
        return self.__valor_total

    def set_valor_total(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("O valor total não pode ser negativo.")
        self.__valor_total = float(valor)

    def get_observacao(self) -> str:
        return self.__observacao

    def set_observacao(self, valor: str) -> None:
        self.__observacao = valor.strip()

    def get_tipo_de_prioridade(self) -> str:
        return self.__tipo_de_prioridade

    def set_tipo_de_prioridade(self, valor: str) -> None:
        self.__tipo_de_prioridade = valor.strip()

    def get_itens(self) -> list[ItemEncomenda]:
        return list(self.__itens)

    def get_estado(self) -> str:
        return self.__estado

    def adicionar_item(self, item: ItemEncomenda) -> None:
        if self.__estado != "Pendente de pagamento":
            raise ValueError("Não é possível alterar uma encomenda confirmada.")
        if not isinstance(item, ItemEncomenda):
            raise TypeError("Só é possível adicionar ItemEncomenda.")
        self.__itens.append(item)
        self.calcular_valor_total()

    def calcular_valor_total(self) -> float:
        self.__valor_total = sum(item.calcular_subtotal() for item in self.__itens)
        return self.__valor_total

    def confirmar_encomenda(self, total_pago: float) -> bool:
        if not self.__itens:
            raise ValueError("A encomenda deve possuir pelo menos um item.")
        if total_pago < self.__valor_total * 0.5:
            return False
        self.__estado = "Confirmada" if total_pago < self.__valor_total else "Paga"
        return True

    def atualizar_dados(self, observacao: str | None = None,
                        data_entrega: datetime | None = None,
                        prioridade: str | None = None) -> None:
        if observacao is not None:
            self.set_observacao(observacao)
        if data_entrega is not None:
            self.set_data_entrega(data_entrega)
        if prioridade is not None:
            self.set_tipo_de_prioridade(prioridade)

    def consultar_dados(self) -> str:
        return str(self)

    def consultar_historico_encomenda(self) -> list:
        return self.__cliente.consultar_historico_encomenda()

    def desativar_cliente(self) -> None:
        self.__cliente.desativar_cliente()

    def cadastrar_cliente(self) -> str:
        return self.__cliente.cadastrar_cliente()

    def __str__(self) -> str:
        return (f"Encomenda de {self.__cliente.get_nome_completo()} | "
                f"{len(self.__itens)} item(ns) | {self.__valor_total:.2f} Kz | "
                f"{self.__estado}")
