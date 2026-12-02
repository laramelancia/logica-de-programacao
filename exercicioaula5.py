import random


nomes = []

quantidade = int(input("Quantas rifas foram vendidas? "))

for i in range(quantidade):
  nome = input("Digite o nome do comprador: ")
  nomes.append(nome)

ganhador = random.choice(nomes)
print("O ganhador da rifa é:", ganhador)