saldo = 1618.0

print("=== CAIXA ELETRÔNICO ===")
print("1. Consultar saldo.")
print("2. Sacar dinheiro.")
print("3. Depositar dinheiro.")
print("4. Sair.")

analise_saldo = input("Digite a opção que você quer [1, 2, 3 ou 4]: ")

lista = ["1", "2", "3", "4"]

while analise_saldo not in lista:
    print("Digite um número válido.")
    analise_saldo = input("Digite a opção que você quer [1, 2, 3 ou 4]: ")

if analise_saldo == "1":
    print(f"Seu saldo é R${saldo:.2f}")

if analise_saldo == "2":
    saque = float(input("Digite quanto quer sacar: "))

    if saque > saldo:
        print("Não foi possível sacar.")

    else:
        saldo = saldo - saque
        print(f"Você sacou R${saque:.2f}")
        print(f"Seu novo saldo é R${saldo:.2f}")

if analise_saldo == "3":
    depositar = float(input("Digite quanto deseja depositar: "))

    saldo = saldo + depositar

    print(f"Você depositou R${depositar:.2f}")
    print(f"Seu novo saldo é R${saldo:.2f}")

if analise_saldo == "4":
    print("Programa encerrado.")
