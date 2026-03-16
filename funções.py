import pygame
# Função para checar colisão com barreiras
def check_collision(nova_posicao, barreiras):
    for wall in barreiras:
        if nova_posicao.colliderect(wall):
            return True
    return False

def aperta_teclas_mov(event, player):
    if event.type == pygame.KEYDOWN:
        # Dependendo da tecla, altera a velocidade
        if player.speedx == 0 and player.speedy == 0:
            if event.key == pygame.K_LEFT:
                player.speedx = -5
                player.speedy = 0
            if event.key == pygame.K_RIGHT:
                player.speedx = 5
                player.speedy = 0
            if event.key == pygame.K_UP:        
                player.speedy =- 5
                player.speedx = 0
            if event.key == pygame.K_DOWN:
                player.speedy = 5
                player.speedx = 0
