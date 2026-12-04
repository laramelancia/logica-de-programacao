dicionario_principal = {}
dicionario_backup = {}

print("Digite 'sair' na chave para encerrar o programa.\n")

while True:
    chave = input("Digite a chave: ")
    if chave.lower() == 'sair':
        break
        
    valor = input("Digite o valor: ")


    dicionario_principal[chave] = valor
    
    
    dicionario_backup[chave] = valor

    
    if len(dicionario_principal) == 5:
        print("\n--- Limite de 5 itens atingido! ---")
        print("Dados do dicionário principal:", dicionario_principal)
        
        
        dicionario_principal.clear()
        print("Dicionário principal esvaziado.\n")


print("\nPrograma encerrado.")
print("Estado final do dicionário principal:", dicionario_principal)
print("Estado final do dicionário de backup:", dicionario_backup)
