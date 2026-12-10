def criar_sala(linhas,colunas):
    sala = []
    for i in range(linhas):
        sala.append([0]* colunas)
    return sala

#print(criar_sala(10,12))