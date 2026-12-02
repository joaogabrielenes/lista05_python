class Produto:
    def __init__(self, codigo = 0, descricao = "", preco = 0.0, quantidade = 0):
        self.codigo = codigo
        self.descricao = descricao
        self.preco = preco
        self.quantidade = quantidade

    @property
    def codigo(self):
        return self.__codigo
    @codigo.setter
    def codigo(self, codigo):
        self.__codigo = codigo


    @property
    def descricao(self):
        return self.__descricao
    @descricao.setter
    def descricao(self, descricao):
        self.__descricao = descricao


    @property
    def preco(self):
        return self.__preco
    @preco.setter
    def preco(self, preco):
        self.__preco = preco

    @property
    def quantidade(self):
        return self.__quantidade
    @quantidade.setter
    def quantidade(self, quantidade):
        if quantidade < 0:
            raise ValueError("o estoque não pode ficar negativo")
        self.__quantidade = quantidade


    def muda_estoque(self, acrescimo):

        if(self.__quantidade + acrescimo < 0):
            print("o estoque não pode ficar negativo")
        else:
            self.__quantidade = self.__quantidade + acrescimo

    def imprime_produto(self):
        print(f"\ncodigo: {self.__codigo} \ndescricao: {self.__descricao} \npreco: {self.__preco} \nquantidade: {self.__quantidade}")

class Livro(Produto):
    def __init__(self, codigo = 0, descricao = "", preco = 0.0, quantidade = 0, autor = "", numero_paginas = 0):
        super().__init__(codigo, descricao, preco, quantidade)
        self.autor = autor
        self.numero_paginas = numero_paginas

    @property
    def autor(self):
        return self.__autor
    @autor.setter
    def autor(self, autor):
        self.__autor = autor



    @property
    def numero_paginas(self):
        return self.__numero_paginas

    @numero_paginas.setter
    def numero_paginas(self, numero_paginas):
        self.__numero_paginas = numero_paginas


    def imprime_produto(self):
        super().imprime_produto()
        print(f"autor: {self.__autor} \nnumero de paginas: {self.__numero_paginas}")

class PecaCarro(Produto):
    def __init__(self, codigo = 0, descricao = "", preco = 0.0, quantidade = 0, tipo_carro = "", marca = ""):
        super().__init__(codigo,descricao,preco,quantidade)
        self.tipo_carro = tipo_carro
        self.marca = marca


    @property
    def tipo_carro(self):
        return self.__tipo_carro
    @tipo_carro.setter
    def tipo_carro(self, tipo_carro):
        self.__tipo_carro = tipo_carro

    @property 
    def marca(self):
        return self.__marca
    @marca.setter
    def marca(self, marca):
        self.__marca = marca

    def imprime_produto(self):
        super().imprime_produto()
        print(f"tipo do carro: {self.__tipo_carro} \nmarca do carro: {self.__marca}")


class Alimenticio(Produto):
    def __init__(self, codigo = 0, descricao = "", preco = 0.0, quantidade = 0, validade = ""):
        super().__init__(codigo, descricao, preco, quantidade)
        self.validade = validade

    @property
    def validade(self):
        return self.__validade
    @validade.setter
    def validade(self, validade):
        self.__validade = validade

    def imprime_produto(self):
        super().imprime_produto()
        print(f"validade {self.__validade}")