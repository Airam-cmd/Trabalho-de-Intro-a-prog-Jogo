import math
import pygame

pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()

class Personagem:
    def __init__(self):
        self.imagem = pygame.image.load("images.png").convert_alpha()
        self.rect = self.imagem.get_rect(
            center=(screen.get_width() / 2, screen.get_height() / 2)
        )

    def desenhar(self, tela):
        tela.blit(self.imagem, self.rect)

jogador = Personagem()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((30, 30, 30))   
    jogador.desenhar(screen)     
    pygame.display.flip()        
    clock.tick(60)
