def selecao_assentos(mapa, linha, coluna):
    #faz a leitura da fila
    fila = mapa[linha]

     # marca o assento escolhido
    fila[coluna] = 1

    print("Assento reservado com sucesso!")
    mostrar_mapa(mapa)