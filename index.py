# Relatório de Vendas da Equipe

qtd_vendedores = int(input("Quantos vendedores? "))
qtd_dias = int(input("Quantos dias serão analisados? "))

total_equipe = 0
maior_venda = 0
melhor_vendedor = ""
maior_total_vendedor = 0

for i in range(qtd_vendedores):
    print(f"\nVendedor {i + 1}")

    nome = input("Nome: ")

    total_vendedor = 0
    dias_folga = 0

    for j in range(qtd_dias):
        venda = float(input(f"Venda do dia {j + 1}: R$ "))

        if venda < 0:
            continue

        if venda == 0:
            dias_folga += 1
        else:
            total_vendedor += venda

            if venda > maior_venda:
                maior_venda = venda

    media = total_vendedor / qtd_dias

    print("\nResumo do vendedor")
    print("Nome:", nome)
    print("Total vendido: R$", total_vendedor)
    print("Média por dia: R$", media)
    print("Dias de folga:", dias_folga)

    total_equipe += total_vendedor

    if total_vendedor > maior_total_vendedor:
        maior_total_vendedor = total_vendedor
        melhor_vendedor = nome

print("\n===== RELATÓRIO FINAL =====")
print("Total vendido pela equipe: R$", total_equipe)
print("Vendedor que mais vendeu:", melhor_vendedor)
print("Maior venda em um único dia: R$", maior_venda)