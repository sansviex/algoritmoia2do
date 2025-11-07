import pygame
import random
import math
from enum import Enum
from collections import deque
import numpy as np

# Inicialización de Pygame
pygame.init()

# Constantes
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700
GRID_SIZE = 20
CELL_SIZE = WINDOW_WIDTH // (GRID_SIZE * 2)
INFO_PANEL_WIDTH = 300

# Colores
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
BROWN = (139, 69, 19)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PINK = (255, 192, 203)

class EstadoMental(Enum):
    EXPLORANDO = "Explorando"
    CAZANDO = "Cazando"
    COMIENDO = "Comiendo"
    DESCANSANDO = "Descansando"
    HUYENDO = "Huyendo"
    BUSCANDO_REFUGIO = "Buscando refugio"
    COMUNICANDO = "Comunicándose"

class TipoObjeto(Enum):
    COMIDA = "Comida"
    AGUA = "Agua"
    REFUGIO = "Refugio"
    JUGUETE = "Juguete"
    HUMANO = "Humano"
    DEPREDADOR = "Depredador"
    PRESA = "Presa"
    OBSTACULO = "Obstáculo"

class ObjetoEntorno:
    def __init__(self, x, y, tipo, valor_recurso=10):
        self.x = x
        self.y = y
        self.tipo = tipo
        self.valor_recurso = valor_recurso
        self.activo = True
        
    def dibujar(self, screen, offset_x):
        if not self.activo:
            return
        x_pos = offset_x + self.x * CELL_SIZE
        y_pos = self.y * CELL_SIZE
        colors = {
            TipoObjeto.COMIDA: GREEN,
            TipoObjeto.AGUA: BLUE,
            TipoObjeto.REFUGIO: BROWN,
            TipoObjeto.JUGUETE: YELLOW,
            TipoObjeto.HUMANO: PINK,
            TipoObjeto.DEPREDADOR: RED,
            TipoObjeto.PRESA: ORANGE,
            TipoObjeto.OBSTACULO: GRAY
        }
        color = colors.get(self.tipo, WHITE)
        pygame.draw.rect(screen, color, (x_pos, y_pos, CELL_SIZE-2, CELL_SIZE-2))
        font = pygame.font.Font(None, 20)
        symbols = {
            TipoObjeto.COMIDA: "F",
            TipoObjeto.AGUA: "W",
            TipoObjeto.REFUGIO: "H",
            TipoObjeto.JUGUETE: "T",
            TipoObjeto.HUMANO: "P",
            TipoObjeto.DEPREDADOR: "D",
            TipoObjeto.PRESA: "M",
            TipoObjeto.OBSTACULO: "X"
        }
        text = font.render(symbols.get(self.tipo, "?"), True, BLACK)
        screen.blit(text, (x_pos + 5, y_pos + 5))

class AgenteGato:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.historia_posiciones = deque(maxlen=50)
        self.energia = 100
        self.hambre = 50
        self.sed = 50
        self.estres = 20
        self.comodidad = 70
        self.supervivencia = 100
        self.estado = EstadoMental.EXPLORANDO
        self.memoria = {}
        self.objetivo_actual = None
        self.tiempo_en_estado = 0
        self.rango_vision = 5
        self.rango_olfato = 3
        self.rango_auditivo = 7
        self.velocidad = 1
        self.puede_trepar = True
        self.maullido_cooldown = 0
        self.mapa_conocido = {}
        self.objetos_percibidos = []
    
    def actualizar_necesidades(self):
        self.hambre = min(100, self.hambre + 0.5)
        self.sed = min(100, self.sed + 0.7)
        if self.estado == EstadoMental.HUYENDO:
            self.energia = max(0, self.energia - 0.5)
        elif self.estado == EstadoMental.CAZANDO:
            self.energia = max(0, self.energia - 0.3)
        elif self.estado == EstadoMental.EXPLORANDO:
            self.energia = max(0, self.energia - 0.2)
        elif self.estado == EstadoMental.DESCANSANDO:
            self.energia = min(100, self.energia + 0.2)
        else:
            self.energia = max(0, self.energia - 0.2)
        if self.estado == EstadoMental.EXPLORANDO:
            self.estres = max(0, self.estres - 0.2)
        self.supervivencia = (self.energia + (100 - self.hambre) + (100 - self.sed) + 
                              self.comodidad + (100 - self.estres)) / 5

class SimulacionGato:
    def __init__(self):
        self.screen = pygame.display.set_mode((WINDOW_WIDTH + INFO_PANEL_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Simulación IA: Agente Gato Doméstico")
        self.clock = pygame.time.Clock()
        self.gato = AgenteGato(GRID_SIZE//2, GRID_SIZE//2)
        self.running = True
    
    def ejecutar(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            self.gato.actualizar_necesidades()
            self.screen.fill(BLACK)
            pygame.display.flip()
            self.clock.tick(10)

if __name__ == "__main__":
    simulacion = SimulacionGato()
    simulacion.ejecutar()
    pygame.quit()
