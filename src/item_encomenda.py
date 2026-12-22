from produto import Produto


class ItemEncomenda:
    """Representa um produto e a respetiva quantidade numa encomenda."""

    def __init__(self, produto: Produto, quantidade: int,
                 preco_unitario: float, personalizacao: str = "") -> None:
        self.__produto = produto
        self.__quantidade = 0
        self.__preco_unitario = 0.0
        self.__subtotal = 0.0
        self.__personalizacao = personalizacao
        self.set_quantidade(quantidade)
        self.set_preco_unitario(preco_unitario)
        self.calcular_subtotal()

    def get_produto(self) -> Produto:
        return self.__produto

    def set_produto(self, valor: Produto) -> None:
        if not isinstance(valor, Produto):
            raise TypeError("O item deve estar associado a um Produto.")
        self.__produto = valor
        self.calcular_subtotal()

    def get_quantidade(self) -> int:
        return self.__quantidade

    def set_quantidade(self, valor: int) -> None:
        if valor <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")
        self.__quantidade = valor
        self.calcular_subtotal()

    def get_preco_unitario(self) -> float:
        return self.__preco_unitario

    def set_preco_unitario(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("O preço unitário não pode ser negativo.")
        self.__preco_unitario = float(valor)
        self.calcular_subtotal()

    def get_subtotal(self) -> float:
        return self.__subtotal

    def set_subtotal(self, valor: float) -> None:
        if valor < 0:
            raise ValueError("O subtotal não pode ser negativo.")
        self.__subtotal = float(valor)

    def get_personalizacao(self) -> str:
        return self.__personalizacao

    def set_personalizacao(self, valor: str) -> None:
        self.__personalizacao = valor.strip()

    def calcular_subtotal(self) -> float:
        self.__subtotal = self.__quantidade * self.__preco_unitario
        return self.__subtotal

    def atualizar_quantidade(self, quantidade: int) -> None:
        self.set_quantidade(quantidade)

    def atualizar_preco(self, preco: float) -> None:
        self.set_preco_unitario(preco)

    def atualizar_personalizacao(self, personalizacao: str) -> None:
        self.set_personalizacao(personalizacao)

    def __str__(self) -> str:
        return (f"{self.__produto.get_nome()} x{self.__quantidade} | "
                f"{self.__preco_unitario:.2f} Kz | {self.__subtotal:.2f} Kz")
