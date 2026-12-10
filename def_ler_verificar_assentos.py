def ler_verificar_assentos():
    while True:
        try:
            fileira = int(input("Digite a fileira (1 a 10): "))
        except ValueError:
            print("Valor inválido! Digite apenas números.")
            continue

        if fileira < 0:
            return None
        if 1 <= fileira <= 10:
            break
        print("Fileira não existe! Escolha de 1 a 10.")

    while True:
        try:
            cadeira = int(input("Digite a cadeira (1 a 12): "))
        except ValueError:
            print("Valor inválido! Digite apenas números.")
            continue

        if cadeira < 0:
            return None
        if 1 <= cadeira <= 12:
            break
        print("Cadeira não existe! Escolha de 1 a 12.")

    return fileira - 1, cadeira - 1