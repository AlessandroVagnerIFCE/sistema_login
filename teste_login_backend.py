#Testes automatizados do backend

import login_backend

print("Registrando um usuário.")
login_backend.register_user("usuario_teste", "senha_teste")

print("\n")
print("Verificando se as credenciais estão sendo validadas corretamente.")
print("Teste com credenciais válidas. Resultado esperado é True.")
print(login_backend.check_auth_data("usuario_teste", "senha_teste"))

print("\n")
print("Teste com senha incorreta. Resultado esperado é False.")
print(login_backend.check_auth_data("usuario_teste", "senha_errada"))

print("\n")
print("Teste com usuário inexistente. Resultado esperado é False.")
print(login_backend.check_auth_data("usuario_inexistente", "senha_teste"))