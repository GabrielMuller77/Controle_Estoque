class Produto:

    def __init__(self, nome, preco, quantidade):
        self.__nome = nome
        self.__preco = preco
        self.__quantidade = quantidade

    
    @property
    def nome(self):
        return self.__nome

    

    @property
    def preco(self):
        return f"R${self.__preco}"

    @preco.setter
    def preco(self, preco):
        if preco <= 0:
            print("Valor inválido.")
        else:
            self.__preco = preco

    
    @property
    def quantidade(self):
        return(self.__quantidade)
    

    @setter.quantidade
    def quantidade(self, quantidade):
        if quantidade < 0:
            print("Valor inválido")
        else:
            self.__preco = preco
            
