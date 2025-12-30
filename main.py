import pygame
import os
from dotenv import load_dotenv

load_dotenv()

h = 300
w = 300

white = (255, 255, 255)
black = (0, 0, 0)
red   = (200, 0, 0)
blue  = (0, 0, 200)


table = [''] * 9
player = 'X'

endgame = False

pygame.init()
pygame.font.init()

font = pygame.font.SysFont('Arial', 80)

screen = pygame.display.set_mode((w, h))
clock  = pygame.time.Clock()

def draw_table():
    screen.fill(white)

    pygame.draw.line(screen, black, (100, 0), (100, 300), 3)
    pygame.draw.line(screen, black, (200, 0), (200, 300), 3)
    pygame.draw.line(screen, black, (0, 100), (300, 100), 3)
    pygame.draw.line(screen, black, (0, 200), (300, 200), 3)

def draw_symbols():
    for i in range(9):
        if table[i] != '':
            x = (i % 3) * 100 + 30
            y = (i // 3) * 100 + 20
            text = font.render(table[i], True, red if table[i] == 'X' else blue)
            screen.blit(text, (x, y))

def check_win():
    combinations = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]
    for a, b, c in combinations:
        if table[a] == table[b] == table[c] != "":
            return True
    return False


def check_tie():
    return "" not in table
running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN and not endgame:
            x, y = event.pos

            col = x // 100
            row = y // 100
            position = row * 3 + col

            if table[position] == '':
                table[position] = player

                if check_win():
                    print('Vitoria')
                    endgame = True
                    running = False
                
                elif check_tie():
                    print('Empate')
                    endgame = True
                    running = False

                else:
                    player = 'O' if player == 'X' else 'X'
    
    draw_table()
    draw_symbols()
    pygame.display.update()
pygame.quit()
