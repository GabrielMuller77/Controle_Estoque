class Produto:

    def __init__(self, nome, preco, quantidade):
        self.__nome = nome
        self.__preco = preco
        self.__quantidade = quantidade
        self.__valor_estoque = quantidade * preco

    
    @property
    def nome(self):
        return self.__nome


    @property
    def preco(self):
        return self.__preco

    @preco.setter
    def preco(self, preco):
        if preco <= 0:
            print("Valor inválido.")
        else:
            self.__preco = preco

    
    @property
    def quantidade(self):
        return(self.__quantidade)
    

    @quantidade.setter
    def quantidade(self, quantidade):
        if quantidade < 0:
            print("Valor inválido")
        else:
            self.__quantidade = quantidade

    @property
    def valor_estoque(self):
        return self.__valor_estoque

    
    
    def __str__(self):
        return f"Nome: {self.__nome} | Preço: R${self.preco:.2f} | Quantidade: {self.__quantidade} | Valor Estoque: R${self.__valor_estoque:.2f}"
            
