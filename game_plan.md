# Space Invader Game - Development Plan

## Overview
A classic Space Invader game implemented in Python using Pygame library.

## Game Components

### 1. Player (Spaceship)
- Positioned at the bottom of the screen
- Can move left and right
- Can shoot bullets upward
- Has 3 lives

### 2. Enemies (Aliens)
- Grid formation that moves side to side and down
- Three types of aliens with different point values
- Speed increases as fewer enemies remain
- Drop bombs randomly

### 3. Game Mechanics
- **Movement**: Arrow keys for left/right, spacebar to shoot
- **Scoring**: Points for destroying enemies
- **Lives**: Player loses life when hit by enemy bomb
- **Levels**: Enemies move faster at lower rows
- **Game Over**: When all lives lost or enemies reach bottom

### 4. UI Elements
- Score display
- Lives indicator
- High score tracking
- Game over screen with restart option

## File Structure
```
space-invader/
├── space_invader.py    # Main game file
├── game_plan.md        # This document
└── requirements.txt    # Dependencies
```

## Technical Implementation
- **Framework**: Pygame
- **Screen**: 800x600 pixels
- **FPS**: 60 frames per second
- **Collision**: Rectangle-based collision detection

## Features
- [x] Player movement and shooting
- [x] Enemy grid with movement patterns
- [x] Collision detection
- [x] Score and lives system
- [x] Game over and restart
- [x] Sound effects (optional)

## Controls
- `←` `→` : Move spaceship
- `SPACE` : Shoot
- `R` : Restart (when game over)
- `ESC` : Quit
