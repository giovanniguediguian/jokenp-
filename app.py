# Jogo Pedra, Papel e Tesoura(Jokenpô)
# O jogador escolhe entre Pedra, Papel ou Tesoura, e o computador faz uma escolha aleatória. O resultado é determinado pelas regras do jogo.

import time # Importa a biblioteca time para usar a função sleep, que cria uma pausa entre as mensagens "JO", "KEN e "PÔ".
from random import choice # Importa a função choise da biblioteca random para fazer a escolha aleatória do computador.
itens = ["Pedra", "Papel", "Tesoura"] # Define uma lista de itens que o computador pode escolher

# O loop while True é usado para permitir o jogador jogar várias vezes sem precisar reiniciar o programa. O jogo continua até que o jogador decida parar, respondendo "n" quando perguntado se deseja jogar novamente.
while True:
    # Solicita ao jogador escolher entre Pedra, Papel ou Tesoura, representados pelos números 1, 2 e 3 respectivamente. A escolha é armazenada na variável jogador. Logo em seguida, é definida a escolha do computador usando a função choice, que seleciona algum item aleatório do array itens.
    jogador = input("Escolha Pedra ( 1 ), Papel ( 2 ) ou Tesoura ( 3 ): ") 
    computador = choice(itens)
    # O programa imprime "JO", "KEN" e "PÔ" com uma pausa de 1 segundo entre cada palavra para criar um efeito de suspense antes de revelar a escolha do computador e o resultado do jogo.
    print("JO")
    time.sleep(1)
    print("KEN")
    time.sleep(1)
    print("PÔ")
    # O programa imprime a escolha do computador e, emseguida, compara a escolha do jogador com a do computador para determinar o resultado do jogo (vitória, derrota ou empate) de acordo com as regras tradicionais do jogo Pedra, Papel e Tesoura (Jokenpô).
    print(f"Computador escolheu: {computador}")
    if jogador == "1":
        if computador == "Pedra":
            print("Empate!")
        elif computador == "Papel":
            print("Computador venceu!")
        else:
            print("Jogador venceu!")
    elif jogador == "2":
        if computador == "Pedra":
            print("Jogador venceu!")
        elif computador == "Papel":
            print("Empate!")
        else:
            print("Computador venceu!")
    elif jogador == "3":
        if computador == "Pedra":
            print("Computador venceu!")
        elif computador == "Papel":
            print("Jogador venceu!")
        else:
            print("Empate!")
    # Se o jogador inserir uma opção inválida (diferente de "1", "2" ou "3") o programa imprime uma mensagem de erro e solicilita ao jogador que tente novamente.
    else:
        print("Opção inválida. Tente novamente.")
        continue
    # Após o resultado do jogo ser exibido, o programa pergunta ao jogador se ele deseja jogar novamente. Se o jogador responder "s", o loop continua e o jogo reinicia. Se o jogador responder "n", o programa agradece por jogar e encerra o loop, terminando a execução do programa.
    jogar_novamente = input("Deseja jogar novamente? (s/n): ")
    if jogar_novamente != "s":
        print("Obrigado por jogar!")
        break