agenda = {
    'cpf': [],
    'nome': [],
    'idade': [],
    'fone': []
}

print("=== Cadastro da Agenda ===")
print("Digite 'sair' no campo CPF para encerrar e ver os resultados.\n")

while True:
    cpf = input("Digite o CPF (ou 'sair' para encerrar): ").strip()
    
    
    if cpf.lower() == 'sair':
        break
        

    nome = input("Digite o nome: ").strip()
    idade = input("Digite a idade: ").strip()
    telefone = input("Digite o telefone: ").strip()
    

    agenda[cpf] = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone
    }
    print("Contato salvo com sucesso!\n")

print("\n=== Contatos Cadastrados ===")
for cpf, dados in agenda.items():
    print(f"{cpf}: {dados['nome']}-{dados['idade']}-{dados['telefone']}")
