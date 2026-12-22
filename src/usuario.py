from datetime import date
import hashlib


class Usuario:
    """Classe base dos utilizadores do sistema."""

    def __init__(self, id_usuario: int, nome_completo: str, contacto: int,
                 email: str, senha: str, nome_utilizador: str,
                 data_criacao: date, estado: bool = True) -> None:
        self.__id_usuario = 0
        self.__nome_completo = ""
        self.__contacto = ""
        self.__email = ""
        self.__senha_hash = ""
        self.__nome_utilizador = ""
        self.__data_criacao = data_criacao
        self.__estado = estado
        self.set_id_usuario(id_usuario)
        self.set_nome_completo(nome_completo)
        self.set_contacto(contacto)
        self.set_email(email)
        self.alterar_senha(senha)
        self.set_nome_utilizador(nome_utilizador)

    def get_id_usuario(self) -> int:
        return self.__id_usuario

    def set_id_usuario(self, valor: int) -> None:
        if valor <= 0:
            raise ValueError("O ID do utilizador deve ser positivo.")
        self.__id_usuario = valor

    def get_nome_completo(self) -> str:
        return self.__nome_completo

    def set_nome_completo(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("O nome é obrigatório.")
        self.__nome_completo = valor.strip()

    def get_contacto(self) -> int:
        return self.__contacto

    def set_contacto(self, valor: int) -> None:
        if valor <= 0:
            raise ValueError("O contacto deve ser um número positivo.")
        self.__contacto = valor

    def get_email(self) -> str:
        return self.__email

    def set_email(self, valor: str) -> None:
        if "@" not in valor or "." not in valor:
            raise ValueError("Introduza um email válido.")
        self.__email = valor.strip()

    def get_nome_utilizador(self) -> str:
        return self.__nome_utilizador

    def set_nome_utilizador(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("O nome de utilizador é obrigatório.")
        self.__nome_utilizador = valor.strip()

    def get_data_criacao(self) -> date:
        return self.__data_criacao

    def set_data_criacao(self, valor: date) -> None:
        if not isinstance(valor, date):
            raise TypeError("A data de criação deve ser uma data.")
        self.__data_criacao = valor

    def get_estado(self) -> bool:
        return self.__estado

    def set_estado(self, valor: bool) -> None:
        self.__estado = bool(valor)

    def iniciar_sessao(self, nome_utilizador: str, senha: str) -> bool:
        return (self.__estado and nome_utilizador == self.__nome_utilizador
                and hashlib.sha256(senha.encode()).hexdigest() == self.__senha_hash)

    def terminar_sessao(self) -> str:
        return f"Sessão de {self.__nome_utilizador} terminada."

    def atualizar_perfil(self, nome_completo: str | None = None,
                         contacto: int | None = None,
                         email: str | None = None) -> None:
        if nome_completo is not None:
            self.set_nome_completo(nome_completo)
        if contacto is not None:
            self.set_contacto(contacto)
        if email is not None:
            self.set_email(email)

    def alterar_senha(self, nova_senha: str) -> None:
        if len(nova_senha) < 4:
            raise ValueError("A senha deve ter pelo menos 4 caracteres.")
        self.__senha_hash = hashlib.sha256(nova_senha.encode()).hexdigest()

    def verificar_permissao(self, permissao: str) -> bool:
        return self.__estado and permissao in self.permissoes()

    def permissoes(self) -> set[str]:
        return set()

    def __str__(self) -> str:
        return (f"ID: {self.__id_usuario} | {self.__nome_completo} | "
                f"{self.__nome_utilizador} | {'Ativo' if self.__estado else 'Inativo'}")
