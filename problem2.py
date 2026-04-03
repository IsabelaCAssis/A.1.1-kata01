def binary_search(lista, alvo, inicio=0, fim=None):
    if fim is None:
        fim = len(lista) - 1
    
    if inicio > fim:
        return -1
    
    meio = (inicio + fim) // 2
    
    if lista[meio] == alvo:
        return meio
    elif lista[meio] > alvo:
        return binary_search(lista, alvo, inicio, meio - 1)
    else:
        return binary_search(lista, alvo, meio + 1, fim)

# --- Testes ---
if __name__ == "__main__":
    print("\nProblema 2: Testes")
    lista_teste = [1, 3, 5, 7, 9, 11]
    print(f"Lista vazia: {binary_search([], 7)}")          # -1
    print(f"Único (existe): {binary_search([42], 42)}")    # 0
    print(f"Único (não existe): {binary_search([42], 7)}") # -1
    print(f"Primeiro: {binary_search(lista_teste, 1)}")    # 0
    print(f"Último: {binary_search(lista_teste, 11)}")     # 5
    print(f"Não existe (entre): {binary_search(lista_teste, 4)}") # -1