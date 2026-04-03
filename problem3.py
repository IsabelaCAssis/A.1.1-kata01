def criar_inventario_corrigido():
    return [["Vazio" for _ in range(3)] for _ in range(3)]

# Teste da Correção
inv = criar_inventario_corrigido()
inv[0][0] = "Espada"

print("\nProblema 3: Inventário Corrigido")
for linha in inv:
    print(linha)

# Saída Esperada:
# ['Espada', 'Vazio', 'Vazio']
# ['Vazio', 'Vazio', 'Vazio']
# ['Vazio', 'Vazio', 'Vazio']