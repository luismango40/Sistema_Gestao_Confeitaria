from datetime import date


class Cliente:
    """Armazena os dados e o histórico de um cliente."""

    def __init__(self, nome_completo: str, contacto: int, endereco: str,
                 data_cadastro: date, estado: bool = True) -> None:
        self.__nome_completo = nome_completo
        self.__contacto = contacto
        self.__endereco = endereco
        self.__data_cadastro = data_cadastro
        self.__estado = estado
        self.__historico_encomendas: list = []

    def get_nome_completo(self) -> str:
        return self.__nome_completo

    def set_nome_completo(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("O nome do cliente é obrigatório.")
        self.__nome_completo = valor.strip()

    def get_contacto(self) -> int:
        return self.__contacto

    def set_contacto(self, valor: int) -> None:
        if valor <= 0:
            raise ValueError("O contacto deve ser um número positivo.")
        self.__contacto = valor

    def get_endereco(self) -> str:
        return self.__endereco

    def set_endereco(self, valor: str) -> None:
        self.__endereco = valor.strip()

    def get_data_cadastro(self) -> date:
        return self.__data_cadastro

    def set_data_cadastro(self, valor: date) -> None:
        if not isinstance(valor, date):
            raise TypeError("A data de cadastro deve ser uma data.")
        self.__data_cadastro = valor

    def get_estado(self) -> bool:
        return self.__estado

    def set_estado(self, valor: bool) -> None:
        self.__estado = bool(valor)

    def cadastrar_cliente(self) -> str:
        return f"Cliente '{self.__nome_completo}' cadastrado com sucesso."

    def atualizar_dados(self, nome_completo: str | None = None,
                        contacto: int | None = None,
                        endereco: str | None = None) -> None:
        if nome_completo is not None:
            self.set_nome_completo(nome_completo)
        if contacto is not None:
            self.set_contacto(contacto)
        if endereco is not None:
            self.set_endereco(endereco)

    def consultar_dados(self) -> str:
        return str(self)

    def consultar_historico_encomenda(self) -> list:
        return list(self.__historico_encomendas)

    def adicionar_encomenda_historico(self, encomenda: object) -> None:
        self.__historico_encomendas.append(encomenda)

    def desativar_cliente(self) -> None:
        self.__estado = False

    def __str__(self) -> str:
        estado = "Ativo" if self.__estado else "Inativo"
        return (f"{self.__nome_completo} | {self.__contacto} | "
                f"{self.__endereco} | {self.__data_cadastro} | {estado}")
