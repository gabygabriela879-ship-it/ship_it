import random
import time

def iniciar_jogo():
    print("========================================")
    print(" 👾 BEM-VINDO AO DESAFIO DO NÚMERO 👾 ")
    print("========================================")
    time.sleep(1)
    print("Eu sou o seu computador e acabei de pensar em um número entre 1 e 50.")
    print("Será que você consegue adivinhar qual é?")
    
    # O computador escolhe um número aleatório
    numero_secreto = random.randint(1, 50)
    tentativas = 0
    acertou = False

    # O loop principal do jogo (continua até acertar)
    while not acertou:
        chute_str = input("\nDigite o seu palpite: ")

        # Evita que o jogo quebre se digitar uma letra sem querer
        if not chute_str.isdigit():
            print("⚠️ Opa! Digite apenas números, jogador.")
            continue

        chute = int(chute_str)
        tentativas += 1

        # A lógica de decisão
        if chute == numero_secreto:
            print(f"\n🎉 BOOOM! Você hackeou a minha mente em {tentativas} tentativas, Saul! 🎉")
            acertou = True
        elif chute < numero_secreto:
        
            print("🔼 Muito baixo! Tente um número MAIOR.")
        else:
            print("🔽 Muito alto! Tente um número MENOR.")

# Chama a função para o jogo começar
iniciar_jogo()
