from datetime import datetime
from movimento_financeiro import MovimentoFinanceiro


class Pagamento(MovimentoFinanceiro):
    """Representa uma prestação ou liquidação de uma encomenda."""

    def __init__(self, data_lancamento: datetime, valor: float,
                 descricao: str, metodo_pagamento: str,
                 referencia: str, tipo_pagamento: str,
                 comprovativo: str = "", estado_pagamento: bool = False,
                 observacao: str = "", estado_ativo: bool = True) -> None:
        super().__init__(data_lancamento, valor, descricao,
                         metodo_pagamento, estado_ativo)
        self.__referencia = referencia
        self.__tipo_pagamento = tipo_pagamento
        self.__comprovativo = comprovativo
        self.__estado_pagamento = estado_pagamento
        self.__observacao = observacao

    def get_referencia(self) -> str:
        return self.__referencia

    def set_referencia(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("A referência do pagamento é obrigatória.")
        self.__referencia = valor.strip()

    def get_tipo_pagamento(self) -> str:
        return self.__tipo_pagamento

    def set_tipo_pagamento(self, valor: str) -> None:
        if valor not in {"Total", "1ª prestação", "2ª prestação"}:
            raise ValueError("Tipo de pagamento inválido.")
        self.__tipo_pagamento = valor

    def get_comprovativo(self) -> str:
        return self.__comprovativo

    def set_comprovativo(self, valor: str) -> None:
        self.__comprovativo = valor.strip()

    def get_estado_pagamento(self) -> bool:
        return self.__estado_pagamento

    def set_estado_pagamento(self, valor: bool) -> None:
        self.__estado_pagamento = bool(valor)

    def get_observacao(self) -> str:
        return self.__observacao

    def set_observacao(self, valor: str) -> None:
        self.__observacao = valor.strip()

    def registar_pagamento(self) -> str:
        return f"Pagamento {self.__referencia} registado."

    def confirmar_pagamento(self) -> None:
        if not self.get_estado_ativo():
            raise ValueError("Não é possível confirmar um pagamento cancelado.")
        self.__estado_pagamento = True

    def consultar_pagamento(self) -> str:
        return str(self)

    def cancelar_pagamento(self) -> None:
        self.__estado_pagamento = False
        self.cancelar_lancamento()

    def __str__(self) -> str:
        estado = "Confirmado" if self.__estado_pagamento else "Por confirmar"
        return (f"PAGAMENTO {self.__referencia} | {self.get_valor():.2f} Kz | "
                f"{self.__tipo_pagamento} | {estado}")
