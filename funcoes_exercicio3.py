
def soma_imposto(taxa, custo):
    imposto = custo * (taxa / 100)
    preco_final = custo + imposto
    return preco_final

taxa = float(input("Digite a taxa de imposto (em %): "))
custo = float(input("Digite o custo do item: "))
preco_final = soma_imposto(taxa, custo)
print(f"O preço final com imposto é: {preco_final}")
