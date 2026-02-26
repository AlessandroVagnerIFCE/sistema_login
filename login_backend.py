import hashlib
import user_register_data

#OBS: O ideal seria utilizar um banco de dados, mas optei por fazer dessa forma para mostrar como os dados são armazenados
#Nesse caso estou sobrescrevendo um arquivo contendo os dados de login dos usuários
#No caso ideal, o algoritmo de hash utilizado deveria ser mantido em segredo

registered_users = user_register_data.users

def hash_data(user: str, password: str):
    user_hashed = hashlib.sha512(user.encode()).hexdigest()
    password_hashed = hashlib.sha512(password.encode()).hexdigest()

    return (user_hashed, password_hashed)


def check_auth_data(user: str, password: str):
    hashed = hash_data(user, password)
    try:
        if (registered_users[hashed[0]] == hashed[1]):
            return True
    except:
        return False #Se caiu nesse except provavelmente o usuário não existe
    
    return False


def check_existing_user(user: str):
    user_hashed = hashlib.sha512(user.encode()).hexdigest()
    return user_hashed in registered_users


def register_user(user: str, password: str):
    if (not check_existing_user(user)):
        hashed = hash_data(user, password)
        registered_users[hashed[0]] = hashed[1]
        try:
            user_register_file = open("user_register_data.py", "w")
            user_register_file.write("users = "+str(registered_users))
            user_register_file.close()

            return True
        except:
            print("Erro ao registrar o usuário.")
            return False
        
    print("Já existe um usuário com esse nome.")
    return False