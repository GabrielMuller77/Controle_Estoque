import produto
import estoque
import validadores
import menu
import arquivo_json

def main():
    e = estoque.Estoque()
    e.carregar_produtos(arquivo_json.carregar())
    while True:
        opcao = menu.opcoes()
        if opcao == "1":
            nome = input("Nome do produto: ")
            if not validadores.validar_produto(nome):
                continue
            try:
                preco = float(input("Preço do produto: "))
            except ValueError:
                print("Valor inválido.")
                continue
            quantidade = int(input("Quantidade: "))
            e.cadastrar_produto(nome, preco, quantidade)
            arquivo_json.salvar(e.get_produtos())
        elif opcao == "2":
            e.listar_produtos()
        elif opcao == "3":
            nome = input("Qual produto deseja buscar: ")
            e.buscar_produto(nome)
        elif opcao == "4":
            nome = input("Qual produto deseja alterar o estoque: ")
            if not validadores.validar_produto(nome):
                continue
            quantidade = int(input("Nova quantidade: "))
            e.alterar_estoque(nome, quantidade)
        elif opcao == "5":
            nome = input("Qual produto deseja excluir: ")
            e.excluir_produto(nome)
        elif opcao == "6":
            print("Saindo...")
            break
        else:
            print("Opção escolhida inválida")
        

if __name__ == "__main__":
    main()