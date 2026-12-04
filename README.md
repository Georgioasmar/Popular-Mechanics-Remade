# Portal Mechanics Remake

A small Python/Pygame project exploring how portal-style movement can work in a 2D game. The demo focuses on linked portals, collision-aware placement, moving platforms, and preserving player movement through a portal transition.

**Watch the walkthrough:**

[![Watch the portal mechanics walkthrough](https://img.youtube.com/vi/UpcC1tcNduc/maxresdefault.jpg)](https://www.youtube.com/watch?v=UpcC1tcNduc)

## Mechanics explored

- Linked portal pairs with position and orientation
- Player teleportation between portals, including velocity rotation
- Portals attached to a moving platform and updated as it moves
- Simple collision checks for portal placement

The code is a focused mechanics demo, not a recreation of the full Portal game.

## Run the demo

Requires Python 3 and Pygame. Run the program from the `Portals` directory so its local module and sprite paths resolve correctly.

```bash
git clone https://github.com/Georgioasmar/Popular-Mechanics-Remade.git
cd Popular-Mechanics-Remade/Portals
python -m pip install pygame
python demo.py
```

## Project files

- `Portals/demo.py` — game loop, player, portals, and moving platform
- `Portals/entities.py` — portal and player behavior
- `Portals/game.py` — additional game code
- `Portals/Sprites/` — visual assets

## What I learned

This project helped me work through 2D vectors, collision geometry, object-oriented game entities, and the details of updating both position and velocity during a teleport.
