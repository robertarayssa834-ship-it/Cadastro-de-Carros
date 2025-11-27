# main.py

from models.carro import Carro

def menu():
    print("\n=== SISTEMA DE CADASTRO DE CARROS ===")
    print("1 - Cadastrar carro")
    print("2 - Listar carros")
    print("0 - Sair")
    return input("Escolha uma opção: ")

while True:
    opcao = menu("escolha a marca: ")

    if opcao == "1":
        print("\n--- CADASTRAR CARRO ---")
        marca = input("Marca: BMW")
        modelo = input("Modelo: 53OE")
        ano = input("Ano: 2025")

        carro = Carro(marca, modelo, ano)
        carro.salvar_carro()

        print("Carro salvo com sucesso!")

    elif opcao == "2":
        lista = Carro("BMW", "53OE", "2025").carregar_todos()

        if not lista:
            print("Nenhum carro cadastrado ainda.")
        else:
            for c in lista:
                print(f"{c['BMW']} - {c['53OE']} - {c['2025']}")

    elif opcao == "0":
        print("Saindo...")
        break

    else:
        print("Opção inválida!")

