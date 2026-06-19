import json
import produto
import estoque

def salvar(estoque):
    produtos = {}
    for nome, itens in estoque.items():
        produtos[nome] = {
            "Nome": itens.nome,
            "Preço": itens.preco,
            "Estoque": itens.quantidade,
            "Valor Estoque": itens.valor_estoque
        }
    with open("produtos.json", "w", encoding='utf-8') as arquivo:
        json.dump(produtos, arquivo, indent=4, ensure_ascii=False)


def carregar():
    estoque = {}
    try:
        with open("produtos.json", "r", encoding='utf-8') as arquivo:
            produtos = json.load(arquivo)
            for nome, info in produtos.items():
                novo_produto = produto.Produto(info["Nome"], info["Preço"], info["Estoque"], info["Valor Estoque"])
                estoque[nome] = novo_produto
            return estoque
    except FileNotFoundError:
        return {}
        


