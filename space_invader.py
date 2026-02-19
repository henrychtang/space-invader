import pygame
import random
import sys

pygame.init()

# Classic arcade resolution (scaled up)
SCALE = 4
SCREEN_WIDTH = 224 * SCALE
SCREEN_HEIGHT = 256 * SCALE
FPS = 60

# Classic Space Invaders colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("SPACE INVADERS")
clock = pygame.time.Clock()

font = pygame.font.Font(None, 32)
large_font = pygame.font.Font(None, 64)

# Classic Space Invaders pixel art (11x8 pixels each)
# 1 = pixel, 0 = empty
INVADER_SPRITES = {
    'squid': [
        [0,0,0,0,0,1,0,0,0,0,0],
        [0,0,0,0,1,1,1,0,0,0,0],
        [0,0,0,1,1,1,1,1,0,0,0],
        [0,0,1,1,0,1,0,1,1,0,0],
        [0,0,1,1,1,1,1,1,1,0,0],
        [0,0,0,0,1,0,1,0,0,0,0],
        [0,0,0,1,0,0,0,1,0,0,0],
        [0,0,1,0,0,0,0,0,1,0,0],
    ],
    'squid_alt': [
        [0,0,0,0,0,1,0,0,0,0,0],
        [0,0,0,0,1,1,1,0,0,0,0],
        [0,0,0,1,1,1,1,1,0,0,0],
        [0,0,1,1,0,1,0,1,1,0,0],
        [0,0,1,1,1,1,1,1,1,0,0],
        [0,0,0,1,0,1,0,1,0,0,0],
        [0,0,1,0,0,0,0,0,1,0,0],
        [0,0,0,0,0,0,0,0,0,0,0],
    ],
    'crab': [
        [0,0,1,0,0,0,0,0,1,0,0],
        [0,0,0,1,0,0,0,1,0,0,0],
        [0,0,1,1,1,1,1,1,1,0,0],
        [0,1,1,0,1,1,1,0,1,1,0],
        [1,1,1,1,1,1,1,1,1,1,1],
        [1,0,1,1,1,1,1,1,1,0,1],
        [1,0,1,0,0,0,0,0,1,0,1],
        [0,0,0,1,1,0,1,1,0,0,0],
    ],
    'crab_alt': [
        [0,0,1,0,0,0,0,0,1,0,0],
        [1,0,0,1,0,0,0,1,0,0,1],
        [1,0,1,1,1,1,1,1,1,0,1],
        [1,1,1,0,1,1,1,0,1,1,1],
        [1,1,1,1,1,1,1,1,1,1,1],
        [0,1,1,1,1,1,1,1,1,1,0],
        [0,0,1,0,0,0,0,0,1,0,0],
        [0,1,0,0,0,0,0,0,0,1,0],
    ],
    'octopus': [
        [0,0,0,0,1,1,1,1,0,0,0,0],
        [0,1,1,1,1,1,1,1,1,1,1,0],
        [1,1,1,1,1,1,1,1,1,1,1,1],
        [1,1,1,0,0,1,1,0,0,1,1,1],
        [1,1,1,1,1,1,1,1,1,1,1,1],
        [0,0,0,1,1,0,0,1,1,0,0,0],
        [0,0,1,1,0,1,1,0,1,1,0,0],
        [1,1,0,0,0,0,0,0,0,0,1,1],
    ],
    'octopus_alt': [
        [0,0,0,0,1,1,1,1,0,0,0,0],
        [0,1,1,1,1,1,1,1,1,1,1,0],
        [1,1,1,1,1,1,1,1,1,1,1,1],
        [1,1,1,0,0,1,1,0,0,1,1,1],
        [1,1,1,1,1,1,1,1,1,1,1,1],
        [0,0,1,1,1,0,0,1,1,1,0,0],
        [0,1,1,0,0,1,1,0,0,1,1,0],
        [0,0,1,1,0,0,0,0,1,1,0,0],
    ],
    'player': [
        [0,0,0,0,0,0,0,1,0,0,0,0,0,0,0],
        [0,0,0,0,0,0,1,1,1,0,0,0,0,0,0],
        [0,0,0,0,0,0,1,1,1,0,0,0,0,0,0],
        [0,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
        [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
        [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    ],
}

class Sprite:
    def __init__(self, sprite_data, x, y, pixel_size=SCALE, color=WHITE):
        self.x = x
        self.y = y
        self.sprite_data = sprite_data
        self.pixel_size = pixel_size
        self.color = color
        self.width = len(sprite_data[0]) * pixel_size
        self.height = len(sprite_data) * pixel_size
    
    def draw(self, offset_x=0, offset_y=0):
        draw_x = self.x + offset_x
        draw_y = self.y + offset_y
        
        for row_idx, row in enumerate(self.sprite_data):
            for col_idx, pixel in enumerate(row):
                if pixel:
                    x = draw_x + col_idx * self.pixel_size
                    y = draw_y + row_idx * self.pixel_size
                    pygame.draw.rect(screen, self.color, 
                                   (x, y, self.pixel_size - 1, self.pixel_size - 1))
    
    def get_rect(self):
        return pygame.Rect(self.x + 4, self.y + 4, self.width - 8, self.height - 8)

class Player:
    def __init__(self):
        self.width = len(INVADER_SPRITES['player'][0]) * SCALE
        self.height = len(INVADER_SPRITES['player']) * SCALE
        self.x = SCREEN_WIDTH // 2 - self.width // 2
        self.y = SCREEN_HEIGHT - 50
        self.speed = SCALE // 2
        self.lives = 3
        self.flash_time = 0
    
    def move(self, direction):
        self.x += direction * self.speed
        self.x = max(10, min(SCREEN_WIDTH - self.width - 10, self.x))
    
    def hit(self):
        self.flash_time = 30
    
    def draw(self, frame):
        if self.flash_time > 0:
            self.flash_time -= 1
            if self.flash_time % 4 < 2:
                return
        
        sprite = Sprite(INVADER_SPRITES['player'], self.x, self.y, SCALE, GREEN)
        sprite.draw()
    
    def get_rect(self):
        return pygame.Rect(self.x + 10, self.y + 4, self.width - 20, self.height - 8)

class Bullet:
    def __init__(self, x, y, speed, color):
        self.x = x
        self.y = y
        self.speed = speed
        self.color = color
        self.width = 2 * SCALE
        self.height = 6 * SCALE
        self.active = True
    
    def update(self):
        self.y += self.speed
        if self.y < 0 or self.y > SCREEN_HEIGHT:
            self.active = False
    
    def draw(self):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

class Enemy:
    def __init__(self, x, y, row, col):
        self.x = x
        self.y = y
        self.row = row
        self.col = col
        self.pixel_size = SCALE
        
        # Enemy types by row (from top)
        if row == 0:
            self.type = 'squid'
            self.color = WHITE
            self.points = 30
        elif row in [1, 2]:
            self.type = 'crab'
            self.color = WHITE
            self.points = 20
        else:
            self.type = 'octopus'
            self.color = WHITE
            self.points = 10
        
        self.alive = True
        self.width = 12 * SCALE  # max sprite width
        self.height = 8 * SCALE
    
    def draw(self, frame):
        if not self.alive:
            return
        
        # Use alternating frames for animation
        sprite_key = self.type if frame == 0 else self.type + '_alt'
        if sprite_key not in INVADER_SPRITES:
            sprite_key = self.type
        
        sprite = Sprite(INVADER_SPRITES[sprite_key], self.x, self.y, SCALE, self.color)
        sprite.draw()
    
    def get_rect(self):
        return pygame.Rect(self.x + 4, self.y + 4, self.width - 8, self.height - 8)

class Bunker:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 22 * SCALE
        self.height = 16 * SCALE
        self.blocks = []
        self.create_blocks()
    
    def create_blocks(self):
        block_size = SCALE
        pattern = [
            "XXXXXXXXXXXXXXXXXXXXXX",
            "XXXXXXXXXXXXXXXXXXXXXX",
            "XXXXXXXXXXXXXXXXXXXXXX",
            "XXXXXXXXXXXXXXXXXXXXXX",
            "XXXXXXXXXXXXXXXXXXXXXX",
            "XXXXXXXXXXXXXXXXXXXXXX",
            "XXXXXXXXXXXXXXXXXXXXXX",
            "XXXXXXXXXXXXXXXXXXXXXX",
            "XXX              XXX",
            "XX                XX",
            "X                  X",
            "                    ",
            "                    ",
            "                    ",
            "                    ",
            "                    ",
        ]
        
        for row_idx, row in enumerate(pattern):
            for col_idx, char in enumerate(row):
                if char == 'X':
                    self.blocks.append({
                        'x': self.x + col_idx * block_size,
                        'y': self.y + row_idx * block_size,
                        'alive': True
                    })
    
    def draw(self):
        block_size = SCALE - 1
        for block in self.blocks:
            if block['alive']:
                pygame.draw.rect(screen, GREEN, 
                               (block['x'], block['y'], block_size, block_size))
    
    def check_hit(self, rect):
        for block in self.blocks:
            if block['alive']:
                block_rect = pygame.Rect(block['x'], block['y'], SCALE, SCALE)
                if block_rect.colliderect(rect):
                    block['alive'] = False
                    return True
        return False
    
    def is_destroyed(self):
        return all(not b['alive'] for b in self.blocks)

class Game:
    def __init__(self):
        self.reset()
    
    def reset(self):
        self.player = Player()
        self.bullets = []
        self.enemy_bullets = []
        self.enemies = []
        self.bunkers = []
        self.score = 0
        self.high_score = getattr(self, 'high_score', 0)
        self.game_over = False
        self.won = False
        self.level = 1
        
        self.enemy_direction = 1
        self.enemy_speed = SCALE * 0.25
        self.enemy_drop = 8 * SCALE
        
        self.animation_frame = 0
        self.animation_timer = 0
        
        self.create_bunkers()
        self.create_enemies()
    
    def create_bunkers(self):
        bunker_spacing = SCREEN_WIDTH // 5
        bunker_y = SCREEN_HEIGHT - 100
        for i in range(4):
            x = bunker_spacing * (i + 1) - 44
            self.bunkers.append(Bunker(x, bunker_y))
    
    def create_enemies(self):
        rows = 5
        cols = 11
        enemy_width = 12 * SCALE
        enemy_height = 8 * SCALE
        padding = 4 * SCALE
        
        total_width = cols * enemy_width + (cols - 1) * padding
        start_x = (SCREEN_WIDTH - total_width) // 2
        start_y = 60
        
        self.enemies = []
        for row in range(rows):
            for col in range(cols):
                x = start_x + col * (enemy_width + padding)
                y = start_y + row * (enemy_height + padding)
                self.enemies.append(Enemy(x, y, row, col))
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                if self.game_over and event.key == pygame.K_r:
                    self.reset()
                if not self.game_over and event.key == pygame.K_SPACE:
                    if len(self.bullets) < 1:  # Classic: only 1 bullet at a time
                        bullet_x = self.player.x + self.player.width // 2 - SCALE
                        self.bullets.append(Bullet(bullet_x, self.player.y, -4 * SCALE, WHITE))
        return True
    
    def update(self):
        if self.game_over:
            return
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            self.player.move(-1)
        if keys[pygame.K_RIGHT]:
            self.player.move(1)
        
        # Update bullets
        for bullet in self.bullets:
            bullet.update()
            for bunker in self.bunkers:
                if bunker.check_hit(bullet.get_rect()):
                    bullet.active = False
                    break
        self.bullets = [b for b in self.bullets if b.active]
        
        for bullet in self.enemy_bullets:
            bullet.update()
            for bunker in self.bunkers:
                if bunker.check_hit(bullet.get_rect()):
                    bullet.active = False
                    break
        self.enemy_bullets = [b for b in self.enemy_bullets if b.active]
        
        self.update_enemies()
        self.check_collisions()
        self.check_game_state()
        
        # Animate enemies
        self.animation_timer += 1
        if self.animation_timer >= 30:  # Switch frame every 30 ticks
            self.animation_timer = 0
            self.animation_frame = 1 - self.animation_frame
    
    def update_enemies(self):
        alive_enemies = [e for e in self.enemies if e.alive]
        if not alive_enemies:
            self.level_up()
            return
        
        move_down = False
        for enemy in alive_enemies:
            if (enemy.x <= 10 and self.enemy_direction < 0) or \
               (enemy.x + enemy.width >= SCREEN_WIDTH - 10 and self.enemy_direction > 0):
                move_down = True
                break
        
        if move_down:
            self.enemy_direction *= -1
            for enemy in alive_enemies:
                enemy.y += self.enemy_drop
        else:
            # Speed increases as fewer enemies remain
            speed = self.enemy_speed + (10 - min(10, len(alive_enemies) // 5)) * (SCALE * 0.05)
            for enemy in alive_enemies:
                enemy.x += self.enemy_direction * speed
        
        # Enemy shooting (classic rate)
        if alive_enemies and random.random() < 0.01:
            # Only bottom enemies shoot
            columns = {}
            for enemy in alive_enemies:
                if enemy.col not in columns or enemy.y > columns[enemy.col].y:
                    columns[enemy.col] = enemy
            
            if columns:
                shooter = random.choice(list(columns.values()))
                self.enemy_bullets.append(Bullet(
                    shooter.x + shooter.width // 2 - SCALE,
                    shooter.y + shooter.height,
                    2 * SCALE,
                    WHITE
                ))
    
    def level_up(self):
        self.level += 1
        self.enemy_speed += SCALE * 0.1
        self.score += 1000
        self.create_enemies()
        # Reset bunkers every few levels
        if self.level % 3 == 0:
            self.bunkers = []
            self.create_bunkers()
    
    def check_collisions(self):
        # Player bullets hitting enemies
        for bullet in self.bullets[:]:
            for enemy in self.enemies:
                if enemy.alive and bullet.active and bullet.get_rect().colliderect(enemy.get_rect()):
                    bullet.active = False
                    enemy.alive = False
                    self.score += enemy.points
                    break
        
        # Enemy bullets hitting player
        for bullet in self.enemy_bullets[:]:
            if bullet.active and bullet.get_rect().colliderect(self.player.get_rect()):
                bullet.active = False
                self.player.lives -= 1
                self.player.hit()
        
        # Enemies touching player
        for enemy in self.enemies:
            if enemy.alive and enemy.get_rect().colliderect(self.player.get_rect()):
                self.player.lives = 0
    
    def check_game_state(self):
        if self.player.lives <= 0:
            self.game_over = True
            self.won = False
            if self.score > self.high_score:
                self.high_score = self.score
        
        for enemy in self.enemies:
            if enemy.alive and enemy.y + enemy.height >= self.player.y:
                self.game_over = True
                self.won = False
                if self.score > self.high_score:
                    self.high_score = self.score
                break
    
    def draw(self, save_screenshot=False):
        # Classic black background
        screen.fill(BLACK)
        
        # Draw bunkers
        for bunker in self.bunkers:
            bunker.draw()
        
        # Draw enemies
        for enemy in self.enemies:
            enemy.draw(self.animation_frame)
        
        # Draw bullets
        for bullet in self.bullets:
            bullet.draw()
        for bullet in self.enemy_bullets:
            bullet.draw()
        
        # Draw player
        self.player.draw(self.animation_frame)
        
        # Draw bottom line (classic)
        pygame.draw.line(screen, GREEN, (0, SCREEN_HEIGHT - 10), (SCREEN_WIDTH, SCREEN_HEIGHT - 10), 2)
        
        # UI - Classic arcade style at top
        score_text = font.render(f"SCORE<1> {self.score:04d}", True, WHITE)
        screen.blit(score_text, (20, 10))
        
        high_text = font.render(f"HI-SCORE {self.high_score:04d}", True, WHITE)
        screen.blit(high_text, (SCREEN_WIDTH // 2 - 80, 10))
        
        # Lives at bottom left
        lives_text = font.render(f"{self.player.lives}", True, GREEN)
        screen.blit(lives_text, (40, SCREEN_HEIGHT - 40))
        
        # Draw small ship icon for lives
        if self.player.lives > 1:
            for i in range(self.player.lives - 1):
                lx = 80 + i * 40
                mini_sprite = Sprite(INVADER_SPRITES['player'], lx, SCREEN_HEIGHT - 42, SCALE - 1, GREEN)
                mini_sprite.draw()
        
        # Credit text
        credit_text = font.render("CREDIT 00", True, WHITE)
        screen.blit(credit_text, (SCREEN_WIDTH - 140, SCREEN_HEIGHT - 40))
        
        # Game Over
        if self.game_over:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
            overlay.set_alpha(200)
            overlay.fill(BLACK)
            screen.blit(overlay, (0, 0))
            
            if self.won:
                text = large_font.render("VICTORY", True, WHITE)
            else:
                text = large_font.render("GAME OVER", True, WHITE)
            
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40))
            screen.blit(text, text_rect)
            
            score_text = font.render(f"SCORE: {self.score:04d}", True, WHITE)
            score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))
            screen.blit(score_text, score_rect)
            
            restart_text = font.render("PRESS R TO RESTART", True, WHITE)
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 70))
            screen.blit(restart_text, restart_rect)
        
        # Save screenshot if requested
        if save_screenshot:
            pygame.image.save(screen, "screenshot.png")
        
        pygame.display.flip()
    
    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            clock.tick(FPS)
        pygame.quit()

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--screenshot":
        # Generate a screenshot without running the interactive game loop
        game = Game()
        # Play a few frames to get a better game state
        for _ in range(50):
            game.update()
            game.animation_timer += 1
            if game.animation_timer >= 30:
                game.animation_timer = 0
                game.animation_frame = 1 - game.animation_frame
        # Draw and save screenshot
        game.draw(save_screenshot=True)
        print("Screenshot saved to screenshot.png")
    else:
        game = Game()
        game.run()
