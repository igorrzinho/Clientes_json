import json # importa os ultilitarios do json
from produto import Produto # do arquivo produto.py importe a Classe Produto

arq_produto = 'produtos.json'

def obter_produtos():
    try: # tente
        with open(arq_produto, 'r', encoding='utf-8') as arq:
            produtos = json.load(arq)
            lista_produtos = []
            for i in produtos:
                produto = Produto(i['nome'], i['preco']) # chama a classe produto e transforma de volta os objetos para produto
                lista_produtos.append(produto)# adiciona cada elemento ao final
            return lista_produtos
    except FileNotFoundError:# se o arquivo nao existe cai aqui e retorna um dicionario vazio
        return []

def salvar(produtos):
    produtos_json =[]
    for p in produtos: # vai percorrer todos os produtos
        i = {'nome':p.nome, 'preco':p.preco}
        produtos_json.append(i) #vai adicionar todos os produtos a lista 
    with open(arq_produto, 'w', encoding='utf-8') as arq: # vai criar caso o arquivo ainda nao exista
        json.dump(produtos_json, arq, indent=4) # salva no arquivo .json e define uma identacao de 4 espacos
    print(f"Produtos Salvos")

def add_produto(produtos):
    nome = input("digite o nome do produto:")
    while True: # enquanto nao for adicionado o preco certo vai repetir
        try: 
            preco = float(input("digite o preco do produto: "))
            if preco < 0:
                print("O preco nao pode ser negativo")
            else: # se o preco for positivo ele para o laco de repetiçao e continua
                break
        except ValueError:
            print("entrada invalida, digite apenas numeros.")
    produtos.append(Produto(nome, preco))
    print('produto adicionado')

def exibir_produtos(produtos):
    if not produtos: # verifica se tem produtos na lista e printa
        print("Sem produtos")
    else:
        print("Produtos -----------------------------------")
        for p in produtos:
            print(p)
        print("-----------------------------------")


def main():
    produtos = obter_produtos() 
    while True: # cria um laco que sempre vai se repetir
        print("escolha uma opcao")
        print("digite: 1 - para adicionar produto")
        print("digite: 2 - para ver todos produto")
        print("digite: 3 - para para salvar e sair")
        print("digite: qualquer tecla para para sair sem salvar")
        escolha=input("digite:")
        # verifica qual a opcao escolhida 
        if escolha == '1':
            add_produto(produtos)
        elif escolha == '2':
            exibir_produtos(produtos)
        elif escolha == '3':
            salvar(produtos)
            print("salvando e saindo...")
            break # sai do laco de repeticao
        else:
            print("saindo...")
            break # sai do laco de repeticao
if __name__ == "__main__":
    main()