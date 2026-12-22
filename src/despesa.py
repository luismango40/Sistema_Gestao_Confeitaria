from datetime import datetime
from movimento_financeiro import MovimentoFinanceiro


class Despesa(MovimentoFinanceiro):
    """Representa uma saída financeira da confeitaria."""

    def __init__(self, data_lancamento: datetime, valor: float,
                 descricao: str, metodo_pagamento: str,
                 categoria: str, estado_despesa: str,
                 beneficiario: str, comprovativo: str = "",
                 recorrente: bool = False, estado_ativo: bool = True) -> None:
        super().__init__(data_lancamento, valor, descricao,
                         metodo_pagamento, estado_ativo)
        self.__categoria = categoria
        self.__estado_despesa = estado_despesa
        self.__beneficiario = beneficiario
        self.__comprovativo = comprovativo
        self.__recorrente = recorrente

    def get_categoria(self) -> str:
        return self.__categoria

    def set_categoria(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("A categoria é obrigatória.")
        self.__categoria = valor.strip()

    def get_estado_despesa(self) -> str:
        return self.__estado_despesa

    def set_estado_despesa(self, valor: str) -> None:
        self.__estado_despesa = valor.strip()

    def get_beneficiario(self) -> str:
        return self.__beneficiario

    def set_beneficiario(self, valor: str) -> None:
        self.__beneficiario = valor.strip()

    def get_comprovativo(self) -> str:
        return self.__comprovativo

    def set_comprovativo(self, valor: str) -> None:
        self.__comprovativo = valor.strip()

    def get_recorrente(self) -> bool:
        return self.__recorrente

    def set_recorrente(self, valor: bool) -> None:
        self.__recorrente = bool(valor)

    def registar_despesa(self) -> str:
        self.set_estado_despesa("Registada")
        return f"Despesa '{self.get_descricao()}' registada."

    def atualizar_despesa(self, categoria: str | None = None,
                          beneficiario: str | None = None,
                          comprovativo: str | None = None,
                          recorrente: bool | None = None) -> None:
        if categoria is not None:
            self.set_categoria(categoria)
        if beneficiario is not None:
            self.set_beneficiario(beneficiario)
        if comprovativo is not None:
            self.set_comprovativo(comprovativo)
        if recorrente is not None:
            self.set_recorrente(recorrente)

    def cancelar_despesa(self) -> None:
        self.cancelar_lancamento()
        self.set_estado_despesa("Cancelada")

    def consultar_despesas(self) -> str:
        return str(self)

    def __str__(self) -> str:
        recorrente_str = "Sim" if self.__recorrente else "Não"
        return (
            f"[DESPESA] {super().__str__()} | "
            f"Cat: {self.__categoria} | "
            f"Benef: {self.__beneficiario} | "
            f"Recorrente: {recorrente_str}"
        )
