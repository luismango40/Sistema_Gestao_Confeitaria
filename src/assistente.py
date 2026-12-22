from datetime import date
from usuario import Usuario


class Assistente(Usuario):
    """Utilizador responsável pelas operações diárias da confeitaria."""

    def __init__(self, id_usuario: int, nome_completo: str, contacto: str,
                 email: str, senha: str, nome_utilizador: str,
                 data_criacao: date, funcao: str, data_contratacao: date,
                 horario_trabalho: str, obs: str = "",
                 estado: bool = True) -> None:
        super().__init__(id_usuario, nome_completo, contacto, email, senha,
                         nome_utilizador, data_criacao, estado)
        self.__funcao = funcao
        self.__data_contratacao = data_contratacao
        self.__horario_trabalho = horario_trabalho
        self.__obs = obs

    def get_funcao(self) -> str:
        return self.__funcao

    def set_funcao(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("A função é obrigatória.")
        self.__funcao = valor.strip()

    def get_data_contratacao(self) -> date:
        return self.__data_contratacao

    def set_data_contratacao(self, valor: date) -> None:
        if not isinstance(valor, date):
            raise TypeError("A data de contratação deve ser uma data.")
        self.__data_contratacao = valor

    def get_horario_trabalho(self) -> str:
        return self.__horario_trabalho

    def set_horario_trabalho(self, valor: str) -> None:
        self.__horario_trabalho = valor.strip()

    def get_obs(self) -> str:
        return self.__obs

    def set_obs(self, valor: str) -> None:
        self.__obs = valor.strip()

    def registar_cliente(self, cliente: object, clientes: list) -> None:
        if cliente not in clientes:
            clientes.append(cliente)

    def registar_encomenda(self, encomenda: object, encomendas: list) -> None:
        if encomenda not in encomendas:
            encomendas.append(encomenda)

    def registar_despesa(self, despesa: object, despesas: list) -> None:
        if despesa not in despesas:
            despesas.append(despesa)

    def consultar_encomendas(self, encomendas: list) -> list:
        return list(encomendas)

    def consultar_pagamentos(self, pagamentos: list) -> list:
        return list(pagamentos)

    def permissoes(self) -> set[str]:
        return {"clientes", "encomendas", "pagamentos", "despesas",
                "consultar_encomendas", "consultar_pagamentos"}
