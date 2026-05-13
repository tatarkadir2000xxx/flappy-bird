# Flappy Bird Game 🐦

A simple Flappy Bird game implementation in Python using Pygame.

## Features
✅ Bird with gravity physics  
✅ Randomly generated pipes with varying gaps  
✅ Collision detection  
✅ Score tracking  
✅ Game over screen with restart functionality  
✅ 60 FPS smooth gameplay  

## Installation

### Prerequisites
- Python 3.6+
- Pygame

### Install Pygame
```bash
pip install pygame
```

## How to Run
```bash
python flappy_bird.py
```

## Controls
- **SPACE** - Make the bird flap (go up)
- **SPACE** - Restart the game when game over

## Gameplay
1. The yellow square is your bird
2. Green rectangles are pipes
3. Navigate through the gaps without hitting the pipes
4. Each pipe you pass increases your score by 1
5. If you hit a pipe or fall to the ground, the game ends
6. Press SPACE to restart

## Game Mechanics
- **Gravity**: The bird continuously falls due to gravity
- **Flapping**: Press SPACE to give the bird an upward velocity
- **Pipes**: Pipes spawn with random gaps at regular intervals
- **Collision**: Touching a pipe or the ground ends the game
- **Scoring**: You gain 1 point for each pipe you successfully pass

Enjoy the game! 🎮
