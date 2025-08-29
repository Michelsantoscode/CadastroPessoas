class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade
    
    def info(self):
        return f'Meu nome é {self.nome}, tenho {self.idade} anos.'  
        