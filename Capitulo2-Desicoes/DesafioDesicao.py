nivel = input("Digite o nível de acesso: ").upper()

if nivel in ["ADM", "USR"]:
    genero = input("Digite o seu gênero (Feminino ou Masculino): ").upper()

    if nivel == "ADM":
        if genero == "FEMININO":
            print("Olá administradora")
        else:
            print("Olá administrador")
    elif nivel == "USR":
        if genero == "FEMININO":
            print("Olá usuária")
        else:
            print("Olá usuário")

elif nivel == "GUEST":
    print("Olá visitante")
else:
    print("Olá desconhecido(a)")
