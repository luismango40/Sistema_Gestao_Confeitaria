from __future__ import annotations


class Produto:
    """Representa um produto comercializado pela confeitaria."""

    def __init__(self, nome: str, descricao: str, preco: float,
                 tamanho: str, sabor: str) -> None:
        self.__nome = nome
        self.__descricao = descricao
        self.__preco = 0.0
        self.__tamanho = tamanho
        self.__sabor = sabor
        self.set_preco(preco)

    def get_nome(self) -> str:
        return self.__nome

    def set_nome(self, nome: str) -> None:
        if not nome.strip():
            raise ValueError("O nome do produto não pode estar vazio.")
        self.__nome = nome.strip()

    def get_descricao(self) -> str:
        return self.__descricao

    def set_descricao(self, descricao: str) -> None:
        self.__descricao = descricao.strip()

    def get_preco(self) -> float:
        return self.__preco

    def set_preco(self, preco: float) -> None:
        if preco < 0:
            raise ValueError("O preço não pode ser negativo.")
        self.__preco = float(preco)

    def get_tamanho(self) -> str:
        return self.__tamanho

    def set_tamanho(self, tamanho: str) -> None:
        self.__tamanho = tamanho.strip()

    def get_sabor(self) -> str:
        return self.__sabor

    def set_sabor(self, sabor: str) -> None:
        self.__sabor = sabor.strip()

    def cadastrar_produto(self) -> str:
        return f"Produto '{self.__nome}' cadastrado com sucesso."

    def atualizar_produto(self, nome: str | None = None,
                          descricao: str | None = None,
                          tamanho: str | None = None,
                          sabor: str | None = None) -> None:
        if nome is not None:
            self.set_nome(nome)
        if descricao is not None:
            self.set_descricao(descricao)
        if tamanho is not None:
            self.set_tamanho(tamanho)
        if sabor is not None:
            self.set_sabor(sabor)

    def consultar_produto(self) -> str:
        return str(self)

    def atualizar_preco(self, novo_preco: float) -> None:
        self.set_preco(novo_preco)

    def desativar_produto(self) -> str:
        return f"Produto '{self.__nome}' desativado (controlo efetuado pelo catálogo)."

    def __str__(self) -> str:
        return (f"{self.__nome} | {self.__descricao} | "
                f"{self.__preco:.2f} Kz | {self.__tamanho} | {self.__sabor}")
