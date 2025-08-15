import pygame
from entities import Portal, Player, update_portal_teleport, draw_player_with_ghost
import math

# Game Setup
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()


 # Create the Portals
portal_a = Portal(200, 300, 0, color=(0, 0, 255))      # Blue
portal_b = Portal(600, 300, 180, color=(255, 140, 0))  # Orange
portal_a.linked_portal = portal_b
portal_b.linked_portal = portal_a

# Placing the Player
player = Player(100, 300)

# Game Loop
running = True
while running:
    dt = clock.tick(60) / 1000  # Delta time in seconds

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                player.shoot_portal(portal_a)
            if event.key == pygame.K_e:
                player.shoot_portal(portal_b)

    player.handle_input(dt)

    # New portal teleport system
    update_portal_teleport(player, portal_a, portal_b)
    # Drawing
    screen.fill((255, 255, 255))
    portal_a.draw(screen)
    portal_b.draw(screen)
    draw_player_with_ghost(player, screen)
    pygame.display.flip()

pygame.quit()
