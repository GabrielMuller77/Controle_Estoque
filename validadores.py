def validar_opcao(self, opcao):
    if 1 <= opcao <= 6:
        opcao = True
    else:
        print("Opção inválida, tente novamente.")
        opcao = False


def validar_produto(self, nome):
    if isinstance(nome, str):
        nome = True
    else:
        print("Nome inválido.")
        nome = False
