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
            try:
                quantidade = int(input("Quantidade: "))
            except ValueError:
                print("Valor inválido")
            e.cadastrar_produto(nome, preco, quantidade)
            arquivo_json.salvar(e.get_produtos())
        elif opcao == "2":
            e.listar_produtos()
        elif opcao == "3":
            nome = input("Qual produto deseja buscar: ")
            e.buscar_produto(nome)
        elif opcao == "4":
            nome = input("Qual produto deseja atualizar o estoque: ")
            if not validadores.validar_produto(nome):
                continue
            try:
                quantidade = int(input("Quanto de estoque deseja atualizar: "))
            except ValueError:
                print("Valor inválido")
            e.alterar_estoque(nome, quantidade)
            arquivo_json.salvar(e.get_produtos())
        elif opcao == "5":
            nome = input("Qual produto deseja excluir: ")
            e.excluir_produto(nome)
            arquivo_json.salvar(e.get_produtos())
        elif opcao == "6":
            print("Saindo...")
            break
        else:
            print("Opção escolhida inválida")
        

if __name__ == "__main__":
    main()