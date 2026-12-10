print('----- Envie valores e tenha seu maior número retornado -----')
varios_valores=[]
def recibo_lista():
    varios_valores=[]
    
    while True:
        print('Digite FIM para finalizar')
        entrada = input('Insira o valor que deseja:\n')
        if entrada.upper() == 'FIM':
            break
        
        valores = int(entrada)
        varios_valores.append(valores)
    if varios_valores:
        print(f'O maior valor de sua lista é: {max(varios_valores)}\n')
    else:
        print('Nenhum valor foi inserido na lista.\n')
iniciar = input('Deseja iniciar a lista? (S/N)\n')
if iniciar.upper() == 'S':
    recibo_lista()



