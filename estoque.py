import produto


class Estoque:

    def __init__(self):
        self.__produtos = {}

    
    def cadastrar_produto(self, nome, preco, quantidade):
        novo_produto = produto.Produto(nome, preco, quantidade)
        self.__produtos = novo_aluno
       


    def listar_produtos(self):
        for item in self.__produtos.values:
            print(item)


    def buscar_produto(self, nome):
        if nome in self.__produtos:
            print(self.__produtos["Nome"])
        else:
            print("Produto não encontrado.")

    
    def alterar_estoque(self, nome, quantidade):
        if nome in self.__produtos[nome]:
            self.__produtos[nome].set_quantidade(quantidade)
        else:
            print("Produto não encontrado.")

    
    def excluir_produto(self, nome):
        if nome in self.__produtos[nome]:
            self.__produtos.pop(nome)
        else:
            print("Produto não encontrado.")
