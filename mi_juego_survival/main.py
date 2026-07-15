import pygame
import sys
import math

# 1. Inicializar el motor del juego
pygame.init()

# 2. Configurar la ventana
ANCHO = 800
ALTO = 600
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Mi Superviviente")

# Colores (R, G, B)
FONDO_VERDE = (34, 139, 34)
JUGADOR_AZUL = (0, 0, 255)
ENEMIGO_ROJO = (255, 0, 0)

# Coordenadas del jugador
jugador_x = ANCHO // 2
jugador_y = ALTO // 2
tamano_jugador = 20
velocidad_jugador = 5

#variable para el enemigo
enemigo_x = 50
enemigo_y = 50
tamano_enemigo = 20
velocidad_enemigo = 2

# Reloj para controlar los cuadros por segundo (FPS)
reloj = pygame.time.Clock()

# 3. El Bucle Principal (Game Loop)
jugando = True
while jugando:
    # A. Revisar eventos (como cerrar la ventana)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            jugando = False

    # B. Lógica del juego (movimiento básico para probar)
    teclas = pygame.key.get_pressed()
    if teclas[pygame.K_a] or teclas[pygame.K_LEFT]:
        jugador_x -= 5
    if teclas[pygame.K_d] or teclas[pygame.K_RIGHT]:
        jugador_x += 5
    if teclas[pygame.K_w] or teclas[pygame.K_UP]:
        jugador_y -= 5
    if teclas[pygame.K_s] or teclas[pygame.K_DOWN]:
        jugador_y += 5

# --- NUEVA LÓGICA DEL ENEMIGO (PERSECUCIÓN) ---

    # 1. Calcular la diferencia de posición
    dx = jugador_x - enemigo_x
    dy = jugador_y - enemigo_y

    # 2. Calcular la distancia real (Pitágoras)
    distancia = math.sqrt(dx**2 + dy**2)
    
    # 3. Mover al enemigo si no está "encima" del jugador
    # Usamos un pequeño margen (5 píxeles) para evitar que "tiemble" al llegar
    if distancia > 5:
        # Normalizar y aplicar velocidad
        enemigo_x += (dx / distancia) * velocidad_enemigo
        enemigo_y += (dy / distancia) * velocidad_enemigo

# --- NUEVA LÓGICA: DETECCIÓN DE COLISIONES ---
    # 1. Creamos las Hitboxes (Cajas lógicas de Pygame)
    caja_jugador = pygame.Rect(jugador_x, jugador_y, tamano_jugador, tamano_jugador)
    caja_enemigo = pygame.Rect(int(enemigo_x), int(enemigo_y), tamano_enemigo, tamano_enemigo)

    
        # 2. Comprobamos si las cajas se superponen
    if caja_jugador.colliderect(caja_enemigo):
        # A. Pintar toda la pantalla de rojo oscuro
        pantalla.fill((150, 0, 0)) 
        
        # B. Preparar la fuente y el texto
        fuente = pygame.font.SysFont("Arial", 60, bold=True)
        texto = fuente.render("¡GAME OVER!", True, (255, 255, 255)) # Texto blanco
        
        # C. Centrar el texto matemáticamente
        rectangulo_texto = texto.get_rect(center=(ANCHO // 2, ALTO // 2))
        pantalla.blit(texto, rectangulo_texto) # "Pegar" el texto en la pantalla
        
        # D. Actualizar la ventana para mostrar el mensaje
        pygame.display.flip()
        
        # E. Congelar el juego 3000 milisegundos (3 segundos)
        pygame.time.delay(3000)
        
        # F. Ahora sí, cerrar el juego

        jugando = False  # Esto rompe el bucle principal y cierra la ventana

    # C. Dibujar en la pantalla
    pantalla.fill(FONDO_VERDE) # Limpiar la pantalla con verde
    # Dibujar un cuadrado azul que representa al jugador
    pygame.draw.rect(pantalla, JUGADOR_AZUL, (jugador_x, jugador_y, tamano_jugador, tamano_jugador)) 
    # 4. Dibujar al Enemigo (Rojo) - ¡OJO con int()!
    pygame.draw.rect(pantalla, ENEMIGO_ROJO, (int(enemigo_x), int(enemigo_y), tamano_enemigo, tamano_enemigo))

    # Actualizar la pantalla completa
    pygame.display.flip()

    # Mantener el juego a 60 FPS
    reloj.tick(60)

# Salir limpiamente
pygame.quit()
sys.exit()