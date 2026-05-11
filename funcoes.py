def adicionar_contato(contatos, nome, telefone, email):
  # nome: nome do contato
  # favorito: indicar se o contato é completada ou nao
  contato = {"nome": nome, "telefone": telefone, "email": email, "favorito": False}
  contatos.append(contato)
  print(f"Contato {nome} foi adicionado com sucesso!")

def ver_contatos(contatos):
  print("\nLista de contatos:")
  for indice, contato in enumerate(contatos, start=1):
    status = "✓" if contato["favorito"] else " "
    print(f"{indice}. [{status}] {contato['nome']} - {contato['telefone']} - {contato['email']}")
  #return

def ver_contatos_favoritos(contatos):
    print("\nContatos Favoritos:")
    for indice, contato in enumerate(contatos, start=1):
        if contato["favorito"]:
            print(f"{indice}. {contato['nome']} - {contato['telefone']} - {contato['email']}")

def atualizar_contato(contatos, indice, novo_nome, novo_telefone, novo_email):
  indice_contato_ajustado = int(indice) - 1 #ajustando o índice para acessar a lista (índice começa em 0)
  if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(contatos):
    contatos[indice_contato_ajustado]["nome"] = novo_nome
    contatos[indice_contato_ajustado]["telefone"] = novo_telefone
    contatos[indice_contato_ajustado]["email"] = novo_email
    print(f"Contato {indice} atualizado para {novo_nome}")
  else:
    print("Índice de contatos inválido.")
  return

def favoritar_contato(contatos, indice):
  indice_contato_ajustado = int(indice) - 1
  if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(contatos):
    contatos[indice_contato_ajustado]["favorito"] = True
    print(f"Contato {indice} favoritado.")
  else:
    print("Índice de contatos inválido.")
  return  

def desfavoritar_contato(contatos, indice):
  indice_contato_ajustado = int(indice) - 1
  if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(contatos):
    contatos[indice_contato_ajustado]["favorito"] = False
    print(f"Contato {indice} desfavoritado.")
  else:
    print("Índice de contatos inválido.")
  return  

def excluir_contato(contatos, indice):
    indice_contato_ajustado = int(indice) - 1
    if indice_contato_ajustado >= 0 and indice_contato_ajustado < len(contatos):
        contatos.pop(indice_contato_ajustado)
        print(f"Contato {indice} excluído.")
    else:
        print("Índice de contatos inválido.")
    print("Contatos excluídos com sucesso!")