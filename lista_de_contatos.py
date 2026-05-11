from funcoes import adicionar_contato, ver_contatos, atualizar_contato, favoritar_contato, desfavoritar_contato, excluir_contato, ver_contatos_favoritos

contatos = []

while True:
  print("\nMenu do Gerenciador de Lista de contatos:")
  print("1. Adicionar contato")
  print("2. Ver contatos")
  print("3. Atualizar Contato")
  print("4. Favoritar Contato")
  print("5. Desfavoritar Contato")
  print("6. Listar Contatos Favoritos")
  print("7. Sair")

  escolha = input("Digite a sua escolha: ")

  if escolha == "1":
    nome_contato = input("Digite o nome do contato que deseja adicionar: ")
    telefone = input("Digite o telefone do contato: ")
    email = input("Digite o email do contato: ")
    adicionar_contato(contatos, nome_contato, telefone, email)
  elif escolha == "2":
    ver_contatos(contatos)        
  elif escolha == "3":
    ver_contatos(contatos)
    indice_contato = input("Digite o número do contato que deseja atualizar: ")
    novo_nome = input("Digite o novo nome do contato: ")
    novo_telefone = input("Digite o novo telefone do contato: ")
    novo_email = input("Digite o novo email do contato: ")
    atualizar_contato(contatos, indice_contato, novo_nome, novo_telefone, novo_email)
  elif escolha == "4":
    ver_contatos(contatos)    
    indice_contato = input("Digite o número do contato que deseja marcar como favorito: ")
    favoritar_contato(contatos, indice_contato)    
    ver_contatos(contatos)
  elif escolha == "5":    
    ver_contatos(contatos)    
    indice_contato = input("Digite o número do contato que deseja marcar como favorito: ")    
    desfavoritar_contato(contatos, indice_contato)      
    ver_contatos(contatos)
  elif escolha == "6":
    ver_contatos_favoritos(contatos)
  elif escolha == "7":
    break

print("Programa finalizado")