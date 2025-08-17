import pygame
import math

class Portal:
    def __init__(self, x, y, rotation, color=(0, 0, 255)):
        self.pos = pygame.Vector2(x, y)
        self.rotation = rotation  # degrees
        self.linked_portal = None
        # Ellipse parameters: width=40, height=100
        self.width = 40
        self.height = 100
        self.rect = pygame.Rect(x - self.width//2, y - self.height//2, self.width, self.height)
        self.color = color
        self.platform = None  # If not None, portal follows platform

    def draw(self, screen):
        # Draw oval portal with its color
        pygame.draw.ellipse(screen, self.color, self.rect, 3)
    
    def point_inside_ellipse(self, point):
        # Check if a point is inside the elliptical portal
        # Ellipse equation: (x-cx)²/a² + (y-cy)²/b² <= 1
        # where (cx,cy) is center, a is half-width, b is half-height
        dx = point.x - self.pos.x
        dy = point.y - self.pos.y
        a = self.width / 2
        b = self.height / 2
        return (dx*dx)/(a*a) + (dy*dy)/(b*b) <= 1.0

# Player class needs prev_pos to track last frame position
class Player:

    def shoot_portal(self, portal, shoot_distance=150, platform_rect=None, platform_ref=None):
        """
        Shoot the given portal in the last direction the player was walking.
        If the portal spawns on the platform, assign the platform to the portal.
        """
        direction = self.last_direction
        if direction.length_squared() == 0:
            direction = pygame.Vector2(1, 0)  # Default right
        portal_pos = self.pos + direction * shoot_distance
        portal_angle = math.degrees(math.atan2(direction.y, direction.x))
        portal.pos = portal_pos
        portal.rotation = portal_angle
        portal.rect.center = (int(portal_pos.x), int(portal_pos.y))
        # Platform assignment logic (forgiving: any overlap)
        if platform_rect and portal.rect.colliderect(platform_rect):
            portal.platform = platform_ref
        else:
            portal.platform = None

        
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        self.prev_pos = pygame.Vector2(x, y)
        self.vel = pygame.Vector2(0, 0)
        self.speed = 200
        self.radius = 10
        self.current_portal = None    # Portal player is currently inside
        self.can_teleport = True      # Whether player can teleport now
        self.last_direction = pygame.Vector2(1, 0)  # Default facing right
        # Load player sprite
        self.sprite = pygame.image.load('Portals/Sprites/player.png').convert_alpha()

        # Scale the sprite to a smaller size, e.g., 32x32 pixels
        new_size = (15, 40)  # width, height in pixels
        self.sprite = pygame.transform.smoothscale(self.sprite, new_size)

        self.sprite_rect = self.sprite.get_rect(center=(int(x), int(y)))


    def handle_input(self, dt):
        keys = pygame.key.get_pressed()
        accel = pygame.Vector2(0, 0)
        if keys[pygame.K_w]: accel.y -= 1
        if keys[pygame.K_s]: accel.y += 1
        if keys[pygame.K_a]: accel.x -= 1
        if keys[pygame.K_d]: accel.x += 1

        if accel.length_squared() > 0:
            self.last_direction = accel.normalize()
            accel = accel.normalize() * self.speed
        self.vel = accel

        # Save previous position before moving
        self.prev_pos = self.pos.copy()
        self.pos += self.vel * dt

    def draw(self, screen):
        # Update sprite rect center to current position
        self.sprite_rect.center = (int(self.pos.x), int(self.pos.y))
        screen.blit(self.sprite, self.sprite_rect)


def teleport(player, from_portal):
    to_portal = from_portal.linked_portal
    if to_portal is None:
        return

    relative_pos = player.pos - from_portal.pos
    delta_angle = math.radians(to_portal.rotation - from_portal.rotation + 180)

    rotated_pos = pygame.Vector2(
        relative_pos.x * math.cos(delta_angle) - relative_pos.y * math.sin(delta_angle),
        relative_pos.x * math.sin(delta_angle) + relative_pos.y * math.cos(delta_angle)
    )
    player.pos = to_portal.pos + rotated_pos

    vx, vy = player.vel
    player.vel = pygame.Vector2(
        vx * math.cos(delta_angle) - vy * math.sin(delta_angle),
        vx * math.sin(delta_angle) + vy * math.cos(delta_angle)
    )



def update_portal_teleport(player, portal_a, portal_b):
    # Check if player is inside either portal using elliptical collision
    inside_a = portal_a.point_inside_ellipse(player.pos)
    inside_b = portal_b.point_inside_ellipse(player.pos)

    # Determine if player entered a portal
    if inside_a:
        if player.current_portal != portal_a and player.can_teleport:
            teleport(player, portal_a)
            player.current_portal = portal_a
            player.can_teleport = False
    elif inside_b:
        if player.current_portal != portal_b and player.can_teleport:
            teleport(player, portal_b)
            player.current_portal = portal_b
            player.can_teleport = False
    else:
        # Player is outside both portals
        player.current_portal = None
        # Check distance from both portals to re-enable teleport
        dist_a = player.pos.distance_to(portal_a.pos)
        dist_b = player.pos.distance_to(portal_b.pos)
        min_exit_dist = 80  # Reduced since ellipse is more precise

        if dist_a > min_exit_dist and dist_b > min_exit_dist:
            player.can_teleport = True

def draw_player_with_ghost(player, screen):
    # Only draw the real player
    player.draw(screen)
