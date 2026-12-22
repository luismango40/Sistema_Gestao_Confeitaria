from datetime import date
from usuario import Usuario


class Administradora(Usuario):
    """Utilizador com permissões de administração geral."""

    def __init__(self, id_usuario: int, nome_completo: str, contacto: str,
                 email: str, senha: str, nome_utilizador: str,
                 data_criacao: date, nome_negocio: str,
                 endereco_negocio: str, contacto_negocio: str,
                 data_inicio_gestao: date, estado: bool = True) -> None:
        super().__init__(id_usuario, nome_completo, contacto, email, senha,
                         nome_utilizador, data_criacao, estado)
        self.__nome_negocio = nome_negocio
        self.__endereco_negocio = endereco_negocio
        self.__contacto_negocio = contacto_negocio
        self.__data_inicio_gestao = data_inicio_gestao
        self.__assistentes: list = []

    def get_nome_negocio(self) -> str:
        return self.__nome_negocio

    def set_nome_negocio(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("O nome do negócio é obrigatório.")
        self.__nome_negocio = valor.strip()

    def get_endereco_negocio(self) -> str:
        return self.__endereco_negocio

    def set_endereco_negocio(self, valor: str) -> None:
        self.__endereco_negocio = valor.strip()

    def get_contacto_negocio(self) -> str:
        return self.__contacto_negocio

    def set_contacto_negocio(self, valor: str) -> None:
        self.__contacto_negocio = valor.strip()

    def get_data_inicio_gestao(self) -> date:
        return self.__data_inicio_gestao

    def set_data_inicio_gestao(self, valor: date) -> None:
        if not isinstance(valor, date):
            raise TypeError("A data de início da gestão deve ser uma data.")
        self.__data_inicio_gestao = valor

    def gerir_assistente(self, assistente: object) -> None:
        if assistente not in self.__assistentes:
            self.__assistentes.append(assistente)

    def consultar_relatorios_financeiros(self, relatorios: list) -> list:
        return list(relatorios)

    def gerir_configuracoes(self, nome_negocio: str | None = None,
                            endereco: str | None = None) -> None:
        if nome_negocio is not None:
            self.set_nome_negocio(nome_negocio)
        if endereco is not None:
            self.set_endereco_negocio(endereco)

    def gerir_produtos(self, produto: object, catalogo: list) -> None:
        if produto not in catalogo:
            catalogo.append(produto)

    def consultar_desempenho_negocio(self, relatorio: object) -> str:
        return str(relatorio)

    def permissoes(self) -> set[str]:
        return {"produtos", "clientes", "encomendas", "pagamentos",
                "despesas", "relatorios", "utilizadores", "configuracoes"}
