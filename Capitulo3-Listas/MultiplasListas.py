equipamentos = []
valores = []
seriais = []
departamentos = []

# Cadastro de equipamentos
resposta = "S"
while resposta == "S":
    equipamentos.append(input("Equipamento: "))
    valores.append(float(input("Valor: ")))
    seriais.append(int(input("Número Serial: ")))
    departamentos.append(input("Departamento: "))
    resposta = input('Digite "S" para continuar: ').upper()

# Exibição dos equipamentos
for indice in range(len(equipamentos)):
    print("\nEquipamento..: ", (indice + 1))
    print("Nome.........: ", equipamentos[indice])
    print("Valor........: R$", valores[indice])
    print("Serial.......: ", seriais[indice])
    print("Departamento.: ", departamentos[indice])

# Exclusão de equipamento pelo serial
serial = int(input("\nDigite o serial do equipamento que será excluído: "))
encontrado = False

# Usar enumerate com cópia da lista (para evitar erro de índice durante exc

