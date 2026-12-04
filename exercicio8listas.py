pessoas = {}
menores_de_idade = {}


while True:
    nome = input("Digite o nome: ").strip()
    idade = int(input("Digite a idade: "))
    cpf = input("Digite o CPF: ").strip()

   
    pessoas[cpf] = {
        "nome": nome,
        "idade": idade
    }

    continuar = input("Deseja cadastrar outra pessoa? (S/N): ").strip().upper()
    if continuar != 'S':
        break


for cpf, dados in list(pessoas.items()):
    if dados["idade"] < 18:
        
        menores_de_idade[cpf] = pessoas.pop(cpf)


print("\n--- Pessoas Maiores de Idade (18+) ---")
for cpf, dados in pessoas.items():
    print(f"CPF: {cpf} | Nome: {dados['nome']} | Idade: {dados['idade']}")

print("\n--- Pessoas Menores de Idade (<18) ---")
for cpf, dados in menores_de_idade.items():
    print(f"CPF: {cpf} | Nome: {dados['nome']} | Idade: {dados['idade']}")
