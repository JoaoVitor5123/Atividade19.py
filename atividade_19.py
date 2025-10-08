# Faça um dicionário com 3 frutas e seus respectivos preços. Depois, peça ao usuário para digitar o nome de uma fruta e exiba o preço correspondente.
frutas = {'Maçã': 7.90, 'Banana': 5.98, 'Melancia': 6}
fruta = input("Digite o nome da fruta: ")
if fruta in frutas:
    print(f"O preço da {fruta} é: RS$ {frutas[fruta]:.2f}")
else:
    print("Essa fruta não petence no nosso cadastro!")

