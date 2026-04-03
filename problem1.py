def flatten(lista):
    resultado = []
    for item in lista:
        if isinstance(item, list):
            resultado.extend(flatten(item))
        else:
            resultado.append(item)
    return resultado

# --- Testes ---
if __name__ == "__main__":
    print("Problema 1: Testes")
    print(f"Vazia: {flatten([])}")                  # []
    print(f"Sem aninhamento: {flatten([1, 2, 3])}") # [1, 2, 3]
    print(f"Sublistas vazias: {flatten([[], [[], []], 1])}") # [1]
    print(f"Profundo: {flatten([[[[[1]]]]])}")      # [1]
    print(f"Único: {flatten([42])}")                # [42]
    print(f"Exemplo 1: {flatten([1, [2, [3, 4], 5], 6])}") # [1, 2, 3, 4, 5, 6]
    print(f"Exemplo 2: {flatten([[1, 2], [3, [4, [5]]]])}") # [1, 2, 3, 4, 5]