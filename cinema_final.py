linhas = 10
colunas = 12
preco = 25.00

def criar_sala(linhas,colunas):

    sala = []

    for i in range(linhas):
        sala.append([0]* colunas)

    return sala

def mostrar_mapa(mapa):

    print("\nDigite um número negativo para encerrar o programa.\n")

    for linha in mapa:
        for assento in linha:
            print(assento, end=" ")
        print()    

def ler_verificar_assentos():

    while True:

        try:
            fileira = int(input("\nDigite a fileira (1 a 10): "))

        except ValueError:
            print("\nValor inválido! Digite apenas números.")
            continue

        if fileira < 0:
            return None
        
        if 1 <= fileira <= linhas:
            break

        print("\nFileira não existe! Escolha de 1 a 10.")

    while True:

        try:
            cadeira = int(input("\nDigite a cadeira (1 a 12): "))

        except ValueError:
            print("\nValor inválido! Digite apenas números.")
            continue

        if cadeira < 0:
            return None
        
        if 1 <= cadeira <= colunas:
            break

        print("\nCadeira não existe! Escolha de 1 a 12.")

    return fileira - 1, cadeira - 1

def selecao_assentos(mapa, linha, coluna):

    if mapa[linha][coluna] == 1:

        print("\nEste assento já está reservado!")

        return False

    mapa[linha][coluna] = 1

    print("\nAssento reservado com sucesso!\n")

    mostrar_mapa(mapa)

    return True

def calculos(mapa):

    reservados = 0

    for linha in mapa:
        
        reservados += linha.count(1)

    total_assentos = linhas * colunas

    nao_reservados = total_assentos - reservados

    percentual_reservados = (reservados / total_assentos) * 100

    percentual_nao_reservados = (nao_reservados / total_assentos) * 100

    arrecadacao = reservados * preco

    return (
        reservados,
        nao_reservados,
        percentual_reservados,
        percentual_nao_reservados,
        arrecadacao
    )

def relatorio(
    reservados,
    nao_reservados,
    percentual_reservados,
    percentual_nao_reservados,
    arrecadacao
):

    print("\n===== RELATORIO FINAL =====")

    print(f"\nQuantidade de assentos reservados: {reservados}")
    print(f"Percentual de assentos reservados: {percentual_reservados:.2f}%")

    print(f"\nQuantidade de assentos não reservados: {nao_reservados}")
    print(f"Percentual de assentos não reservados: {percentual_nao_reservados:.2f}%")

    print(f"\nTotal geral arrecadado: R$ {arrecadacao:.2f}")

    print("\nPrograma encerrado!")

def main():

    mapa = criar_sala(linhas, colunas)

    print("===== SISTEMA DE RESERVA DE CINEMA =====\n")

    mostrar_mapa(mapa)

    while True:

        assento = ler_verificar_assentos()

        if assento is None:

            print("\nEncerrando o programa...")

            break

        linha, coluna = assento

        selecao_assentos(mapa,linha,coluna)

    resultados = calculos(mapa)

    relatorio(*resultados)

if __name__ == "__main__":

    main()