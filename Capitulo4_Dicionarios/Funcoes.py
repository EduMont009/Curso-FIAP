def perguntar():
    resposta = input(
        "O que deseja realizar?\n"
        "<I> - Para Inserir um usuário\n"
        "<P> - Para Pesquisar um usuário\n"
        "<E> - Para Excluir um usuário\n"
        "<L> - Para Listar um usuário\n"
        "<S> - Para Sair: "
    ).upper()
    return resposta

def inserir(dicionario):
    login = input("Digite o login: ").upper()
    nome = input("Digite o nome: ").upper()
    data = input("Digite a última data de acesso: ")
    estacao = input("Qual a última estação acessada: ").upper()
    dicionario[login] = [nome, data, estacao]
