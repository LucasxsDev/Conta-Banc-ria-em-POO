#-----------------------------------------------------------------------------------------------------#
from rich import print

#imports----------------------------------------------------------------------------------------------#

#var--------------------------------------------------------------------------------------------------#

#objects----------------------------------------------------------------------------------------------#
#-----------------------------------------------------------------------------------------------------#

def linha():
    """Separar linhas de código."""
    print('-' * 30)
    

def tela():
    """Interface pública para o usuário."""
    print('-' * 30)
    print('       [yellow]CONTA BANCÁRIA[/]')
    print('-' * 30)
    print('[yellow]1[/] - Cadastrar')
    print('[yellow]2[/] - Mostrar dados gerais')
    print('[yellow]3[/] - Mostrar dados individuais')
    print('[yellow]4[/] - Fazer um depósito')
    print('[yellow]5[/] - Fazer um saque')
    print('[yellow]6[/] - Sair')
    print('-' * 30)