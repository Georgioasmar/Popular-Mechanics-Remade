
# Portal Mechanics Demo
## Overview

This project explores portal mechanics in games:

- Bidirectional teleportation
- Portals on moving platforms
- Finite state machine-style puzzles

**Watch the explanation video:**  
[![Watch the demo](https://img.youtube.com/vi/UpcC1tcNduc/maxresdefault.jpg)](https://www.youtube.com/watch?v=UpcC1tcNduc)

---

## Portal Class

Portals store the following properties (amongst many) their position, rotation, linked portal and optional platform reference.

```python
self.pos = pygame.Vector2(x, y)
self.rotation = rotation    # degrees
self.linked_portal = None   # portal reference
self.platform = None        # platform reference
````

---

## Player Portal Shooting

Shoot a portal in the direction the player faces, if the portal collides with a platform, link it

```python
portal.pos = player.pos + player.last_direction * 150

if platform_rect and portal.rect.colliderect(platform_rect):
    portal.platform = platform
else:
            portal.platform = None
```

---

## Teleportation Logic

Move the player to the linked portal, adjusting position and velocity:

```python
player.pos = to_portal.pos + rotated_pos
player.vel = player.vel.rotate(delta_angle)
```

---

## Portals on Moving Platforms

Update portal coordinates dynamically with the platform:

```python
if portal.platform == 'platform':
    portal.pos.x = platform_x + portal.offset 
    # portal.offset = Width/2 for siplicity
```

---

## Finite State Machine Example

Multiple identical rooms simulate states:

* Correct door → move forward
* Wrong door → back to start

---

## Getting Started

```bash
git clone https://github.com/YOUR_USERNAME/portal-demo.git
pip install pygame
python demo.py
```

---

## Project Structure

```
portal-demo/
├─ demo.py
├─ entities.py
└─ README.md
```

