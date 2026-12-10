fileira1 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
fileira2 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
fileira3 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
fileira4 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
fileira5 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
fileira6 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
fileira7 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
fileira8 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
fileira9 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
fileira10 = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

reservados = 0
nao_reservados = 120
preco = 25.00


def mapa():
    print(["_1,_2,_3,_4,_ 5,_6,__7,__8,_ 9,_10"])
    print(f"1 {fileira1}")
    print(f"2 {fileira2}")
    print(f"3 {fileira3}")
    print(f"4 {fileira4}")
    print(f"5 {fileira5}")
    print(f"6 {fileira6}")
    print(f"7 {fileira7}")
    print(f"8 {fileira8}")
    print(f"9 {fileira9}")
    print(f"10{fileira10}")


def final():
    percentual_reservados = (reservados / 120) * 100
    percentual_nao_reservados = (nao_reservados / 120) * 100

    arrecadacao = reservados * preco

    print("===== SISTEMA DE RESERVA DE CINEMA ======")
    print(f"\nAssentos reservados: {reservados}")
    print(f"Assentos não reservados: {nao_reservados}")
    print(f"Percentual de assentos reservados: {percentual_reservados:.2f}%")
    print(f"Percentual de assentos não reservados: {percentual_nao_reservados:.2f}%")
    print(f"Arrecadação total: R$ {arrecadacao:.2f}")


print("===== SISTEMA DE RESERVA DE CINEMA ======")
print("\nMapa inicial de assentos:")
mapa()
print("\nDigite a fileira e a número do assento desejado.")
print("Digite um valor negativo para encerrar.")

while True:
    fileira = int(input("Fileira: "))
    match fileira:
        case 1:
            assento = int(input("Assento:"))
            if assento != 0:
                if fileira1[assento - 1] == 0:
                    fileira1[assento - 1] = 1
                    reservados += 1
                    nao_reservados -= 1
                    print("Assento reservado com sucesso")
                    mapa()
                elif fileira1[assento - 1] == 1:
                    print("Assento já está reservado")
                    mapa()
            else:
                final()
                break
        case 2:
            assento = int(input("Assento:"))
            if assento != 0:
                if fileira2[assento - 1] == 0:
                    fileira2[assento - 1] = 1
                    reservados += 1
                    nao_reservados -= 1
                    print("Assento reservado com sucesso")
                    mapa()
                elif fileira2[assento - 1] == 1:
                    print("Assento já está reservado")
                    mapa()
            else:
                final()
                break
        case 3:
            assento = int(input("Assento:"))
            if assento != 0:
                if fileira3[assento - 1] == 0:
                    fileira3[assento - 1] = 1
                    reservados += 1
                    nao_reservados -= 1
                    print("Assento reservado com sucesso")
                    mapa()
                elif fileira3[assento - 1] == 1:
                    print("Assento já está reservado")
                    mapa()
            else:
                final()
                break
        case 4:
            assento = int(input("Assento:"))
            if assento != 0:
                if fileira4[assento - 1] == 0:
                    fileira4[assento - 1] = 1
                    reservados += 1
                    nao_reservados -= 1
                    print("Assento reservado com sucesso")
                    mapa()
                elif fileira4[assento - 1] == 1:
                    print("Assento já está reservado")
                    mapa()
            else:
                final()
                break
        case 5:
            assento = int(input("Assento:"))
            if assento != 0:
                if fileira5[assento - 1] == 0:
                    fileira5[assento - 1] = 1
                    reservados += 1
                    nao_reservados -= 1
                    print("Assento reservado com sucesso")
                    mapa()
                elif fileira5[assento - 1] == 1:
                    print("Assento já está reservado")
                    mapa()
            else:
                final()
                break
        case 6:
            assento = int(input("Assento:"))
            if assento != 0:
                if fileira6[assento - 1] == 0:
                    fileira6[assento - 1] = 1
                    reservados += 1
                    nao_reservados -= 1
                    print("Assento reservado com sucesso")
                    mapa()
                elif fileira6[assento - 1] == 1:
                    print("Assento já está reservado")
                    mapa()
            else:
                final()
                break
        case 7:
            assento = int(input("Assento:"))
            if assento != 0:
                if fileira7[assento - 1] == 0:
                    fileira7[assento - 1] = 1
                    reservados += 1
                    nao_reservados -= 1
                    print("Assento reservado com sucesso")
                    mapa()
                elif fileira7[assento - 1] == 1:
                    print("Assento já está reservado")
                    mapa()
            else:
                final()
                break
        case 8:
            assento = int(input("Assento:"))
            if assento != 0:
                if fileira8[assento - 1] == 0:
                    fileira8[assento - 1] = 1
                    reservados += 1
                    nao_reservados -= 1
                    print("Assento reservado com sucesso")
                    mapa()
                elif fileira8[assento - 1] == 1:
                    print("Assento já está reservado")
                    mapa()
            else:
                final()
                break
        case 9:
            assento = int(input("Assento:"))
            if assento != 0:
                if fileira9[assento - 1] == 0:
                    fileira9[assento - 1] = 1
                    reservados += 1
                    nao_reservados -= 1
                    print("Assento reservado com sucesso")
                    mapa()
                elif fileira9[assento - 1] == 1:
                    print("Assento já está reservado")
                    mapa()
            else:
                final()
                break
        case 10:
            assento = int(input("Assento:"))
            if assento != 0:
                if fileira10[assento - 1] == 0:
                    fileira10[assento - 1] = 1
                    reservados += 1
                    nao_reservados -= 1
                    print("Assento reservado com sucesso")
                    mapa()
                elif fileira10[assento - 1] == 1:
                    print("Assento já está reservado")
                    mapa()
            else:
                final()
                break
        case 0:
            final()
            break
        case _:
            print("Dígito errado! Tente novamente")