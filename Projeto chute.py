print('Bem-vindo ao mini jogo de chute')

guess = 0
while guess != 5:
 g = input('escolha um número de 1 a 10:')
 guess = int(g)
 if guess == 5:
        print('Parabéns, você ganhou!')
 else:
        if guess > 5:
            print('Muito Alto')
            print('Tente novamente!')
        else:
            print('Muito Baixo')
            print('Tente novamente!')
print('Fim do jogo')