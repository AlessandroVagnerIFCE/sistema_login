import login_backend

def registrar_usuario():
    usuario = input("Insira um nome de usuário: ")
    senha = input("Insira uma senha: ")
    confirma_senha = input("Insira a mesma senha novamente: ")

    if (senha == confirma_senha):
        return login_backend.register_user(usuario, senha)
    
    print("Não foi possível realizar o registro, verifique se você repetiu a senha corretamente.")
    return False


def fazer_login():
    usuario = input("Insira seu nome de usuário: ")
    senha = input("Insira sua senha: ")
    
    if (login_backend.check_auth_data(usuario, senha)): #Normalmente, caso isso seja validado, será iniciada uma sessão
        print("Acesso autorizado.") #Nesse caso, os dados do usuário, como configurações por exemplo, seriam acessados num banco de dados
        return True #Em sistemas web especificamente, o usuário receberia um cookie referente à sua sessão ativa
    
    print("Credenciais inválidas, verifique se seu nome de usuário e senha estão corretos.")
    return False



while True:
    print("\n")
    print("1 - Registrar novo usuário")
    print("2 - Fazer login")
    op = input("Escolha uma das opções: ")

    if (op == "1"):
        if (registrar_usuario()): #Alguns sistemas já iniciam uma sessão do usuário recém-registrado de imediato, não é nosso caso aqui
            print("Usuário registrado com sucesso.")
    elif (op == "2"):
        if (fazer_login()): #Normalmente isso encaminha o usuário para seu dashboard
            break #Como isso é apenas uma demonstração, o programa simplesmente encerra aqui
    else:
        print("Opção inválida.")