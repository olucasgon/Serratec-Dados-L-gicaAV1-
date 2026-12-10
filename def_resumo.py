def exibir_resumo(total_assentos, reservados, valor_ingresso):
    #Calcula e exibe o relatório final de ocupação e arrecadação.
    nao_reservados = total_assentos - reservados
    perc_reservados = (reservados / total_assentos) * 100
    perc_nao_reservados = (nao_reservados / total_assentos) * 100
    total_arrecadado = reservados * valor_ingresso

    print("--- RELATÓRIO CINEMA ---")
    print(f"Assentos reservados: {reservados} ({perc_reservados}%)")
    print(f"Assentos não reservados: {nao_reservados} ({perc_nao_reservados}%)")
    print(f"Total geral arrecadado: R$ {total_arrecadado:.2f}")


exibir_resumo(100,40,25)