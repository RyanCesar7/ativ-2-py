# Perguntas, alternativas e respostas corretas
perguntas = [
    {
        "pergunta": "Qual é a capital do Brasil?",
        "alternativas": ["A) Rio de Janeiro", "B) Brasília", "C) São Paulo", "D) Salvador"],
        "correta": "B"
    },
    {
        "pergunta": "Quanto é 5 x 6?",
        "alternativas": ["A) 25", "B) 35", "C) 30", "D) 40"],
        "correta": "C"
    },
    {
        "pergunta": "Qual planeta é conhecido como planeta vermelho?",
        "alternativas": ["A) Marte", "B) Júpiter", "C) Vênus", "D) Saturno"],
        "correta": "A"
    },
    {
        "pergunta": "Quantos lados tem um triângulo?",
        "alternativas": ["A) 2", "B) 3", "C) 4", "D) 5"],
        "correta": "B"
    },
    {
        "pergunta": "Qual linguagem estamos usando neste programa?",
        "alternativas": ["A) Java", "B) C++", "C) Python", "D) PHP"],
        "correta": "C"
    }
]

# Variáveis gerais
total_partidas = 0
total_pontos = 0
melhor_pontuacao = 0

jogar_novamente = "sim"

while jogar_novamente.lower() == "sim":

    print("\n=== NOVA PARTIDA ===")

    pontos_partida = 0

    # Percorre as 5 perguntas
    for i, questao in enumerate(perguntas, start=1):

        print(f"\nPergunta {i}:")
        print(questao["pergunta"])

        for alternativa in questao["alternativas"]:
            print(alternativa)

        resposta = input("Digite a alternativa: ").upper()

        if resposta == questao["correta"]:
            print("Você acertou!")
            pontos_partida += 1
        else:
            print(f"Você errou! A resposta correta era {questao['correta']}.")

    # Resultado da partida
    print(f"\nPontuação da partida: {pontos_partida}/5")

    total_partidas += 1
    total_pontos += pontos_partida

    if pontos_partida > melhor_pontuacao:
        melhor_pontuacao = pontos_partida

    jogar_novamente = input(
        "\nDeseja jogar novamente? (sim/não): "
    ).lower()

# Resumo final
media = total_pontos / total_partidas

print("\n===== RESUMO GERAL =====")
print(f"Total de partidas jogadas: {total_partidas}")
print(f"Soma de todos os pontos: {total_pontos}")
print(f"Melhor pontuação em uma partida: {melhor_pontuacao}")
print(f"Média de pontos por partida: {media:.2f}")
print("Fim do jogo!")