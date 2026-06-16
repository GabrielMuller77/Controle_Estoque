class Produto:

    def __init__(self, nome, preco, quantidade):
        self.__nome = nome
        self.__preco = preco
        self.__quantidade = quantidade

    
    @property
    def nome(self):
        return self.__nome

    
    @nome.setter
    def nome(self, nome):
        if not isinstance(nome, str):
            print("O nome deve ser uma string.")
        elif not nome.isalnum():
            print("Nome inválido.")
        else:
            self.__nome = nome
             
    
    @property
    def preco(self):
        return f"R${self.__preco}"

    @setter.preco
    def preco(self, preco):
        if not isinstance(preco, float):
            print("O preço está incorreto.")
        elif not nome.isalphanumeric():
            print("Preço inválido.")
        else:
            self.__preco = preco

    
    @property
    def quantidade(self):
        return(self.__quantidade)
    

    @setter.quantidade
    def quantidade(self, quantidade):
        if not isinstance(quantidade, int):
            print("A quantidade informada está incorreta.")
        elif not nome.isalphanumeric():
            print("Quantidade inválida.")
        else:
            self.__preco = preco
            
