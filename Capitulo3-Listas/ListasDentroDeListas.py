inventario = []
resposta = "S"

# Cadastro de equipamentos
while resposta == "S":
    equipamento = [
        input("Equipamento: "),
        float(input("Valor: ")),
        int(input("Número Serial: ")),
        input("Departamento: ")
    ]
    inventario.append(equipamento)
    resposta = input('Digite "S" para continuar: ').upper()

# Exibição dos equipamentos
for elemento in inventario:
    print("\nNome.........: ", elemento[0])
    print("Valor........: R$", elemento[1])
    print("Serial.......: ", elemento[2])
    print("Departamento.: ", elemento[3])

# Busca por nome
busca = input("\nDigite o nome do equipamento que deseja buscar: ")
for elemento in inventario:
    if busca.lower() == elemento[0].lower():
        print("Valor..: R$", elemento[1])
        print("Serial.:", elemento[2])

# Depreciação por nome
depreciacao = input("\nDigite o nome do equipamento que será depreciado: ")
for elemento in inventario:
    if depreciacao.lower() == elemento[0].lower():
        print("Valor antigo: R$", elemento[1])
        elemento[1] *= 0.9
        print("Novo valor..: R$", elemento[1])

# Exclusão por número de série
serial = int(input("\nDigite o serial do equipamento que será excluído: "))
encontrado = False
for elemento in inventario[:]:  # usa cópia da lista
    if elemento[2] == serial:
        inventario.remove(elemento)
        encontrado = True
        print("Equipamento removido com sucesso.")
        break

if not encontrado:
    print("Equipamento com o serial informado não foi encontrado.")

# Exibição final do inventário
print("\n--- Inventário atualizado ---")
for elemento in inventario:
    print("\nNome.........: ", elemento[0])
    print("Valor........: R$", elemento[1])
    print("Serial.......: ", elemento[2])
    print("Departamento.: ", elemento[3])

valores=[]
for elemento in inventario:
  valores.append(elemento[1])
if len(valores)>0:
  print("O equipamento mais caro custa: ", max(valores))
  print("O equipamento mais barato custa: ", min(valores))
  print("O total de equipamentos é de: ", sum(valores))