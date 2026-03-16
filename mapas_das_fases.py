# Fase 1 - Mapa do Labirinto
# Importa as bibliotecas necessárias
import pygame
from funções import *

# Cores utilizadas
BLACK = (0, 0, 0)
YELLOW = (255, 215, 0)

class Mapa():
    def __init__(self, screen):
        self.barreiras = []
        self.screen = screen
        self.screen.fill(BLACK)
    
    def paredes(self, x, y, w, h):
        rect = pygame.Rect(x, y, w, h)
        pygame.draw.rect(self.screen, YELLOW, rect)
        self.barreiras.append(rect)

class Mapa1(Mapa):
    def __init__(self, screen):
        super().__init__(screen)
    def mapa_level1(self):
        # Construção do labirinto - Fase 1
        # Bordas do labirinto
        self.paredes(0, 0, 50, 800)     # Parede esquerda
        self.paredes(0, 0, 800, 50)     # Parede superior
        self.paredes(0, 750, 800, 50)   # Parede inferior
        self.paredes(750, 0, 50, 800)   # Parede direita
        # Labirinto interno
        self.paredes(100,100,50,250)
        self.paredes(50,450,100,150)
        self.paredes(100,100,150,250)
        self.paredes(250,300,50,500)
        self.paredes(300,600,200,150)
        self.paredes(400,0,300,200)
        self.paredes(400,200,50,250)
        self.paredes(400,400,200,50)
        self.paredes(550,400,50,300)
        self.paredes(700,250,50,550)
        self.paredes(350,150,50,50)
        self.paredes(650,700,50,50)

        return self.barreiras

class Mapa2(Mapa):
    def __init__(self, screen):
        super().__init__(screen)

    def mapa_level2(self):
        # Construção do labirinto - Fase 2
        # Bordas do labirinto
        self.paredes(0, 0, 50, 800)     # Parede esquerda
        self.paredes(0, 0, 800, 50)     # Parede superior
        self.paredes(0, 750, 800, 50)   # Parede inferior
        self.paredes(750, 0, 50, 800)   # Parede direita
        # Labirinto interno
        self.paredes(50,100,150,50)
        self.paredes(250,50,50,600)
        self.paredes(100,200,150,50)
        self.paredes(50,300,150,50)
        self.paredes(100,450,150,50)
        self.paredes(50,600,150,50)
        self.paredes(300,700,500,500)
        self.paredes(300,600,300,50)
        self.paredes(350,450,300,50)
        self.paredes(600,500,50,50)
        self.paredes(300,250,300,50)
        self.paredes(300,300,50,50)
        self.paredes(450,350,50,100)
        self.paredes(350,100,300,50)
        self.paredes(600,150,50,50)
        self.paredes(650,100,50,700)

        return self.barreiras

class Mapa3(Mapa):
    def __init__(self, screen):
        super().__init__(screen)

    def mapa_level3(self):
        # Bordas do labirinto
        self.paredes(0, 0, 50, 800)     # Parede esquerda
        self.paredes(0, 0, 800, 50)     # Parede superior
        self.paredes(0, 750, 800, 50)   # Parede inferior
        self.paredes(750, 0, 50, 800)   # Parede direita

        # Labirinto interno
        self.paredes(100, 600, 50, 150)      
        self.paredes(50, 500, 400, 50)      
        self.paredes(250, 200, 50, 500)     
        self.paredes(350, 600, 50, 300)      
        self.paredes(400, 600, 50, 500)     
        self.paredes(500, 600, 200, 100)      
        self.paredes(550, 400, 50, 200)    
        self.paredes(500, 300, 50, 150)  
        self.paredes(250, 300, 300, 50)    
        self.paredes(700, 500, 50, 50)    
        self.paredes(600, 400, 50, 250)      
        self.paredes(650, 400, 50, 50)    
        self.paredes(600, 300, 150, 50)     
        self.paredes(450, 50, 50, 200)       
        self.paredes(400, 200, 50, 50)      
        self.paredes(250, 50, 50, 100)     
        self.paredes(200, 250, 50, 50)
        self.paredes(50, 350, 50, 50)
        
        return self.barreiras