from datetime import datetime


class MovimentoFinanceiro:
    """Classe base para entradas e saídas financeiras."""

    def __init__(self, data_lancamento: datetime, valor: float,
                 descricao: str, metodo_pagamento: str,
                 estado_ativo: bool = True) -> None:
        self.__data_lancamento = data_lancamento
        self.__valor = 0.0
        self.__descricao = descricao
        self.__metodo_pagamento = metodo_pagamento
        self.__estado_ativo = estado_ativo
        self.set_valor(valor)

    def get_data_lancamento(self) -> datetime:
        return self.__data_lancamento

    def set_data_lancamento(self, valor: datetime) -> None:
        if not isinstance(valor, datetime):
            raise TypeError("A data de lançamento deve ser datetime.")
        self.__data_lancamento = valor

    def get_valor(self) -> float:
        return self.__valor

    def set_valor(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("O valor não pode ser negativo.")
        self.__valor = float(valor)

    def get_descricao(self) -> str:
        return self.__descricao

    def set_descricao(self, valor: str) -> None:
        self.__descricao = valor.strip()

    def get_metodo_pagamento(self) -> str:
        return self.__metodo_pagamento

    def set_metodo_pagamento(self, valor: str) -> None:
        self.__metodo_pagamento = valor.strip()

    def get_estado_ativo(self) -> bool:
        return self.__estado_ativo

    def set_estado_ativo(self, valor: bool) -> None:
        self.__estado_ativo = bool(valor)

    def validar_valor(self) -> bool:
        return self.__valor >= 0

    def cancelar_lancamento(self) -> None:
        self.__estado_ativo = False

    def consultar_lancamento(self) -> str:
        return str(self)

    def __str__(self) -> str:
        estado = "Ativo" if self.__estado_ativo else "Cancelado"
        # Formata o valor com pontos nos milhares e vírgula nos centavos (ex: 15.000,00 Kz)
        valor_formatado = f"{self.__valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

        return (
            f"Data: {self.__data_lancamento} | Estado: {estado} | "
            f"Descrição: {self.__descricao} | "
            f"Valor: {valor_formatado} Kz ({self.__metodo_pagamento})"
        )
