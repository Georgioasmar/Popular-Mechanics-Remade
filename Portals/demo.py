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


# Platform class
class Platform:
    def __init__(self, x, y, width, height, x_min, x_max, speed):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.x_min = x_min
        self.x_max = x_max
        self.speed = speed
        self.direction = 1

    def update(self, dt):
        self.x += self.direction * self.speed * dt
        if self.x <= self.x_min:
            self.x = self.x_min
            self.direction = 1
        elif self.x >= self.x_max:
            self.x = self.x_max
            self.direction = -1

    def get_rect(self):
        return pygame.Rect(int(self.x), self.y, self.width, self.height)

    def get_center(self):
        return (self.x + self.width // 2, self.y + self.height // 2)

# Create platform object
platform = Platform(x=50, y=50, width=120, height=80, x_min=50, x_max=WIDTH-120-50, speed=120)

# Game Loop
running = True
while running:
    dt = clock.tick(60) / 1000  # Delta time in seconds

    # Update platform position
    platform.update(dt)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            platform_rect = platform.get_rect()
            if event.key == pygame.K_q:
                player.shoot_portal(portal_a, platform_rect=platform_rect, platform_ref=platform)
            if event.key == pygame.K_e:
                player.shoot_portal(portal_b, platform_rect=platform_rect, platform_ref=platform)

    player.handle_input(dt)

    # New portal teleport system
    update_portal_teleport(player, portal_a, portal_b)

    # Update portals to follow platform if assigned
    for portal in [portal_a, portal_b]:
        if portal.platform is platform:
            # Center portal on platform
            center_x, center_y = platform.get_center()
            portal.pos.x = center_x
            portal.pos.y = center_y
            portal.rect.center = (int(center_x), int(center_y))
    # Drawing
    screen.fill((255, 255, 255))
    # Draw moving platform
    pygame.draw.rect(screen, (120, 120, 120), platform.get_rect())
    portal_a.draw(screen)
    portal_b.draw(screen)
    draw_player_with_ghost(player, screen)
    pygame.display.flip()

pygame.quit()
