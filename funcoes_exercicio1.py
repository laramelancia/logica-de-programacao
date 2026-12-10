
import math

def calcula_area_circulo():
    """Solicita o raio e retorna a área do círculo."""
    print("\n--- Área do Círculo ---")
    raio = float(input("Digite o valor do raio: "))
    area = math.pi * (raio ** 2)
    return area

def calcula_area_triangulo():
    """Solicita a base e a altura e retorna a área do triângulo."""
    print("\n--- Área do Triângulo ---")
    base = float(input("Digite o valor da base: "))
    altura = float(input("Digite o valor da altura: "))
    area = (base * altura) / 2
    return area

def calcula_area_retangulo():
    """Solicita a largura e a altura e retorna a área do retângulo."""
    print("\n--- Área do Retângulo ---")
    largura = float(input("Digite o valor da largura/base: "))
    altura = float(input("Digite o valor da altura: "))
    area = largura * altura
    return area

def menu():
    """Exibe o menu principal e gerencia o fluxo do programa."""
    while True:
        print("\n========================================")
        print("Cálculo das áreas de figuras geométricas:")
        print("1. Círculo")
        print("2. Triângulo")
        print("3. Retângulo")
        print("4. Sair")
        print("========================================")
        
        opcao = input("Qual figura deseja calcular a área? (1-4): ").strip()
        
        if opcao == '1':
            resultado = calcula_area_circulo()
            print(f"A área do círculo é: {resultado:.2f}")
        elif opcao == '2':
            resultado = calcula_area_triangulo()
            print(f"A área do triângulo é: {resultado:.2f}")
        elif opcao == '3':
            resultado = calcula_area_retangulo()
            print(f"A área do retângulo é: {resultado:.2f}")
        elif opcao == '4':
            print("Programa encerrado. Até mais!")
            break
        else:
            print("Opção inválida! Por favor, escolha um número de 1 a 4.")

if __name__ == "__main__":
    menu()
