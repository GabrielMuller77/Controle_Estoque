def validar_produto(nome):
    if nome.strip():
        return True
    else:
        print("Nome inválido.")
        return False

