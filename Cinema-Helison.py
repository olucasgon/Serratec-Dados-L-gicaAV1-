"""
Fazer funçoes para cada etapa:
def(Criar a sala ) X
def(exibir a sala) X
def(reserva_assentos com validaçao por try except) X
def(exibir o relatório) X
def(Criação das variaveis e execução das funções anteriores//main com validaçao por try except)X
main()-Execução da main
"""





def criar_sala(linhas, colunas):
    #Cria e retorna a sala com os assentos 0.
    sala = []
    for i in range(linhas):
        sala.append([0] * colunas)
    return sala


def exibir_sala(sala):
    #Saida do mapa atual dos assentos.
    print("-----Cinema-----")
    print("Mapa de Assentos:\n")
    for fila in sala:
        for assento in fila:
            print(assento, end=" ")
        print()


def reservar_assento(sala, linha, coluna):
    #Valida e realiza a reserva (linhas 0 a 9, colunas 0 a 11).
    try:
        # Verifica se os índices existem 
        if linha >= len(sala) or coluna >= len(sala[0]):
            raise IndexError("\nAssento inválido! Digite linhas de 0 a 9 e colunas de 0 a 11.\n")

        # Verifica se o assento já está ocupado
        if sala[linha][coluna] == 1:
            raise ValueError("Assento já está reservado!!")

        # Efetua a reserva
        sala[linha][coluna] = 1
        print("\nAssento reservado com sucesso !!\n")
        return True

    except (IndexError, ValueError) as erro:
        print(erro)
        return False


def exibir_resumo(total_assentos, reservados, valor_ingresso):

    #Calcula e exibe o relatório final de ocupação e arrecadação.

    nao_reservados = total_assentos - reservados
    perc_reservados = (reservados / total_assentos) * 100
    perc_nao_reservados = (nao_reservados / total_assentos) * 100
    total_arrecadado = reservados * valor_ingresso

    print("--- RELATÓRIO CINEMA ---")
    print(f"Assentos reservados: {reservados} ({perc_reservados:.2f}%)")
    print(f"Assentos não reservados: {nao_reservados} ({perc_nao_reservados:.2f}%)")
    print(f"Total geral arrecadado: R$ {total_arrecadado:.2f}")


def main():
    linhas = 10
    colunas = 12
    valor_ingresso = 25.00
    reservados = 0

    cinema = criar_sala(linhas, colunas)
    exibir_sala(cinema)

    while True:
        try:
            entrada_linha = input("\nDigite a linha (0 a 9) ou 'sair' para encerrar: ")
            if entrada_linha.lower() == 'sair':
                break
            linha = int(entrada_linha)
            if linha < 0 or linha >= linhas:
                raise ValueError("Linha inválida! Digite um valor entre 0 e 9.")

            entrada_coluna = input("Digite a coluna (0 a 11) ou 'sair' para encerrar: ")
            if entrada_coluna.lower() == 'sair':
                break
            coluna = int(entrada_coluna)
            if coluna < 0 or coluna >= colunas:
                raise ValueError("Coluna inválida! Digite um valor entre 0 e 11.")

            if reservar_assento(cinema, linha, coluna):
                reservados += 1
                exibir_sala(cinema)

        except ValueError as erro:
            print(f"\nErro: {erro}")

    exibir_resumo(linhas * colunas, reservados, valor_ingresso)

main()