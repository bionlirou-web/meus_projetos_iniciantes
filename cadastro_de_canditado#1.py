nome = str(input("Diigte o seu nome: "))

while nome != str(nome):
    print("Nome inválido")
    break
else:
    print(nome)

# idade

idade = int(input("Digite a sua idade: "))

while idade != int(idade):
    print("Digite um número válido para idade.")
    break
else:
    print(idade)

# cidade

cidade = str(input("Digite a cidade: "))

while cidade != str(cidade):
    print("Cidade com caracteres não encontrada.")
    break
else:
    print(cidade)

# renda mensal

renda_mensal = float(input("Digite a sua renda: "))

# análise dos dados

if idade >= 18:
    print("Requisito 1: Aprovado.")
if renda_mensal >= 3000:
    print("Requisito 2: Aprovado.")
else:
    print("Não aprovado no programa.")
