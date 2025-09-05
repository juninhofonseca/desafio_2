import textwrap


def menu():
    menu = """\n
================ MENU ================
[1]\tDepositar
[2]\tSacar
[3]\tExtrato
[4]\tCriar Usuário
[5]\tCriar Conta
[6]\tListar Usuários
[7]\tListar Contas
[0]\tSair
=> """
    return input(textwrap.dedent(menu))


def main():
    saldo = 0
    limite = 500
    EXTRATO_PADRAO = '''
================ EXTRATO ================
'''
    extrato = EXTRATO_PADRAO
    numero_saques = 0
    LIMITE_SAQUES = 3
    lista_usuarios = []
    lista_contas = []
    usuario = {}

    while True:

        opcao = menu()

        if opcao == "1":
            valor = float(input("Informe o valor do depósito: "))
            saldo, extrato = deposito(valor, saldo, extrato)

        elif opcao == "2":
            valor = float(input("Informe o valor do saque: "))
            saldo, numero_saques, extrato = saque(
                saldo=saldo, valor=valor, limite=limite, numero_saques=numero_saques, LIMITE_SAQUES=LIMITE_SAQUES, extrato=extrato)
        elif opcao == "3":
            obter_extrato(saldo, extrato=extrato)
        elif opcao == "4":
            usuario = criar_usuario(
                nome=input("Informe o nome: "),
                cpf=int(input("Informe o CPF: ")),
                data_nascimento=input("Informe a data de nascimento: "),
                endereco=input("Informe o endereço: "),
                lista_usuarios=lista_usuarios)
            if usuario:
                lista_usuarios.append(usuario)
                print("Usuário criado com sucesso!")
        elif opcao == "5":
            numero_conta = len(lista_contas) + 1
            agencia = "0001"
            cpf = int(input("Informe o CPF do usuário: "))
            usuario = obter_usuario(cpf, lista_usuarios)
            if usuario:
                conta = criar_conta(agencia, numero_conta, usuario)
                if conta:
                    lista_contas.append(conta)
                print("Conta criada com sucesso!")
            else:
                print("Usuário não encontrado, por favor verifique o CPF informado.")
        elif opcao == "6":
            print("Listar usuários")
            for usuario in lista_usuarios:
                print(usuario)
        elif opcao == "7":
            listar_contas(lista_contas)
        elif opcao == "0":
            break
        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")


def listar_contas(lista_contas):
    print("Listar contas")
    for conta in lista_contas:
        print(f"""Agência: {conta['agencia']}
Número da conta: {conta['numero_conta']}
Titular: {conta['usuario']['nome']}""")
        print("==========================================")


def criar_usuario(nome, cpf, data_nascimento, endereco, lista_usuarios):
    if any(usuario['cpf'] == cpf for usuario in lista_usuarios):
        print("Já existe um usuário com esse CPF!")
        return None
    return {
        'nome': nome,
        'cpf': cpf,
        'data_nascimento': data_nascimento,
        'endereco': endereco
    }


def obter_usuario(cpf, lista_usuarios):
    for usuario in lista_usuarios:
        if usuario['cpf'] == cpf:
            return usuario
    return None


def criar_conta(agencia, numero_conta, usuario):
    return {
        'agencia': agencia,
        'numero_conta': numero_conta,
        'usuario': usuario
    }


def deposito(valor, saldo, extrato, /):
    if valor <= 0:
        print("Operação falhou! O valor informado é inválido.")
        return saldo
    saldo += valor
    extrato += f"Depósito: R$ {valor:.2f}\n"
    print(f"Depósito realizado com sucesso.")
    print(extrato)
    return saldo, extrato


def saque(*, saldo, valor, extrato, limite, numero_saques, LIMITE_SAQUES):
    if numero_saques >= LIMITE_SAQUES:
        print("Operação falhou! Número máximo de saques excedido.")
        return saldo, numero_saques, extrato
    if valor <= 0:
        print("Operação falhou! O valor informado é inválido.")
        return saldo, numero_saques, extrato
    if valor > saldo:
        print("Operação falhou! Você não tem saldo suficiente.")
        return saldo, numero_saques, extrato
    if valor > limite:
        print("Operação falhou! O valor do saque excede o limite.")
        return saldo, numero_saques, extrato

    saldo -= valor
    numero_saques += 1
    extrato += f"Saque: R$ {valor:.2f}\n"
    print(
        f"Saque realizado com sucesso. Número de saques hoje: {numero_saques}/{LIMITE_SAQUES}")
    print(extrato)
    return saldo, numero_saques, extrato


def obter_extrato(saldo, /, *, extrato):
    global EXTRATO_PADRAO
    print("Não foram realizadas movimentações." if extrato ==
          EXTRATO_PADRAO else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")


if __name__ == "__main__":
    main()
