# Aula - UC Programação de Aplicativos

# Mensagem de boas-vindas
print("=== Meu primeiro Programa ===")

# Variável com uma mensagem
mensagem = " Óla, mundo! "
print(mensagem)

# Solicitando o nome do usuário
nome = input(" Digite o seu nome: ")
cidade = input(" Digite sua cidade: ")
# Exibindo saudação personalizada
print(" Bem-vindo(a),", nome, "!\n\n barra n para saltar uma linha \n")
print(" Você acabou de escrever seu prmeiro programa Python! ")


# --- Desafio: Cálculo Simples ---
print("\n--- Calculadora Básica ---")

num1 = float(input(" Digite o primeiro número: "))
num2 = float(input(" Digite o segundo número: "))

soma = num1 + num2
subtracao = num1 - num2
multiplicacao = num1 * num2


print(f" Soma: {num1} + {num2} = {soma} ")
print(f"Subtração: {num1} - {num2} = {subtracao}")
print(f"Multiplicação {num1} * {num2} = {multiplicacao}")


nome = input(" Seu nome: ")
idade = int(input(" Sua idade: "))
print(f"la, {nome}! ")
print(f" Você tem {idade} anos.")
print(f" É mora em {cidade}. ")


#loop finito de 1 até 5
contador = 1
while contador <= 5:
    print(f" Contagem: {contador}")
    contador += 1
    print("Fim do loop!")

#loop infinito
while True:
    senha = input("Digite a senha: ")
    if senha == "python123":
        print("Acesso liberado!")
        break
    else:
        print("Senha incorreta. Tente novamente.")


