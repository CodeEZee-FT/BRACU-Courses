# 2D Rocket Shooter Game - Functions Documentation

## Overview
This is a 2D OpenGL-based rocket shooter game where players control a rocket to shoot falling circles and earn points.

## Core Game Functions

### Rendering Functions
- **`draw_rocket()`** - Renders the rocket player with nose, body, fins, and tail using line drawing algorithms
- **`midpoint_line()`** - Implements the midpoint line algorithm to draw lines on screen
- **`midpoint_circle()`** - Implements the midpoint circle algorithm to draw circles efficiently
- **`draw_circle_points()`** - Helper function that draws 8 symmetric points for circle rendering

### Game Logic Functions
- **`timer()`** - Main game loop that handles circle spawning, bullet/circle movement, collision detection, and game state updates
- **`display()`** - Render function that draws all game elements (rocket, bullets, circles, UI) and handles game-over screen

### User Input Functions
- **`keyboard()`** - Processes keyboard input (A/D for movement, SPACE to shoot, R to reset)
- **`specialKeyListener()`** - Handles arrow keys for rocket movement (LEFT/RIGHT)
- **`mouse()`** - Detects mouse clicks on UI buttons (back, pause, exit)

### Game State Functions
- **`reset_game()`** - Resets all game variables to initial state for a new game
- **`toggle_pause()`** - Toggles pause state on/off
- **`exit_game()`** - Ends the current game session
- **`draw_buttons()`** - Renders UI elements including score, lives, missed count, and interactive buttons

### Utility Functions
- **`render_text()`** - Displays text on screen using bitmap fonts
- **`main()`** - Initializes OpenGL window and starts the game loop

## Game Mechanics
- **Rocket**: Moves left/right at bottom of screen, shoots bullets upward
- **Circles**: Two types fall from top - normal (red, +1 point) and breathing (blue, +3 points, expand/contract)
- **Collision**: Hitting circles with bullets destroys them; circles hitting rocket or missing ends game
- **Win Condition**: Avoid 3 missed circles and collisions while maximizing score
