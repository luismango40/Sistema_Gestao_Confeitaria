from __future__ import annotations
from datetime import date, datetime, timedelta

from produto import Produto
from cliente import Cliente
from usuario import Usuario
from administradora import Administradora
from assistente import Assistente
from item_encomenda import ItemEncomenda
from encomenda import Encomenda
from movimento_financeiro import MovimentoFinanceiro
from pagamento import Pagamento
from despesa import Despesa
from relatorio_financeiro import RelatorioFinanceiro


# ---------------------------------------------------------------------------
# ARMAZENAMENTO TEMPORÁRIO
# ---------------------------------------------------------------------------
produtos: list[Produto] = []
clientes: list[Cliente] = []
utilizadores: list[Usuario] = []
encomendas: list[Encomenda] = []
pagamentos: list[Pagamento] = []
despesas: list[Despesa] = []
movimentos: list[MovimentoFinanceiro] = []

# Associação entre cada encomenda e os pagamentos que lhe pertencem.
pagamentos_encomendas: dict[int, list[Pagamento]] = {}


# ---------------------------------------------------------------------------
# FUNÇÕES AUXILIARES DE LEITURA E APRESENTAÇÃO
# ---------------------------------------------------------------------------
def linha() -> None:
    print("-" * 72)


def titulo(texto: str) -> None:
    print("\n" + "=" * 72)
    print(texto.center(72))
    print("=" * 72)


def pausa() -> None:
    input("\nPrima ENTER para continuar...")


def ler_texto(mensagem: str, permitir_vazio: bool = False) -> str:
    while True:
        valor = input(mensagem).strip()
        if valor or permitir_vazio:
            return valor
        print("Campo obrigatório. Tente novamente.")


def ler_inteiro(mensagem: str, minimo: int = 1) -> int:
    while True:
        try:
            valor = int(input(mensagem).strip())
            if valor < minimo:
                print(f"Introduza um número igual ou superior a {minimo}.")
            else:
                return valor
        except ValueError:
            print("Valor inválido. Introduza um número inteiro.")


def ler_decimal(mensagem: str, minimo: float = 0.0) -> float:
    while True:
        try:
            valor = float(input(mensagem).strip().replace(",", "."))
            if valor < minimo:
                print(f"O valor deve ser igual ou superior a {minimo:.2f}.")
            else:
                return valor
        except ValueError:
            print("Valor inválido. Introduza um número.")


def ler_data(mensagem: str) -> date:
    while True:
        try:
            return date.fromisoformat(input(mensagem + " (AAAA-MM-DD): ").strip())
        except ValueError:
            print("Data inválida. Exemplo correcto: 2026-12-25.")


def escolher_indice(lista: list, mensagem: str):
    if not lista:
        print("Não existem registos disponíveis.")
        return None
    for numero, objeto in enumerate(lista, 1):
        print(f"{numero}. {objeto}")
    numero = ler_inteiro(mensagem, 1)
    if numero > len(lista):
        print("Número fora da lista.")
        return None
    return lista[numero - 1]


def confirmar(mensagem: str) -> bool:
    return input(mensagem + " (s/n): ").strip().lower() == "s"


# ---------------------------------------------------------------------------
# PRODUTOS
# ---------------------------------------------------------------------------
def menu_produtos() -> None:
    while True:
        titulo("GESTÃO DE PRODUTOS")
        print("1. Cadastrar produto")
        print("2. Listar/consultar produtos")
        print("3. Actualizar dados de produto")
        print("4. Actualizar preço")
        print("5. Desactivar produto")
        print("0. Voltar")
        opcao = input("Opção: ").strip()

        try:
            if opcao == "1":
                produto = Produto(
                    ler_texto("Nome: "),
                    ler_texto("Descrição: "),
                    ler_decimal("Preço (Kz): "),
                    ler_texto("Tamanho: "),
                    ler_texto("Sabor: "),
                )
                produtos.append(produto)
                print(produto.cadastrar_produto())
            elif opcao == "2":
                escolhido = escolher_indice(produtos, "Número do produto: ")
                if escolhido:
                    print(escolhido.consultar_produto())
            elif opcao == "3":
                escolhido = escolher_indice(produtos, "Produto a actualizar: ")
                if escolhido:
                    escolhido.atualizar_produto(
                        ler_texto("Novo nome: "),
                        ler_texto("Nova descrição: ", True),
                        ler_texto("Novo tamanho: "),
                        ler_texto("Novo sabor: "),
                    )
                    print("Produto actualizado.")
            elif opcao == "4":
                escolhido = escolher_indice(produtos, "Produto: ")
                if escolhido:
                    escolhido.atualizar_preco(ler_decimal("Novo preço (Kz): "))
                    print("Preço actualizado.")
            elif opcao == "5":
                escolhido = escolher_indice(produtos, "Produto: ")
                if escolhido:
                    print(escolhido.desativar_produto())
                    produtos.remove(escolhido)
            elif opcao == "0":
                return
            else:
                print("Opção inválida.")
        except (ValueError, TypeError) as erro:
            print(f"Não foi possível concluir a operação: {erro}")
        pausa()


# ---------------------------------------------------------------------------
# CLIENTES
# ---------------------------------------------------------------------------
def menu_clientes() -> None:
    while True:
        titulo("GESTÃO DE CLIENTES")
        print("1. Cadastrar cliente")
        print("2. Listar/consultar clientes")
        print("3. Actualizar dados do cliente")
        print("4. Consultar histórico de encomendas")
        print("5. Desactivar cliente")
        print("0. Voltar")
        opcao = input("Opção: ").strip()

        try:
            if opcao == "1":
                cliente = Cliente(
                    ler_texto("Nome completo: "),
                    ler_inteiro("Contacto telefónico (apenas números): "),
                    ler_texto("Endereço: "),
                    date.today(),
                )
                clientes.append(cliente)
                print(cliente.cadastrar_cliente())
            elif opcao == "2":
                escolhido = escolher_indice(clientes, "Número do cliente: ")
                if escolhido:
                    print(escolhido.consultar_dados())
            elif opcao == "3":
                escolhido = escolher_indice(clientes, "Cliente: ")
                if escolhido:
                    escolhido.atualizar_dados(
                        ler_texto("Nome completo: "),
                        ler_inteiro("Contacto: "),
                        ler_texto("Endereço: "),
                    )
                    print("Dados actualizados.")
            elif opcao == "4":
                escolhido = escolher_indice(clientes, "Cliente: ")
                if escolhido:
                    historico = escolhido.consultar_historico_encomenda()
                    if not historico:
                        print("O cliente ainda não possui encomendas.")
                    for encomenda in historico:
                        print(encomenda)
            elif opcao == "5":
                escolhido = escolher_indice(clientes, "Cliente: ")
                if escolhido:
                    escolhido.desativar_cliente()
                    print("Cliente desactivado.")
            elif opcao == "0":
                return
            else:
                print("Opção inválida.")
        except (ValueError, TypeError) as erro:
            print(f"Erro: {erro}")
        pausa()


# ---------------------------------------------------------------------------
# UTILIZADORES, ADMINISTRADORA E ASSISTENTES
# ---------------------------------------------------------------------------
def menu_utilizadores() -> None:
    while True:
        titulo("GESTÃO DE UTILIZADORES")
        print("1. Cadastrar administradora")
        print("2. Cadastrar assistente")
        print("3. Listar utilizadores")
        print("4. Testar início de sessão")
        print("5. Actualizar perfil")
        print("6. Alterar senha")
        print("7. Terminar sessão")
        print("0. Voltar")
        opcao = input("Opção: ").strip()

        try:
            if opcao in ("1", "2"):
                dados = {
                    "id_usuario": ler_inteiro("ID: "),
                    "nome_completo": ler_texto("Nome completo: "),
                    "contacto": ler_inteiro("Contacto: "),
                    "email": ler_texto("Email: "),
                    "senha": ler_texto("Senha (mínimo 4 caracteres): "),
                    "nome_utilizador": ler_texto("Nome de utilizador: "),
                    "data_criacao": date.today(),
                }
                if opcao == "1":
                    utilizador = Administradora(
                        **dados,
                        nome_negocio=ler_texto("Nome do negócio: "),
                        endereco_negocio=ler_texto("Endereço do negócio: "),
                        contacto_negocio=ler_texto("Contacto do negócio: "),
                        data_inicio_gestao=ler_data("Data de início da gestão"),
                    )
                else:
                    utilizador = Assistente(
                        **dados,
                        funcao=ler_texto("Função: "),
                        data_contratacao=ler_data("Data de contratação"),
                        horario_trabalho=ler_texto("Horário de trabalho: "),
                        obs=ler_texto("Observações (opcional): ", True),
                    )
                utilizadores.append(utilizador)
                print("Utilizador cadastrado.")
            elif opcao == "3":
                if not utilizadores:
                    print("Não existem utilizadores.")
                for utilizador in utilizadores:
                    print(utilizador)
            elif opcao == "4":
                nome = ler_texto("Nome de utilizador: ")
                senha = ler_texto("Senha: ")
                encontrado = next(
                    (u for u in utilizadores
                     if u.iniciar_sessao(nome, senha)), None
                )
                print("Sessão iniciada com sucesso." if encontrado
                      else "Credenciais inválidas ou utilizador inactivo.")
            elif opcao == "5":
                escolhido = escolher_indice(utilizadores, "Utilizador: ")
                if escolhido:
                    escolhido.atualizar_perfil(
                        ler_texto("Nome completo: "),
                        ler_inteiro("Contacto: "),
                        ler_texto("Email: "),
                    )
                    print("Perfil actualizado.")
            elif opcao == "6":
                escolhido = escolher_indice(utilizadores, "Utilizador: ")
                if escolhido:
                    escolhido.alterar_senha(ler_texto("Nova senha: "))
                    print("Senha alterada.")
            elif opcao == "7":
                escolhido = escolher_indice(utilizadores, "Utilizador: ")
                if escolhido:
                    print(escolhido.terminar_sessao())
            elif opcao == "0":
                return
            else:
                print("Opção inválida.")
        except (ValueError, TypeError) as erro:
            print(f"Erro: {erro}")
        pausa()


# ---------------------------------------------------------------------------
# ENCOMENDAS E ITENS DE ENCOMENDA
# ---------------------------------------------------------------------------
def menu_encomendas() -> None:
    while True:
        titulo("GESTÃO DE ENCOMENDAS")
        print("1. Registar encomenda")
        print("2. Listar/consultar encomendas")
        print("3. Actualizar dados da encomenda")
        print("4. Consultar histórico de encomendas de um cliente")
        print("0. Voltar")
        opcao = input("Opção: ").strip()

        try:
            if opcao == "1":
                if not clientes or not produtos:
                    print("É necessário cadastrar pelo menos um cliente e um produto.")
                    pausa()
                    continue
                cliente = escolher_indice(clientes, "Seleccione o cliente: ")
                if cliente is None:
                    pausa()
                    continue
                encomenda = Encomenda(
                    cliente, datetime.now(),
                    datetime.combine(ler_data("Data de entrega"), datetime.min.time()),
                    ler_texto("Observação: ", True),
                    ler_texto("Prioridade (Normal/Urgente): "),
                )
                while True:
                    print("\nProdutos disponíveis:")
                    produto = escolher_indice(produtos, "Produto (0 para terminar): ")
                    if produto is None:
                        break
                    quantidade = ler_inteiro("Quantidade: ")
                    personalizacao = ler_texto("Personalização (opcional): ", True)
                    item = ItemEncomenda(
                        produto, quantidade, produto.get_preco(), personalizacao
                    )
                    encomenda.adicionar_item(item)
                    print(f"Item adicionado. Subtotal: {item.calcular_subtotal():.2f} Kz")
                    if not confirmar("Adicionar outro produto?"):
                        break
                if encomenda.get_itens():
                    encomendas.append(encomenda)
                    cliente.adicionar_encomenda_historico(encomenda)
                    print(f"Encomenda registada. Total: {encomenda.get_valor_total():.2f} Kz")
                    print("Estado: Pendente de pagamento. Pague 50% ou 100% para confirmar.")
                else:
                    print("Encomenda não registada porque não contém itens.")
            elif opcao == "2":
                escolhido = escolher_indice(encomendas, "Encomenda: ")
                if escolhido:
                    print(escolhido.consultar_dados())
                    for item in escolhido.get_itens():
                        print("  ", item)
            elif opcao == "3":
                escolhido = escolher_indice(encomendas, "Encomenda: ")
                if escolhido:
                    escolhido.atualizar_dados(
                        ler_texto("Nova observação: ", True),
                        datetime.combine(ler_data("Nova data de entrega"), datetime.min.time()),
                        ler_texto("Prioridade: "),
                    )
                    print("Encomenda actualizada.")
            elif opcao == "4":
                cliente = escolher_indice(clientes, "Cliente: ")
                if cliente:
                    for enc in cliente.consultar_historico_encomenda():
                        print(enc)
            elif opcao == "0":
                return
            else:
                print("Opção inválida.")
        except (ValueError, TypeError) as erro:
            print(f"Erro: {erro}")
        pausa()


# ---------------------------------------------------------------------------
# PAGAMENTOS
# ---------------------------------------------------------------------------
def menu_pagamentos() -> None:
    while True:
        titulo("GESTÃO DE PAGAMENTOS")
        print("1. Registar pagamento total (100%)")
        print("2. Registar primeira prestação (50%)")
        print("3. Registar segunda prestação (50%)")
        print("4. Listar pagamentos")
        print("5. Consultar pagamentos de uma encomenda")
        print("6. Cancelar pagamento")
        print("0. Voltar")
        opcao = input("Opção: ").strip()

        try:
            if opcao in ("1", "2", "3"):
                encomenda = escolher_indice(encomendas, "Encomenda: ")
                if encomenda is None:
                    pausa()
                    continue
                associados = pagamentos_encomendas.setdefault(id(encomenda), [])
                pagos = [p for p in associados
                         if p.get_estado_pagamento() and p.get_estado_ativo()]
                total_pago = sum(p.get_valor() for p in pagos)
                total = encomenda.get_valor_total()
                restante = round(total - total_pago, 2)

                if opcao == "1":
                    if total_pago != 0:
                        raise ValueError("Pagamento total só pode ser escolhido antes de qualquer prestação.")
                    valor, tipo = total, "Total"
                elif opcao == "2":
                    if total_pago != 0:
                        raise ValueError("A primeira prestação já foi registada.")
                    valor, tipo = round(total * 0.5, 2), "1ª prestação"
                else:
                    if total_pago != round(total * 0.5, 2):
                        raise ValueError("A segunda prestação só pode ser paga após a primeira.")
                    valor, tipo = restante, "2ª prestação"

                pagamento = Pagamento(
                    datetime.now(), valor,
                    f"{tipo} da encomenda de {encomenda.get_cliente().get_nome_completo()}",
                    ler_texto("Método (Dinheiro/Transferência/TPA): "),
                    f"PG-{len(pagamentos) + 1:04d}", tipo,
                    ler_texto("Comprovativo (opcional): ", True),
                    False,
                    ler_texto("Observação (opcional): ", True),
                )
                pagamento.confirmar_pagamento()
                pagamentos.append(pagamento)
                movimentos.append(pagamento)
                associados.append(pagamento)
                encomenda.confirmar_encomenda(total_pago + valor)
                print(pagamento.registar_pagamento())
                print(f"Valor pago: {valor:.2f} Kz")
                print(f"Estado da encomenda: {encomenda.get_estado()}")
            elif opcao == "4":
                if not pagamentos:
                    print("Não existem pagamentos.")
                for pagamento in pagamentos:
                    print(pagamento)
            elif opcao == "5":
                encomenda = escolher_indice(encomendas, "Encomenda: ")
                if encomenda:
                    for pagamento in pagamentos_encomendas.get(id(encomenda), []):
                        print(pagamento)
            elif opcao == "6":
                pagamento = escolher_indice(pagamentos, "Pagamento: ")
                if pagamento:
                    pagamento.cancelar_pagamento()
                    print("Pagamento cancelado.")
            elif opcao == "0":
                return
            else:
                print("Opção inválida.")
        except (ValueError, TypeError) as erro:
            print(f"Erro: {erro}")
        pausa()


# ---------------------------------------------------------------------------
# DESPESAS
# ---------------------------------------------------------------------------
def menu_despesas() -> None:
    while True:
        titulo("GESTÃO DE DESPESAS")
        print("1. Registar despesa")
        print("2. Listar/consultar despesas")
        print("3. Actualizar despesa")
        print("4. Cancelar despesa")
        print("0. Voltar")
        opcao = input("Opção: ").strip()

        try:
            if opcao == "1":
                despesa = Despesa(
                    datetime.now(),
                    ler_decimal("Valor (Kz): "),
                    ler_texto("Descrição: "),
                    ler_texto("Método de pagamento: "),
                    ler_texto("Categoria: "),
                    "Registada",
                    ler_texto("Beneficiário: "),
                    ler_texto("Comprovativo (opcional): ", True),
                    confirmar("É uma despesa recorrente?"),
                )
                despesas.append(despesa)
                movimentos.append(despesa)
                print(despesa.registar_despesa())
            elif opcao == "2":
                if not despesas:
                    print("Não existem despesas.")
                for despesa in despesas:
                    print(despesa.consultar_despesas())
            elif opcao == "3":
                despesa = escolher_indice(despesas, "Despesa: ")
                if despesa:
                    despesa.atualizar_despesa(
                        ler_texto("Categoria: "),
                        ler_texto("Beneficiário: "),
                        ler_texto("Comprovativo: ", True),
                        confirmar("É recorrente?"),
                    )
                    print("Despesa actualizada.")
            elif opcao == "4":
                despesa = escolher_indice(despesas, "Despesa: ")
                if despesa:
                    despesa.cancelar_despesa()
                    print("Despesa cancelada.")
            elif opcao == "0":
                return
            else:
                print("Opção inválida.")
        except (ValueError, TypeError) as erro:
            print(f"Erro: {erro}")
        pausa()


# ---------------------------------------------------------------------------
# RELATÓRIOS FINANCEIROS
# ---------------------------------------------------------------------------
def menu_relatorios() -> None:
    titulo("RELATÓRIOS FINANCEIROS")
    try:
        inicio = ler_data("Data inicial")
        fim = ler_data("Data final")

        relatorio = RelatorioFinanceiro(inicio, fim)
        print(relatorio.gerar_relatorio(movimentos))
    except (ValueError, TypeError) as erro:
        print(f"Não foi possível gerar o relatório: {erro}")
    pausa()


# ---------------------------------------------------------------------------
# TESTES de Instância
# ---------------------------------------------------------------------------
def executar_testes_poo() -> None:
    titulo("TESTES DAS CLASSES")
    hoje = date.today()
    agora = datetime.now()
    data_entrega = agora + timedelta(days=3)

    # 1. Produto: dois objectos, getters, setters e operações.
    produto1 = Produto("Bolo de chocolate", "Bolo de aniversário", 25000.0, "Grande", "Chocolate")
    produto2 = Produto("Cupcake", "Doce individual", 1000.0, "Pequeno", "Baunilha")
    print("\n[Produto]")
    print(produto1.get_nome(), "|", produto1.get_preco(), "|", produto2.get_sabor())
    produto1.set_nome("Bolo especial")
    produto1.atualizar_preco(27000.0)
    print(produto1.consultar_produto(), produto2.cadastrar_produto())

    # 2. Cliente.
    cliente1 = Cliente("Ana Manuel", 923000001, "Benguela", hoje)
    cliente2 = Cliente("Paulo José", 923000002, "Lobito", hoje)
    print("\n[Cliente(s)]")
    cliente1.atualizar_dados("Ana Manuel Silva", 923111111, "Benguela")
    cliente2.cadastrar_cliente()

    print("--- Dados do Cliente 1 ---")
    print(cliente1.consultar_dados())
    print("\n--- Dados do Cliente 2 ---")
    print(cliente2.consultar_dados())

    # 3. Usuario.
    usuario1 = Usuario(101, "Utilizador", 900000001, "u1@teste.ao", "1234", "utilizador1", hoje)
    usuario2 = Usuario(102, "Usuario Teste", 900000002, "u2@teste.ao", "1234", "utilizador2", hoje)
    print("\n[Usuario]")
    print(usuario1.iniciar_sessao("alice1", "1234"))
    usuario1.atualizar_perfil("Alice Daniel", 900000003, "novo@teste.ao")
    usuario2.alterar_senha("5678")
    print(usuario1, usuario2.verificar_permissao("produtos"))

    # 4. Administradora (subclasse de Usuario).
    admin1 = Administradora(201, "Admin Um", 900000011, "admin1@teste.ao", "1234", "admin1",
                            hoje, "Doce Sabor", "Benguela", "900000099", hoje)
    admin2 = Administradora(202, "Admin Dois", 900000012, "admin2@teste.ao", "1234", "admin2",
                            hoje, "Doce Sabor 2", "Benguela", "900000098", hoje)
    print("\n[Administradora / Herança]")
    admin1.gerir_assistente(Assistente(301, "Assistente Teste", 900000031,
                         "at@teste.ao", "1234", "ateste", hoje, "Atendimento",
                         hoje, "08h-16h"))
    admin1.gerir_configuracoes("ALISUBEZER", "Benguela")
    print(admin1.get_nome_negocio(), admin2.get_endereco_negocio())

    # 5. Assistente (subclasse de Usuario).
    assistente1 = Assistente(301, "Assistente Um", 900000021, "a1@teste.ao", "1234",
                             "assistente1", hoje, "Atendimento", hoje, "08h-16h", "Turno manhã")
    assistente2 = Assistente(302, "Assistente Dois", 900000022, "a2@teste.ao", "1234",
                             "assistente2", hoje, "Caixa", hoje, "09h-17h")
    print("\n[Assistente / Herança]")
    assistente1.set_funcao("Gestão de encomendas")
    assistente1.registar_cliente(cliente1, clientes)
    assistente2.registar_encomenda(None, encomendas)
    print(assistente1.get_funcao(), assistente2.get_horario_trabalho())

    # 6. ItemEncomenda.
    item1 = ItemEncomenda(produto1, 1, produto1.get_preco(), "Mensagem de aniversário")
    item2 = ItemEncomenda(produto2, 12, produto2.get_preco(), "Em caixa")
    print("\n[ItemEncomenda]")
    item1.atualizar_quantidade(2)
    item2.atualizar_personalizacao("Embalagem especial")
    print(item1.calcular_subtotal(), item2.calcular_subtotal())

    # 7. Encomenda.
    encomenda1 = Encomenda(cliente1, agora, data_entrega, "Sem amendoim", "Urgente")
    encomenda2 = Encomenda(cliente2, agora, data_entrega, "Mensagem no bolo", "Normal")
    encomenda1.adicionar_item(item1)
    encomenda2.adicionar_item(item2)
    cliente1.adicionar_encomenda_historico(encomenda1)
    cliente2.adicionar_encomenda_historico(encomenda2)
    print("\n[Encomenda]")
    print(encomenda1.consultar_dados(), encomenda2.get_valor_total())

    # 8. MovimentoFinanceiro.
    movimento1 = MovimentoFinanceiro(agora, 500.0, "Movimento de teste 1", "Dinheiro")
    movimento2 = MovimentoFinanceiro(agora, 700.0, "Movimento de teste 2", "TPA")
    movimento1.set_descricao("Movimento actualizado")
    movimento2.validar_valor()
    print("\n[MovimentoFinanceiro]")
    print(movimento1.consultar_lancamento(), movimento2.get_valor())

    # 9. Pagamento: pagamento total e primeira prestação de teste.
    pagamento1 = Pagamento(agora, encomenda1.get_valor_total(),
                           "Pagamento total de teste", "TPA", "TESTE-001", "Total")
    pagamento2 = Pagamento(agora, encomenda2.get_valor_total() * 0.5,
                           "Primeira prestação de teste", "Dinheiro",
                           "TESTE-002", "1ª prestação")
    pagamento1.confirmar_pagamento()
    pagamento2.confirmar_pagamento()
    print("\n[Pagamento]")
    print(pagamento1.consultar_pagamento(), pagamento2.get_tipo_pagamento())

    # 10. Despesa.
    despesa1 = Despesa(agora, 5000.0, "Compra de farinha", "Dinheiro",
                       "Matéria-prima", "Registada", "Fornecedor A")
    despesa2 = Despesa(agora, 3000.0, "Pagamento de energia", "Transferência",
                       "Serviços", "Registada", "Empresa de energia")
    despesa1.atualizar_despesa("Ingredientes", "Fornecedor B", "REC-001", False)
    print("\n[Despesa]")
    print(despesa1.consultar_despesas(), despesa2.get_categoria())

    # 11. RelatorioFinanceiro.
    relatorio1 = RelatorioFinanceiro(hoje, hoje, 10000.0)
    relatorio2 = RelatorioFinanceiro(hoje, hoje, 20000.0)
    pagamento1.confirmar_pagamento()
    despesa1.registar_despesa()
    relatorio1.gerar_relatorio([pagamento1, despesa1, pagamento2, despesa2])
    print("\n[RelatorioFinanceiro]")
    print(relatorio1)
    print("Segundo relatório:", relatorio2.get_saldo_inicial())

    # Teste explícito da regra de negócio: 50% confirma; 50% restantes liquidam.
    print("\n[Regra de pagamento 50% + 50%]")
    valor = encomenda2.get_valor_total()
    teste_enc = Encomenda(cliente2, agora, data_entrega, "Teste de prestações")
    teste_enc.adicionar_item(ItemEncomenda(produto2, 2, produto2.get_preco()))
    total_teste = teste_enc.get_valor_total()
    primeira = Pagamento(agora, round(total_teste * 0.5, 2), "1ª prestação",
                         "Dinheiro", "REGRA-001", "1ª prestação")
    primeira.confirmar_pagamento()
    print("Confirmação após 50%:", teste_enc.confirmar_encomenda(primeira.get_valor()))
    segunda = Pagamento(agora, round(total_teste * 0.5, 2), "2ª prestação",
                        "Dinheiro", "REGRA-002", "2ª prestação")
    segunda.confirmar_pagamento()
    print("Total pago após segunda prestação:",
          primeira.get_valor() + segunda.get_valor(), "Kz")

    # Verificação de que existem dois objectos de cada classe.
    quantidades = {
        "Produto": [produto1, produto2],
        "Cliente": [cliente1, cliente2],
        "Usuario": [usuario1, usuario2],
        "Administradora": [admin1, admin2],
        "Assistente": [assistente1, assistente2],
        "ItemEncomenda": [item1, item2],
        "Encomenda": [encomenda1, encomenda2],
        "MovimentoFinanceiro": [movimento1, movimento2],
        "Pagamento": [pagamento1, pagamento2],
        "Despesa": [despesa1, despesa2],
        "RelatorioFinanceiro": [relatorio1, relatorio2],
    }
    print("\n" + "-" * 72)
    for nome, objetos in quantidades.items():
        print(f"{nome}: {len(objetos)} objectos criados.")
        assert len(objetos) >= 2
    print("ROTEIRO DE TESTES CONCLUÍDO.")


# ---------------------------------------------------------------------------
# MENU PRINCIPAL
# ---------------------------------------------------------------------------
def menu_principal() -> None:
    while True:
        titulo("SISTEMA DE GESTÃO DE CONFEITARIA")
        print("1. Gestão de produtos")
        print("2. Gestão de clientes")
        print("3. Gestão de utilizadores")
        print("4. Gestão de encomendas")
        print("5. Gestão de pagamentos")
        print("6. Gestão de despesas")
        print("7. Relatórios financeiros")
        print("8. Executar teste")
        print("0. Sair")
        opcao = input("\nSeleccione uma opção: ").strip()

        if opcao == "1":
            menu_produtos()
        elif opcao == "2":
            menu_clientes()
        elif opcao == "3":
            menu_utilizadores()
        elif opcao == "4":
            menu_encomendas()
        elif opcao == "5":
            menu_pagamentos()
        elif opcao == "6":
            menu_despesas()
        elif opcao == "7":
            menu_relatorios()
        elif opcao == "8":
            executar_testes_poo()
            pausa()
        elif opcao == "0":
            print("\nPrograma encerrado. Obrigado por utilizar o sistema.")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\n\nExecução interrompida pelo utilizador.")
