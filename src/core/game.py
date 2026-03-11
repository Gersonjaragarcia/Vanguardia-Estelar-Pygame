import pygame  # Asegúrate de que esta línea esté aquí
import sys
import random 
from .settings import *
from src.entities.player import Player
from src.entities.enemy import Enemy

class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init() # Inicializamo el audio
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        
        # Estados del juego
        self.running = True
        self.playing = False
        self.level = 1
        self.score = 0 
        
        self.stars = []
        for i in range(NUM_STARS):
            x = random.randrange(0, SCREEN_WIDTH)
            y = random.randrange(0, SCREEN_HEIGHT)
            vel = random.randrange(1, 5) # Estrellas rápidas y lentas (Parallax)
            self.stars.append([x, y, vel])
        
        # Grupos de Sprites
        self.all_sprites = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.bullets = pygame.sprite.Group()
        
        # --- CARGAR SONIDOS ---
        self.snd_laser = pygame.mixer.Sound("assets/sounds/laser.ogg")
        self.snd_explosion = pygame.mixer.Sound("assets/sounds/Explosion_2.mp3")
        
        # --- CARGAR Y REPRODUCIR MÚSICA ---
        pygame.mixer.music.load("assets/sounds/Sonido_de_Fondo.mp3")
        pygame.mixer.music.set_volume(0.1) # Volumen suave
        pygame.mixer.music.play(-1)        # El -1 hace que se repita siempre

    def mostrar_menu_inicio(self):
        """Pantalla de bienvenida antes de empezar el Nivel 1"""
        self.screen.fill(BLACK)
        fuente_titulo = pygame.font.SysFont("Arial", 60, bold=True)
        fuente_sub = pygame.font.SysFont("Arial", 30)

        texto_titulo = fuente_titulo.render("VANGUARDIA ESTELAR", True, CYAN)
        texto_instrucciones = fuente_sub.render("Presiona ENTER para Iniciar Misión", True, WHITE)
        
        self.screen.blit(texto_titulo, (SCREEN_WIDTH//2 - 300, SCREEN_HEIGHT//2 - 100))
        self.screen.blit(texto_instrucciones, (SCREEN_WIDTH//2 - 220, SCREEN_HEIGHT//2 + 20))
        
        pygame.display.flip()
        self.esperar_tecla_inicio()

    def esperar_tecla_inicio(self):
        esperando = True
        while esperando:
            self.clock.tick(FPS)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        esperando = False
                        self.playing = True
                        self.cargar_nivel()

    def cargar_nivel(self):
        """Configura el nivel actual, evoluciona la nave y crea la flota enemiga"""
        print(f"Iniciando Nivel {self.level}...")
        
        self.all_sprites.empty()
        self.enemies.empty()
        self.bullets.empty()
        
        self.player = Player(ship_index=self.level - 1)
        self.all_sprites.add(self.player)

        num_enemigos = LEVELS[self.level]["enemigos"]
        for i in range(num_enemigos):
            enemigo = Enemy(self.level)
            self.all_sprites.add(enemigo)
            self.enemies.add(enemigo)

    def run(self):
        """Bucle principal"""
        self.mostrar_menu_inicio()
        
        while self.running:
            self.clock.tick(FPS)
            self.eventos()
            
            if self.playing:
                self.update() # <--- Ahora sí encontrará este método
                self.draw()

    def eventos(self):
        """Maneja los eventos de teclado"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if self.playing:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        nuevo_laser = self.player.shoot()
                        self.all_sprites.add(nuevo_laser)
                        self.bullets.add(nuevo_laser)
                        self.snd_laser.play()
                    
                    if event.key == pygame.K_n:
                        if self.level < MAX_LEVEL:
                            self.level += 1
                            self.cargar_nivel()

    # --- MÉTODO UPDATE CORREGIDO (Alineado con eventos) ---
    def update(self):
        self.actualizar_estrellas()
        """Actualiza posiciones y detecta colisiones"""
        if not self.playing:
            return

        self.all_sprites.update()
    
        # 1. COLISIÓN: LÁSER VS ENEMIGOS
        colisiones = pygame.sprite.groupcollide(self.enemies, self.bullets, True, True)
    
        for choque in colisiones:
            self.score += PUNTOS_POR_ENEMIGO
            self.snd_explosion.play()
            print(f"¡Objetivo destruido! Score: {self.score}")

        # --- REVISIÓN DE NIVEL ---
        if len(self.enemies) == 0:
            if self.level < MAX_LEVEL:
                self.level += 1
                self.cargar_nivel()
            else:
                self.mostrar_pantalla_final("¡VICTORIA GALÁCTICA!", GOLD)
                self.playing = False

        # 2. COLISIÓN: JUGADOR VS ENEMIGOS
        choques_con_nave = pygame.sprite.spritecollide(self.player, self.enemies, True)
        for golpe in choques_con_nave:
            self.player.health -= ENEMY_DAMAGE
            if self.player.health <= 0:
                self.mostrar_pantalla_final("MISIÓN FALLIDA - GAME OVER", RED)
                self.playing = False



    def draw(self):
        """Dibuja el universo en la pantalla"""
        color_fondo = LEVELS[self.level]["color_ambiente"]
        self.screen.fill(color_fondo)
        
        # --- DIBUJAR ESTRELLAS ---
        for star in self.stars:
            # Dibujamos círculos pequeños (píxeles)
            pygame.draw.circle(self.screen, STAR_COLOR, (star[0], star[1]), 1)
        
        self.all_sprites.draw(self.screen)
        
        # SCORE
        fuente_score = pygame.font.SysFont("Arial", 25, bold=True)
        score_txt = fuente_score.render(f"SCORE: {self.score:06d}", True, GOLD)
        self.screen.blit(score_txt, (SCREEN_WIDTH - 200, 10))
        
        # NIVEL
        fuente_hud = pygame.font.SysFont("Arial", 20, bold=True)
        info = f"NIVEL: {self.level} | ENEMIGOS: {len(self.enemies)}"
        nivel_txt = fuente_hud.render(info, True, WHITE)
        self.screen.blit(nivel_txt, (10, 10))
        
    def mostrar_pantalla_final(self, mensaje, color):
        """Muestra el resultado final sobre el juego"""
        fuente = pygame.font.SysFont("Arial", 50, bold=True)
        texto = fuente.render(mensaje, True, color)
        rect = texto.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        
        # Dibujamos un fondo semi-transparente para el texto
        self.screen.blit(texto, rect)
        pygame.display.flip()
        
        # Pausa de 3 segundos para que el jugador vea su score final
        pygame.time.delay(3000)
        self.running = False
        
    def actualizar_estrellas(self):
        """Mueve las estrellas hacia abajo para crear efecto de velocidad"""
        for star in self.stars:
            star[1] += star[2] # Aumentamos Y según su velocidad
            
            # Si la estrella sale por abajo, vuelve arriba en una X aleatoria
            if star[1] > SCREEN_HEIGHT:
                star[1] = random.randrange(-20, -5)
                star[0] = random.randrange(0, SCREEN_WIDTH)


        
        pygame.display.flip()

if __name__ == "__main__":
    game = Game()
    game.run()


        # Añade UP y DOWN si quieres movimiento total
