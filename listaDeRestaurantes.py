listaDeRestaurantes = []

while True:
    print("\nLista de Restaurantes:\n")
    print("1. Cadastrar Restaurante")
    print("2. Excluir restaurante")
    print("3. Mostrar lista de restaurantes")
    print("4. Sair\n")

    result = int(input("Escolha sua opção: "))

    if result == 1: 
        novoRestaurante = input("\nDigite o nome do restaurante: ")
        listaDeRestaurantes.append(novoRestaurante)
        print("\nRestaurante adicionado!\n")
        print("Lista:")
        print(*listaDeRestaurantes, sep='\n')

    if result == 2:
        restauranteExcluido = input("\nDigite o nome do restaurante: ")
    
        for restaurante in listaDeRestaurantes:
            if restauranteExcluido.lower() in restaurante.lower():
                listaDeRestaurantes.remove(restauranteExcluido)
           
        print("\nRestaurante excluído!\n")
        print("Lista:")
        print(*listaDeRestaurantes, sep='\n')

    if result == 3:
            print("\n \nLista:")
            print(*listaDeRestaurantes, sep='\n')

    if result == 4:
        print("\nMuito obrigado!")

        break

    if result > 4:
        print("\nEscolha inválida.")


                
