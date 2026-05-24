# Simple Game to Learn Binary
# Inspired by Divineko
import pygame
import random

# FIXED VALUES =================================
WIDTH = 900
HEIGHT = 600
GUIDEBOX = [64, 32, 16, 8, 4, 2, 1]
BOXW = 70

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Binary MiniGame")
clock = pygame.time.Clock()
hitbox_surface = pygame.Surface((HEIGHT, WIDTH), pygame.SRCALPHA)
bg_surface = pygame.Surface((HEIGHT, WIDTH), pygame.SRCALPHA)

# Fonts
binary_font = pygame.font.SysFont("Courier", 45, bold=True)
ui_font = pygame.font.SysFont("Arial", 28)

# Enemies =================================
# Originally the enemies were numbers and player need to type the binary version
# That idea was scrapt due to it being lengthy to type with the speed
# However this idea can be added for a different mode added in the game
class Enemy:
    def __init__(self, current_score):
        limit = 15 if current_score < 100 else 64 # Increases the difficulties, limits the max number showing up
        self.n = random.randint(1, limit)
        self.b = bin(self.n).replace("0b", "") # Removes the 0b
        self.x = 900 # Off frame spawn
        self.y = random.randint(50, 450)
        self.speed = random.uniform(1,2) # Speed

    def update(self):
        self.x -= self.speed

    def draw(self, screen, font):
        # BINARY string
        text_surface = font.render(self.b, True, ("#000000"))
        screen.blit(text_surface, (self.x, self.y))

# Player =================================
# A cat position on the left side, box for now
# Above HP: [=======] or percentage, but for now just number
# Maybe add some power-up to utelize in combat (Healkits, Slows-Enemies, Etc...)
class Player:
    def __init__(self):
        self.hp = 4 # Not final
        self.x = 20
        self.y = 400
        self.w = 60
        self.h = 80
        self.rect = pygame.Rect(self.x, self.y, self.w, self.h)

        self.damage_tick = 0
        self.hit = False

    def damage_state(self):
        self.hp -= 1
        self.hit = True
        self.damage_tick = 60 # immunity frame (about 1s)

    def update(self):
        if self.hit:
            self.damage_tick -= 1
            if self.damage_tick <=0:
                self.hit = False

    def draw(self):
        color = ("#000000")
        if self.hit:
            color = ("#FF0000")
        
        player_rect = pygame.Rect(self.x, self.y, self.w, self.h)
        pygame.draw.rect(screen, color, player_rect)

# Game Loop =================================
def main():
    enemies = []
    player = Player()
    player_input = ""
    score = 0
    spawn_timer = 0
    running = True

    while running:
        screen.fill(("#CDCDCD"))
        dt = clock.tick(60)

        # BG (let this draw first)
        # (Code i here)
       
        spawn_timer += dt
        if spawn_timer > 2500:
            enemies.append(Enemy(score))
            spawn_timer = 0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_BACKSPACE:
                    player_input = player_input[:-1]
                elif event.key == pygame.K_RETURN:
                    if player_input:
                        guess = int(player_input)
                        
                        initial_count = len(enemies)
                        for e in enemies[:]:
                            if e.n == guess:
                                enemies.remove(e)
                        
                        if len(enemies) < initial_count:
                            score += 10  
                        
                        player_input = "" # Removes previous input
                
                elif event.unicode.isdigit():
                    player_input += event.unicode

        player.update()

        # Guide Box
        start_x = (WIDTH // 2) - ((len(GUIDEBOX) * BOXW) // 2)
        # Draws the Box
        for i, p in enumerate(GUIDEBOX): # i for loop, p for 2^n
            rect = pygame.Rect(start_x + (i * BOXW), 10, BOXW, 50)
            pygame.draw.rect(screen, ("#323246"), rect, 2)
            
            ref_text = ui_font.render(str(p), True, ("#000000"))
            text_rect = ref_text.get_rect(center=rect.center)
            screen.blit(ref_text, text_rect)

        # Enemy updates
        for e in enemies:
            e.update()
            e.draw(screen, binary_font)
            if e.x < 110:
                player.damage_state()
                enemies.remove(e)
                
                # Check for Game Over
                if player.hp <= 0:
                    print(f"Final Score: {score}")
                    running = False

        # Player
        player.draw()
        # Hitbox
        pygame.draw.polygon(hitbox_surface, ("#FF00000F"), [(110, HEIGHT), (90, HEIGHT), (90, 0), (110, 0)])
        screen.blit(hitbox_surface,(0,0))

        # UI
        # Box Below
        pygame.draw.rect(screen, ("#323246"), (0, HEIGHT-80, WIDTH, 80))
        # Player input
        input_label = ui_font.render("Type Original Number:", True, ("#FFFFFF"))
        input_val = binary_font.render(player_input, True, ("#000000"))
        screen.blit(input_label, (20, HEIGHT - 70))
        screen.blit(input_val, (350, HEIGHT - 75))

        # Score & HP
        hp_surface = ui_font.render(f"Hp: {player.hp}", True, ("#a50000ff"))
        score_surface = ui_font.render(f"Score: {score}", True, ("#000000"))
        screen.blit(hp_surface, (23, HEIGHT - 240))
        screen.blit(score_surface, (WIDTH - 180, 20))

        pygame.display.flip()

    pygame.quit()

main()