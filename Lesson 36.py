#Write a program where a player controls a sprite when two sprites collide , the game displaying a win message upon meeting a specific condition.
import pygame
import sys
import os
pygame.init()
WIDTH, HEIGHT = 600, 400
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
PLAYER_SPEED = 5
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Collision Win Game")
try:
    background = pygame.image.load('background.jpg')
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))
except pygame.error:
    print("Background image not found or could not be loaded. Using a red placeholder.")
    background = pygame.Surface((WIDTH, HEIGHT))
    background.fill(RED)  
player_surface = pygame.Surface((50, 50), pygame.SRCALPHA)
pygame.draw.circle(player_surface, BLUE, (25, 25), 25)
target_surface = pygame.Surface((50, 50), pygame.SRCALPHA)
pygame.draw.rect(target_surface, RED, (0, 0, 50, 50))
pygame.draw.rect(target_surface, WHITE, (0, 0, 50, 50), 2) 
player_rect = player_surface.get_rect(topleft=(100, 100))
target_rect = target_surface.get_rect(topleft=(500, 300))  
font = pygame.font.Font(None, 74)
win_text = font.render("WIN!", True, WHITE)
won = False
clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    keys = pygame.key.get_pressed()
    if not won:
        if keys[pygame.K_LEFT]:
            player_rect.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            player_rect.x += PLAYER_SPEED
        if keys[pygame.K_UP]:
            player_rect.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN]:
            player_rect.y += PLAYER_SPEED
        player_rect.x = max(0, min(WIDTH - player_rect.width, player_rect.x))
        player_rect.y = max(0, min(HEIGHT - player_rect.height, player_rect.y))
        if player_rect.colliderect(target_rect):
            won = True
    screen.blit(background, (0, 0))  
    screen.blit(player_surface, player_rect)
    screen.blit(target_surface, target_rect)
    if won:
        text_rect = win_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        screen.blit(win_text, text_rect)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()
sys.exit()
