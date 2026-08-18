#Programa simples de cadastro para programa de financemaneto

nomes = []

quantidade = int(input("Digite a quantidade de vezes para análise: "))
for i in range (quantidade):
    nome = input("Digite um nome: ")
    nomes.append(nome)
print(nomes)

# Renda percapita (fase um do programa de financeamento)

print("Renda percapita: dois salários mínimos (R$2.326,00)")

for i in range(quantidade):
    renda = float(input("Digite a sua renda: "))
    if renda <= 2326:
        print("Aprovados na primeira fase.")
    else:
        print("Em análise.")
