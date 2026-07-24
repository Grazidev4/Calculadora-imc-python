print("------ Calculadora de IMC ------")

# O .replace(',', '.') troca vírgula por ponto se a pessoa digitar "1,70"
peso = float(input("Digite o seu peso (em kg): ").replace(',', '.')) 
altura = float(input("Digite sua altura (em metros): ").replace(',', '.'))

IMC = peso / (altura ** 2)

print(f"Seu IMC é: {IMC:.2f}")

if IMC < 18.5:
    print("Você está abaixo do peso.")
elif IMC < 25:
    print("Você está com o peso normal.")
elif IMC < 30:
    print("Você está com sobrepeso.")
else:
    print("Você está com obesidade.")

print("------ Fim da Calculadora de IMC ------")