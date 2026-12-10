
# def mostrar_mapa(ocupados):
#     for fileira in ocupados:
#         for cadeira in fila:
#             print(cadeira, end=" ")
#         print()

def mostrar_mapa(ocupados):
    for i in range(10):
        for j in range(12):
            print(ocupados[i][j], end=" ")
        print()