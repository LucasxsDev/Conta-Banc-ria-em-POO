#-----------------------------------------------------------------------------------------------------#
from rich import print

#imports----------------------------------------------------------------------------------------------#

#var--------------------------------------------------------------------------------------------------#

#objects----------------------------------------------------------------------------------------------#
#-----------------------------------------------------------------------------------------------------#
class Conta:
    def __init__(self, nome='Usuário', numero=0, saldo=0):
        """
        Representa uma conta bancária simples.
        Armazena o nome do titular, o número da conta e o saldo.
        Permite fazer depósitos e saques.
        """
        #attributes
        """Inicializa a conta com os dados informados."""
        self.nome = nome
        self.numero = numero
        self.saldo = saldo
    #methods
    def deposito(self, valor):
        """Adiciona `valor` ao saldo da conta."""
        if valor > 0:
            self.saldo += valor
        else:
            print('[red]Não é permitido valores menores que 0[/].')
        
    def saque (self, valor):
        """Subtrai `valor` do saldo da conta."""
        if valor > 0:
            if valor <= self.saldo:
                self.saldo -= valor
            else:
                print('[red]Saldo insuficiente[/].')
        else:
            print('[red]Não é permitido valores menores que 0[/].')           
        
    def __str__(self):
        """Mostrar dados da conta do usuário.."""
        return f'[yellow]Conta N° {self.numero}[/]: \n[yellow]Nome[/] = {self.nome}\n[yellow]Saldo[/] = R$ {self.saldo:.2f}'