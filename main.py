from pessoa import Pessoa

nome = input('Digite seu nome: ').title()
idade = int(input('Digite sua idade: '))
       
    
p1 = Pessoa(nome, idade)

if idade >=18:
    with open('lista_maiores_idade.csv', 'a', encoding='utf-8') as arquivo:
        arquivo.write(f'Banco de Dados(Maiores de Idade): \nnome: {nome}\nIdade: {idade} anos\n-----------\n')
else:
     with open('lista_menores_idade.csv', 'a', encoding='utf-8') as arquivo:
        arquivo.write(f'Banco de Dados(Menores de Idade): \nNome: {nome}\nIdade: {idade} anos\n-----------\n')

print(p1.info())

    