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
        
    if escolha < 1 or escolha > 5:
        print('\033[31mEscolha uma opção válida\033[m.')
        continue
    
    if escolha == 1:
        linha()
        nome = input('\033[33mDigite seu nome\033[m: ')
        while True:
            try:
                conta = int(input('\033[33mNúmero da conta\033[m: '))
            except ValueError:
                print('\033[31mEscolha uma opção válida\033[m.')
                continue
            except KeyboardInterrupt:
                conta = None
                break
            else:
                break
        if conta == None:
            print('\n\033[31mPrograma interrompido\033[m.')
            break

        else:
            while True:
                try:
                    saldo = float(input('\033[33mSaldo atual\033[m: '))
                except ValueError:
                    print('\033[31mEscolha uma opção válida\033[m.')
                    continue
                except KeyboardInterrupt:
                    print('\n\033[31mPrograma interrompido\033[m.')
                    break
                else:
                    break        
            pessoa = Conta(nome=nome, numero=conta, saldo=saldo) 
            cadastrados.append(pessoa)
            linha()
            continue
    
    if escolha == 2:
        if pessoa == '':
            print('\033[31mCadastre seus dados inicialmente\033[m.')
            continue
        linha()
        #for v in cadastrados:
           # print(v.__str__())
            #print()
        continue
    
    if escolha == 3:
        if pessoa == '':
            print('\033[31mCadastre seus dados inicialmente\033[m.')
            continue
        linha()
        while True:
            try:
                deposito = float(input('\033[33mValor do depósito\033[m: '))
            except (ValueError, TypeError):
                print('\033[31mEscolha uma opção válida\033[m.')
                continue
            except KeyboardInterrupt:
                print('\n\033[31mPrograma interrompido\033[m.')
                break
            else:
                break
        Conta.deposito(pessoa, deposito)
        linha()
        continue
    
    if escolha == 4:
        if pessoa == '':
            print('\033[31mCadastre seus dados inicialmente\033[m.')
            continue
        linha()
        while True:
            try:
                saque = float(input('\033[33mValor de saque\033[m: '))
            except (ValueError, TypeError):
                print('\033[31mEscolha uma opção válida\033[m.')
                continue
            except KeyboardInterrupt:
                print('\n\033[31mPrograma interrompido\033[m.')
                break
            else:
                break
        Conta.saque(pessoa, saque)
        linha()
        continue
    
    if escolha == 5:
        print()
        print('\033[33mMuito obrigado\033[m! \033[33mVolte sempre\033[m!')
        linha()
        break