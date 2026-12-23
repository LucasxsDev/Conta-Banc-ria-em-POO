#-----------------------------------------------------------------------------------------------------#
from classes import *
from interface import *
#imports----------------------------------------------------------------------------------------------#
cadastrados = []
escolha = 0
pessoa = ''
#var--------------------------------------------------------------------------------------------------#

#objects----------------------------------------------------------------------------------------------#
#-----------------------------------------------------------------------------------------------------#
while True:
    tela()
    try:
        escolha = int(input('\033[33mEscolha sua opção\033[m: '))
                  
    except (ValueError, TypeError):
        print('\033[31mEscolha uma opção válida\033[m.')
        continue
        
    except KeyboardInterrupt:
        print('\n\033[31mPrograma interrompido\033[m.')
        break
        
    if escolha < 1 or escolha > 6:
        print('\033[31mEscolha uma opção válida\033[m.')
        continue
    
    if escolha == 1:
        linha()
        nome = input('\033[33mDigite seu nome\033[m: ')
        while True:
            try:
                numero_conta = int(input('\033[33mNúmero da conta\033[m: '))
                while numero_conta < 0:
                    print('\033[31mColoque valores maiores que 0\033[m.')
                    numero_conta = int(input('\033[33mNúmero da conta\033[m: '))                   
                for v in cadastrados:
                    while numero_conta == v.numero:
                        print('\033[31mEsse número já existe\033[m.')
                        numero_conta = int(input('\033[33mNúmero da conta\033[m: '))
            except ValueError:
                print('\033[31mEscolha uma opção válida\033[m.')
                continue
            except KeyboardInterrupt:
                numero_conta = None
                break
            else:
                break
        if numero_conta == None:
            print('\n\033[31mPrograma interrompido\033[m.')
            break
        while True:
            try:
                saldo = float(input('\033[33mSaldo atual\033[m: '))
                while saldo < 0:
                    print('\033[31mColoque valores maiores que 0\033[m.')
                    saldo = float(input('\033[33mSaldo atual\033[m: '))              
            except ValueError:
                print('\033[31mEscolha uma opção válida\033[m.')
                continue
            except KeyboardInterrupt:
                numero_conta = None
                break
            else:
                break
        if numero_conta == None:
            print('\n\033[31mPrograma interrompido\033[m.')
            break      
        pessoa = Conta(nome=nome, numero=numero_conta, saldo=saldo) 
        cadastrados.append(pessoa)
        continue
    
    if escolha == 2:
        if pessoa == '':
            print('\033[31mCadastre seus dados inicialmente\033[m.')
            continue
        linha()
        print()
        for v in cadastrados:
            print(v.__str__())
            print()
        continue
    
    if escolha == 3:
        if pessoa == '':
            print('\033[31mCadastre seus dados inicialmente\033[m.')
            continue
        linha()
        while True:
            try:
                numero_conta = int(input('\033[33mNúmero da conta\033[m: '))
                while numero_conta not in [v.numero for v in cadastrados]:
                    print('\033[31mNúmero não existente\033[m.')
                    numero_conta = int(input('\033[33mNúmero da conta\033[m: '))
                linha()
            except (ValueError, TypeError):
                print('\033[31mEscolha uma opção válida\033[m.')
                continue
            except KeyboardInterrupt:
                numero_conta = None
                break
            else:
                break
        if numero_conta == None:
            print('\n\033[31mPrograma interrompido\033[m.')
            break
        for v in cadastrados:
            if numero_conta == v.numero:
                print(v.__str__())
        continue
    
    if escolha == 4:
        if pessoa == '':
            print('\033[31mCadastre seus dados inicialmente\033[m.')
            continue
        linha()
        while True:
            try:
                deposito = float(input('\033[33mValor de depósito\033[m: '))
                while deposito < 0:
                    print('\033[31mColoque valores maiores que 0\033[m.')
                    deposito = float(input('\033[33mValor de depósito\033[m: '))                    
            except (ValueError, TypeError):
                print('\033[31mEscolha uma opção válida\033[m.')
                continue
            except KeyboardInterrupt:
                numero_conta = None
                break
            else:
                break
        if numero_conta == None:
            print('\n\033[31mPrograma interrompido\033[m.')
            break
        while True:
            try:
                numero_conta = int(input('\033[33mNúmero da conta\033[m: '))
                while numero_conta not in [v.numero for v in cadastrados]:
                    print('\033[31mNúmero não existente\033[m.')
                    numero_conta = int(input('\033[33mNúmero da conta\033[m: '))
            except (ValueError, TypeError):
                print('\033[31mEscolha uma opção válida\033[m.')
                continue
            except KeyboardInterrupt:
                numero_conta = None
                break
            else:
                break
        if numero_conta == None:
            print('\n\033[31mPrograma interrompido\033[m.')
            break
        for v in cadastrados:
            if numero_conta == v.numero:
                Conta.deposito(v, deposito)
        continue
    
    if escolha == 5:
        if pessoa == '':
            print('\033[31mCadastre seus dados inicialmente\033[m.')
            continue
        linha()
        while True:
            try:
                saque = float(input('\033[33mValor de saque\033[m: '))
                while saque < 0:
                        print('\033[31mColoque valores maiores que 0\033[m.')
                        saque = float(input('\033[33mValor de saque\033[m: '))
            except (ValueError, TypeError):
                print('\033[31mEscolha uma opção válida\033[m.')
                continue
            except KeyboardInterrupt:
                numero_conta = None
                break
            else:
                break
        if numero_conta == None:
            print('\n\033[31mPrograma interrompido\033[m.')
            break
        while True:
            try:
                numero_conta = int(input('\033[33mNúmero da conta\033[m: '))
                while numero_conta not in [v.numero for v in cadastrados]:
                    print('\033[31mNúmero não existente\033[m.')
                    numero_conta = int(input('\033[33mNúmero da conta\033[m: '))
            except (ValueError, TypeError):
                print('\033[31mEscolha uma opção válida\033[m.')
                continue
            except KeyboardInterrupt:
                numero_conta = None
                break
            else:
                break
        if numero_conta == None:
            print('\n\033[31mPrograma interrompido\033[m.')
            break
        for v in cadastrados:
            if numero_conta == v.numero:
                Conta.saque(v, saque)
        continue
    
    if escolha == 6:
        print()
        print('\033[33mMuito obrigado\033[m! \033[33mVolte sempre\033[m!')
        linha()
        break