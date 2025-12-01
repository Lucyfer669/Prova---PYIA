#Crie um programa em Python que simule um sistema de login. 
# O programa deve permitir ao usuário três tentativas 
# para acertar o nome de usuário e a senha corretos. 
# Caso o usuário erre as credenciais, 
# o programa deve fornecer uma mensagem informando quantas tentativas restam. 
# Se o usuário acertar, uma mensagem de boas-vindas deve ser exibida, 
# e o programa deve terminar imediatamente.
# Se todas as três tentativas falharem, 
# o programa deve usar um loop for para 
# exibir uma mensagem de "Acesso bloqueado" repetida três vezes.

#credencias do sistema
usuario_correto = "admin"
senha_correta = "1234"

tentativas = 3

#sistema de tentativa e erro
for tentativa in range(tentativas):
    print(f"\nTentativa {tentativa + 1} de {tentativas}")

    usuario = input("Digite o nome de usuário: ")
    senha = input("Digite a senha: ")

    if usuario == usuario_correto and senha == senha_correta:
        print("\nLogin bem-sucedido! Bem-vindo ao sistema!")
        break
    else:
        restante = tentativas - (tentativa + 1)
        if restante > 0:
            print(f"Credenciais incorretas. Você ainda tem {restante} tentativa(s).")

#bloq do sistema
else:
    for i in range(3):
        print("Acesso bloqueado.")