"""Programa principal da conta bancária: mostra o menu e executa a opção escolhida."""
#-----------------------------------------------------------------------------------------------------#
from classes import *
from interface import *
from rich.console import Console

#imports----------------------------------------------------------------------------------------------#
#var--------------------------------------------------------------------------------------------------#
cadastrados = []  # lista com todas as contas criadas
escolha = 0
pessoa = ''  # continua vazio até o primeiro cadastro
#objects----------------------------------------------------------------------------------------------#
# O Console entende as cores do rich tanto no print quanto no input
console = Console()
#-----------------------------------------------------------------------------------------------------#
# Laço principal: repete o menu até o usuário sair
while True:
    tela()
    try:
        escolha = int(console.input('[yellow]Escolha sua opção[/]: '))

    except (ValueError, TypeError):
        console.print('[red]Escolha uma opção válida[/].')
        continue

    except KeyboardInterrupt:  # usuário apertou Ctrl+C
        console.print('\n[red]Programa interrompido[/].')
        break

    if escolha < 1 or escolha > 6:
        console.print('[red]Escolha uma opção válida[/].')
        continue

    if escolha == 1:
        """Opção 1: cadastrar uma nova conta (nome, número e saldo)."""
        linha()
        nome = console.input('[yellow]Digite seu nome[/]: ')
        while True:
            try:
                numero_conta = int(console.input('[yellow]Número da conta[/]: '))
                while numero_conta < 0:
                    console.print('[red]Coloque valores maiores que 0[/].')
                    numero_conta = int(console.input('[yellow]Número da conta[/]: '))
                # Impede duas contas com o mesmo número
                for v in cadastrados:
                    while numero_conta == v.numero:
                        console.print('[red]Esse número já existe[/].')
                        numero_conta = int(console.input('[yellow]Número da conta[/]: '))
            except ValueError:
                console.print('[red]Escolha uma opção válida[/].')
                continue
            except KeyboardInterrupt:
                numero_conta = None  # None avisa que houve interrupção
                break
            else:
                break
        if numero_conta is None:
            console.print('\n[red]Programa interrompido[/].')
            break
        while True:
            try:
                saldo = float(console.input('[yellow]Saldo atual[/]: '))
                while saldo < 0:
                    console.print('[red]Coloque valores maiores que 0[/].')
                    saldo = float(console.input('[yellow]Saldo atual[/]: '))
            except ValueError:
                console.print('[red]Escolha uma opção válida[/].')
                continue
            except KeyboardInterrupt:
                numero_conta = None
                break
            else:
                break
        if numero_conta is None:
            console.print('\n[red]Programa interrompido[/].')
            break
        # Cria o objeto Conta e guarda na lista
        pessoa = Conta(nome=nome, numero=numero_conta, saldo=saldo)
        cadastrados.append(pessoa)
        continue

    if escolha == 2:
        """Opção 2: listar todas as contas cadastradas."""
        if pessoa == '':
            console.print('[red]Cadastre seus dados inicialmente[/].')
            continue
        linha()
        console.print()
        for v in cadastrados:
            console.print(v.__str__())
            console.print()
        continue

    if escolha == 3:
        """Opção 3: consultar uma conta pelo número."""
        if pessoa == '':
            console.print('[red]Cadastre seus dados inicialmente[/].')
            continue
        linha()
        while True:
            try:
                numero_conta = int(console.input('[yellow]Número da conta[/]: '))
                # Cria uma lista só com os números e verifica se o digitado está nela
                while numero_conta not in [v.numero for v in cadastrados]:
                    console.print('[red]Número não existente[/].')
                    numero_conta = int(console.input('[yellow]Número da conta[/]: '))
                linha()
            except (ValueError, TypeError):
                console.print('[red]Escolha uma opção válida[/].')
                continue
            except KeyboardInterrupt:
                numero_conta = None
                break
            else:
                break
        if numero_conta is None:
            console.print('\n[red]Programa interrompido[/].')
            break
        for v in cadastrados:
            if numero_conta == v.numero:
                console.print(v.__str__())
        continue

    if escolha == 4:
        """Opção 4: depositar um valor em uma conta."""
        if pessoa == '':
            console.print('[red]Cadastre seus dados inicialmente[/].')
            continue
        linha()
        while True:
            try:
                deposito = float(console.input('[yellow]Valor de depósito[/]: '))
                while deposito < 0:
                    console.print('[red]Coloque valores maiores que 0[/].')
                    deposito = float(console.input('[yellow]Valor de depósito[/]: '))
            except (ValueError, TypeError):
                console.print('[red]Escolha uma opção válida[/].')
                continue
            except KeyboardInterrupt:
                numero_conta = None
                break
            else:
                break
        if numero_conta is None:
            console.print('\n[red]Programa interrompido[/].')
            break
        while True:
            try:
                numero_conta = int(console.input('[yellow]Número da conta[/]: '))
                while numero_conta not in [v.numero for v in cadastrados]:
                    console.print('[red]Número não existente[/].')
                    numero_conta = int(console.input('[yellow]Número da conta[/]: '))
            except (ValueError, TypeError):
                console.print('[red]Escolha uma opção válida[/].')
                continue
            except KeyboardInterrupt:
                numero_conta = None
                break
            else:
                break
        if numero_conta is None:
            console.print('\n[red]Programa interrompido[/].')
            break
        # Procura a conta e chama o método de depósito nela
        for v in cadastrados:
            if numero_conta == v.numero:
                Conta.deposito(v, deposito)
        continue

    if escolha == 5:
        """Opção 5: sacar um valor de uma conta."""
        if pessoa == '':
            console.print('[red]Cadastre seus dados inicialmente[/].')
            continue
        linha()
        while True:
            try:
                saque = float(console.input('[yellow]Valor de saque[/]: '))
                while saque < 0:
                    console.print('[red]Coloque valores maiores que 0[/].')
                    saque = float(console.input('[yellow]Valor de saque[/]: '))
            except (ValueError, TypeError):
                console.print('[red]Escolha uma opção válida[/].')
                continue
            except KeyboardInterrupt:
                numero_conta = None
                break
            else:
                break
        if numero_conta is None:
            console.print('\n[red]Programa interrompido[/].')
            break
        while True:
            try:
                numero_conta = int(console.input('[yellow]Número da conta[/]: '))
                while numero_conta not in [v.numero for v in cadastrados]:
                    console.print('[red]Número não existente[/].')
                    numero_conta = int(console.input('[yellow]Número da conta[/]: '))
            except (ValueError, TypeError):
                console.print('[red]Escolha uma opção válida[/].')
                continue
            except KeyboardInterrupt:
                numero_conta = None
                break
            else:
                break
        if numero_conta is None:
            console.print('\n[red]Programa interrompido[/].')
            break
        # Procura a conta e chama o método de saque nela
        for v in cadastrados:
            if numero_conta == v.numero:
                Conta.saque(v, saque)
        continue

    if escolha == 6:
        """Opção 6: finalizar o programa."""
        console.print()
        console.print('[yellow]Muito obrigado[/]! [yellow]Volte sempre[/]!')
        linha()
        break