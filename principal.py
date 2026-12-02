from lista05 import Produto, Livro, PecaCarro, Alimenticio
def main():

    opcao = -1
    produtos = []

    while opcao != 0:
        print("\n1. cadastrar produto")
        print("2. alterar estoque de um produto pelo codigo")
        print("3. calcular valor total de um produto pelo codigo")
        print("4. imprimir todos os produtos de um tipo")
        print("5. imprimir todos os produtos")
        print("0. sair")

        try:
            opcao = int(input("digite uma opcao: "))

            if opcao == 1:

                tipo = int(input("Qual tipo de produto? 1. Livro | 2. Peça de Carro | 3. Alimenticio : "))

                if tipo not in (1, 2, 3):
                    print("valor invalido")
                    continue

                codigo = int(input("digite o codigo: "))

                existe = False

                for i in produtos:
                    if i.codigo == codigo:
                        existe = True
                        break

                if existe:
                    print("codigo ja cadastrado!")
                    continue

                if tipo == 1:
                    descricao = input("digite a descricao: ")
                    preco = float(input("digite o preco: "))
                    quantidade = int(input("digite a quantidade: "))
                    autor = input("digite o autor: ")
                    numero_paginas = int(input("digite o numero de paginas: "))

                    livro = Livro(codigo, descricao, preco, quantidade, autor, numero_paginas)

                    produtos.append(livro)

                elif tipo == 2: 
                    descricao = input("digite a descricao: ")
                    preco = float(input("digite o preco: "))
                    quantidade = int(input("digite a quantidade: "))
                    tipo_carro = input("digite o tipo do carro: ")
                    marca = input("digite a marca do carro: ")

                    carro = PecaCarro(codigo, descricao, preco, quantidade, tipo_carro, marca)       
                    produtos.append(carro)   
                elif tipo == 3:
                    descricao = input("digite a descricao: ")
                    preco = float(input("digite o preco: "))
                    quantidade = int(input("digite a quantidade: "))
                    validade = input("digite a validade: ")

                    alimento = Alimenticio(codigo, descricao, preco, quantidade, validade)

                    produtos.append(alimento)
            elif opcao == 2:
                codigo = int(input("digite o codigo para ser buscado: "))

                for i in produtos:
                    if(i.codigo == codigo):
                        acrescimo = int(input("qual o valor para adicionar/remover: "))
                        i.muda_estoque(acrescimo)
                        i.imprime_produto()
                        break
                else:
                    print("produto não encontrado!")
            elif opcao == 3:
                codigo = int(input("digite o codigo para ser buscado: "))

                for i in produtos:
                    if(i.codigo == codigo):
                        valor_total = i.quantidade * i.preco
                        print(f"valor total: {valor_total}")
                        break
                else:
                    print("não encontrado!")

            elif opcao == 4: 
                print("1. livro")
                print("2. peca de carro")
                print("3. alimenticio")

                tipo = int(input("escolha o tipo do produto: "))

                if tipo not in (1, 2, 3):
                    print("valor invalido")
                    continue

                for i in produtos:
                    if tipo == 1 and isinstance(i, Livro):
                        i.imprime_produto()
                    elif tipo == 2 and isinstance(i, PecaCarro):
                        i.imprime_produto()
                    elif tipo == 3 and isinstance(i, Alimenticio):
                        i.imprime_produto()

            elif opcao == 5:
                for i in produtos:
                    i.imprime_produto()

            elif opcao == 0:
                print("Saindo...")
            else:
                print("valor invalido")

        except ValueError:
            print("Entrada invalida!")
main()