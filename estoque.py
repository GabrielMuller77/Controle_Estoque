import produto


class Estoque:

    def __init__(self):
        self.__produtos = {}

    
    def cadastrar_produto(self, nome, preco, quantidade):
        novo_produto = produto.Produto(nome, preco, quantidade)
        self.__produtos[nome] = novo_produto
       


    def listar_produtos(self):
        for produto in self.__produtos.values():
            print(produto)


    def buscar_produto(self, nome):
        if nome in self.__produtos:
            print(self.__produtos[nome])
        else:
            print("Produto não encontrado.")

    
    def alterar_estoque(self, nome, quantidade):
        if nome in self.__produtos:
            self.__produtos[nome].quantidade = quantidade
        else:
            print("Produto não encontrado.")

    
    def excluir_produto(self, nome):
        if nome in self.__produtos:
            self.__produtos.pop(nome)
        else:
            print("Produto não encontrado.")

    
    def get_produtos(self):
        return self.__produtos

    
    def carregar_produtos(self, produtos):
        self.__produtos = produtos