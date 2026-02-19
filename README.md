# Space Invaders

A classic Space Invaders arcade game clone built with Python and Pygame.

![Space Invaders](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

![Game Screenshot](screenshot.png)

## Features

- Classic arcade-style gameplay with authentic pixel art sprites
- Three types of invaders with unique designs (Squid, Crab, Octopus)
- Progressive difficulty - enemies move faster as you eliminate them
- Score tracking and high score persistence
- 3 lives system
- Game over with restart option
- Smooth 60 FPS gameplay

## Requirements

- Python 3.8 or higher
- Pygame 2.5.0 or higher

## Installation

1. Clone the repository:
```bash
git clone git@github.com:henrychtang/class-space-invader.git
cd class-space-invader
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## How to Play

Run the game:
```bash
python space_invader.py
```

### Controls

| Key | Action |
|-----|--------|
| `←` (Left Arrow) | Move spaceship left |
| `→` (Right Arrow) | Move spaceship right |
| `SPACE` | Shoot laser |
| `R` | Restart game (when game over) |
| `ESC` | Quit game |

### Game Rules

- Destroy all invaders to advance
- Avoid enemy bombs - you have 3 lives
- Don't let invaders reach the bottom of the screen
- Score points for each invader destroyed

## Project Structure

```
class-space-invader/
├── space_invader.py    # Main game file with all logic
├── game_plan.md        # Development plan and documentation
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Technical Details

- **Framework**: Pygame
- **Resolution**: 896x1024 (scaled 4x from original arcade 224x256)
- **Frame Rate**: 60 FPS
- **Collision Detection**: Rectangle-based
- **Sprite Animation**: 2-frame animation for authentic retro feel

## Credits

Inspired by the original 1978 Space Invaders arcade game by Taito.

## License

MIT License - feel free to use and modify as you wish.
