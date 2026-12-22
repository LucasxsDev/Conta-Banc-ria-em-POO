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
            print('\033[31mNão é permitido valores menores que 0\033[m.')
        
    def saque (self, valor):
        """Subtrai `valor` do saldo da conta."""
        if valor > 0:
            if valor <= self.saldo:
                self.saldo -= valor
            else:
                print('\033[31mSaldo insuficiente\033[m.')
        else:
            print('\033[31mNão é permitido valores menores que 0\033[m.')           
        
    def __str__(self):
        return f'\033[33mConta N° {self.numero}\033[m: \n\033[33mNome\033[m = {self.nome}\n\033[33mSaldo\033[m = R${self.saldo:.2f}'