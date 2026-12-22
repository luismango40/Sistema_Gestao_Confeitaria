from datetime import date, datetime
from movimento_financeiro import MovimentoFinanceiro
from pagamento import Pagamento
from despesa import Despesa


class RelatorioFinanceiro:
    """Calcula os resultados financeiros de um período."""

    def __init__(self, data_inicio: date, data_fim: date,
                 saldo_inicial: float = 0.0) -> None:
        if data_fim < data_inicio:
            raise ValueError("A data final não pode anteceder a data inicial.")
        self.__data_inicio = data_inicio
        self.__data_fim = data_fim
        self.__saldo_inicial = 0.0
        self.__total_entradas = 0.0
        self.__total_saidas = 0.0
        self.__custos_operacionais = 0.0
        self.__lucro_estimado = 0.0
        self.__saldo_final = 0.0
        self.__data_geracao_relatorio = datetime.now()
        self.set_saldo_inicial(saldo_inicial)

    def get_data_inicio(self) -> date:
        return self.__data_inicio

    def set_data_inicio(self, valor: date) -> None:
        if valor > self.__data_fim:
            raise ValueError("Data inicial posterior à data final.")
        self.__data_inicio = valor

    def get_data_fim(self) -> date:
        return self.__data_fim

    def set_data_fim(self, valor: date) -> None:
        if valor < self.__data_inicio:
            raise ValueError("Data final anterior à data inicial.")
        self.__data_fim = valor

    def get_saldo_inicial(self) -> float:
        return self.__saldo_inicial

    def set_saldo_inicial(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("O saldo inicial não pode ser negativo.")
        self.__saldo_inicial = float(valor)

    def get_total_entradas(self) -> float:
        return self.__total_entradas

    def set_total_entradas(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("O total de entradas não pode ser negativo.")
        self.__total_entradas = float(valor)

    def get_total_saidas(self) -> float:
        return self.__total_saidas

    def set_total_saidas(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("O total de saídas não pode ser negativo.")
        self.__total_saidas = float(valor)

    def get_custos_operacionais(self) -> float:
        return self.__custos_operacionais

    def set_custos_operacionais(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("Os custos operacionais não podem ser negativos.")
        self.__custos_operacionais = float(valor)

    def get_lucro_estimado(self) -> float:
        return self.__lucro_estimado

    def set_lucro_estimado(self, valor: float) -> None:
        self.__lucro_estimado = float(valor)

    def get_saldo_final(self) -> float:
        return self.__saldo_final

    def set_saldo_final(self, valor: float) -> None:
        self.__saldo_final = float(valor)

    def get_data_geracao_relatorio(self) -> datetime:
        return self.__data_geracao_relatorio

    def set_data_geracao_relatorio(self, valor: datetime) -> None:
        if not isinstance(valor, datetime):
            raise TypeError("A data de geração deve ser datetime.")
        self.__data_geracao_relatorio = valor

    def gerar_relatorio(self, movimentos: list[MovimentoFinanceiro]) -> str:
        entradas = 0.0
        saidas = 0.0
        for movimento in movimentos:
            data_mov = movimento.get_data_lancamento().date()
            if not (self.__data_inicio <= data_mov <= self.__data_fim):
                continue
            if not movimento.get_estado_ativo():
                continue
            if isinstance(movimento, Pagamento) and movimento.get_estado_pagamento():
                entradas += movimento.get_valor()
            elif isinstance(movimento, Despesa):
                saidas += movimento.get_valor()

        self.__total_entradas = entradas
        self.__total_saidas = saidas
        self.__custos_operacionais = saidas
        self.__lucro_estimado = entradas - saidas
        self.__saldo_final = self.__saldo_inicial + entradas - saidas
        self.__data_geracao_relatorio = datetime.now()
        return str(self)

    def calcular_entradas(self, movimentos: list[MovimentoFinanceiro]) -> float:
        self.gerar_relatorio(movimentos)
        return self.__total_entradas

    def calcular_saidas(self, movimentos: list[MovimentoFinanceiro]) -> float:
        self.gerar_relatorio(movimentos)
        return self.__total_saidas

    def calcular_custos_operacionais(self, movimentos: list[MovimentoFinanceiro]) -> float:
        self.gerar_relatorio(movimentos)
        return self.__custos_operacionais

    def calcular_lucro_estimado(self, movimentos: list[MovimentoFinanceiro]) -> float:
        self.gerar_relatorio(movimentos)
        return self.__lucro_estimado

    def calcular_saldo_final(self, movimentos: list[MovimentoFinanceiro]) -> float:
        self.gerar_relatorio(movimentos)
        return self.__saldo_final

    def __str__(self) -> str:
        return (
            "\n========== RELATÓRIO FINANCEIRO ==========\n"
            f"Período: {self.__data_inicio} a {self.__data_fim}\n"
            f"Saldo inicial: {self.__saldo_inicial:.2f} Kz\n"
            f"Total de entradas: {self.__total_entradas:.2f} Kz\n"
            f"Total de saídas: {self.__total_saidas:.2f} Kz\n"
            f"Custos operacionais: {self.__custos_operacionais:.2f} Kz\n"
            f"Lucro estimado: {self.__lucro_estimado:.2f} Kz\n"
            f"Saldo final: {self.__saldo_final:.2f} Kz\n"
            f"Gerado em: {self.__data_geracao_relatorio}\n"
            "=========================================="
        )
