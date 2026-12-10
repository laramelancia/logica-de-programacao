print('---- Adicione números na lista e receba apenas números pares ----')
def recibo_numeros():
    numeros=[]
    numeros_pares=[]
    while True:
        print('Digite FIM para finalizar')
        entrada=input('Insira os valores que deseja:\n')
        if entrada.strip().upper()=='FIM':
            break
        numeros.append(int(entrada))
        if int(entrada)%2==0:
            numeros_pares.append(int(entrada))
    return print(f'Os números pares são: {numeros_pares}!\n')
if input('Deseja iniciar? (S/N):\n').strip().upper()=='S':
    recibo_numeros()
else:
    print('Programa encerrado.')