import sys
import random
import math
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

window_width = 700
window_height = 700

rocket_x = window_width // 2
rocket_y = 50
rocket_speed = 20
circles = []
bullets = []
score = 0
missed_circles = 0
lives = 3
game_over = False
paused = False

def midpoint_line(x0, y0, x1, y1):
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy

    glBegin(GL_LINES)
    glVertex2f(x0, y0)
    glVertex2f(x1, y1)
    glEnd()

def draw_rocket():
    global rocket_x, rocket_y
    glColor3f(1.0, 1.0, 1.0)
    
    # Rocket Nose (Triangle)
    midpoint_line(rocket_x - 10, rocket_y + 50, rocket_x + 10, rocket_y + 50)  
    midpoint_line(rocket_x + 10, rocket_y + 50, rocket_x, rocket_y + 70)
    midpoint_line(rocket_x, rocket_y + 70, rocket_x - 10, rocket_y + 50)

    # Rocket Body
    midpoint_line(rocket_x - 10, rocket_y, rocket_x + 10, rocket_y)  
    midpoint_line(rocket_x - 10, rocket_y, rocket_x - 10, rocket_y + 50)
    midpoint_line(rocket_x + 10, rocket_y, rocket_x + 10, rocket_y + 50)

    # Rocket Fins (Right-angled triangles)
    # Left Fin
    midpoint_line(rocket_x - 10, rocket_y + 14, rocket_x - 25, rocket_y + 14)  # Base extending outward
    midpoint_line(rocket_x - 25, rocket_y + 14, rocket_x - 10, rocket_y + 40)  # Hypotenuse

    # Right Fin
    midpoint_line(rocket_x + 10, rocket_y + 14, rocket_x + 25, rocket_y + 14)  # Base extending outward
    midpoint_line(rocket_x + 25, rocket_y + 14, rocket_x + 10, rocket_y + 40)  # Hypotenuse

    # Rocket Tail (Trapezium)
    midpoint_line(rocket_x - 10, rocket_y, rocket_x - 20, rocket_y - 30)  # Left side
    midpoint_line(rocket_x + 10, rocket_y, rocket_x + 20, rocket_y - 30)  # Right side
    midpoint_line(rocket_x - 20, rocket_y - 30, rocket_x + 20, rocket_y - 30)  # Bottom

def midpoint_circle(x_center, y_center, radius):
    x = 0
    y = radius
    d = 1 - radius
    draw_circle_points(x_center, y_center, x, y)
    while y > x:
        if d < 0:
            d = d + 2 * x + 3
        else:
            d = d + 2 * (x - y) + 5
            y -= 1
        x += 1
        draw_circle_points(x_center, y_center, x, y)

def draw_circle_points(x_center, y_center, x, y):
    glBegin(GL_POINTS)
    glVertex2f(x_center + x, y_center + y)
    glVertex2f(x_center - x, y_center + y)
    glVertex2f(x_center + x, y_center - y)
    glVertex2f(x_center - x, y_center - y)
    glVertex2f(x_center + y, y_center + x)
    glVertex2f(x_center - y, y_center + x)
    glVertex2f(x_center + y, y_center - x)
    glVertex2f(x_center - y, y_center - x)
    glEnd()

def timer(value):
    global circles, missed_circles, game_over, score, bullets, lives
    if game_over or paused:
        glutTimerFunc(100, timer, 0)
        return

    if random.randint(0, 20) > 19:
        radius = random.randint(20, 30)
        x = random.randint(radius, window_width - radius)  # Random x position
        y = window_height
        is_changing = random.choice([True, False])  # Randomly decide expanding circle

        if is_changing:
            circles.append({'x': x, 'y': y, 'radius': radius, 'expanding': True, 'type': 'breathing'})
        else:
            circles.append({'x': x, 'y': y, 'radius': radius, 'type': 'normal'})

    # Move bullets upward and check for collisions
    new_bullets = []
    for bullet in bullets:
        bullet['y'] += 10  #upwards

        # Check if bullet reached top of screen
        if bullet['y'] >= window_height:
            lives -= 1
            if lives <= 0:
                game_over = True
            continue

        for circle in circles:
            dist = math.sqrt((bullet['x'] - circle['x'])**2 + (bullet['y'] - circle['y'])**2)
            if dist <= bullet['radius'] + circle['radius']: # Check collision
                if circle['type'] == 'normal':
                    score += 1
                elif circle['type'] == 'breathing':
                    score += 3
                circles.remove(circle)
                break
        else:
            new_bullets.append(bullet)  # Keep bullet if no collision

    bullets = new_bullets  # Update bullets list

    for circle in circles:
        circle['y'] -= 2  #2 pixel kore namtese

        if circle['type'] == 'breathing':
            if circle['expanding']:
                circle['radius'] += 1
                if circle['radius'] > 30:
                    circle['expanding'] = False
            else:
                circle['radius'] -= 1
                if circle['radius'] < 20:
                    circle['expanding'] = True

        #rocket and circle collision
        dist_to_rocket = math.sqrt((circle['x'] - rocket_x - 10)**2 + (circle['y'] - rocket_y - 50)**2)
        if dist_to_rocket < circle['radius']:
            game_over = True

    # Remove circles that have moved off the screen
    new_circles = []
    for circle in circles:
        if circle['y'] > 0:
            new_circles.append(circle)
        else:
            missed_circles += 1
            if missed_circles >= 3:
                game_over = True

    circles = new_circles
    glutPostRedisplay()
    glutTimerFunc(100, timer, 0)


def draw_buttons():
    global score, missed_circles, lives

    render_text(20, window_height - 100, f"Score: {score}")
    render_text(20, window_height - 120, f"Missed: {missed_circles}")
    render_text(20, window_height - 140, f"Lives: {lives}")

    # Back Button (Arrow)
    glColor3f(0.0, 1.0, 0.0)
    midpoint_line(30, window_height - 30, 20, window_height - 40)
    midpoint_line(20, window_height - 40, 30, window_height - 50)
    midpoint_line(20, window_height - 40, 40, window_height - 40)

    #Pause Button
    glColor3f(1.0, 1.0, 0.0)
    midpoint_line(70, window_height - 50, 70, window_height - 25)
    midpoint_line(80, window_height - 50, 80, window_height - 25)

    # Cross Button (Exit)
    glColor3f(1.0, 0.0, 0.0)
    midpoint_line(120, window_height - 50, 140, window_height - 30)
    midpoint_line(120, window_height - 30, 140, window_height - 50)

def keyboard(key, x, y):
    global rocket_x, rocket_speed, bullets, lives, game_over
    if key == b'r' or game_over:
        reset_game()
        return
    if game_over:
        return
    if key == b'a':
        rocket_x = max(rocket_x - rocket_speed, 10)
    elif key == b'd':
        rocket_x = min(rocket_x + rocket_speed, window_width - 10)
    elif key == b' ':
        bullets.append({'x': rocket_x, 'y': rocket_y + 70, 'radius': 5})
    

def specialKeyListener(key, x, y):
    global rocket_x, rocket_speed, game_over
    if game_over:
        return
    if key == GLUT_KEY_LEFT:
        rocket_x = max(rocket_x - rocket_speed, 10)
    elif key == GLUT_KEY_RIGHT:
        rocket_x = min(rocket_x + rocket_speed, window_width - 10)
    glutPostRedisplay()

def mouse(button, state, x, y):
    global game_over, paused
    y = window_height - y

    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        if 20 <= x <= 40 and window_height - 50 <= y <= window_height - 30:
            reset_game()
        elif 70 <= x <= 80 and window_height - 50 <= y <= window_height - 25:
            toggle_pause()
        elif 120 <= x <= 140 and window_height - 50 <= y <= window_height - 30:
            exit_game()

def reset_game():
    global rocket_x, rocket_y, rocket_speed, circles, bullets, score, missed_circles, lives, game_over, paused
    rocket_x = window_width // 2
    rocket_y = 50
    rocket_speed = 20
    circles = []
    bullets = []
    score = 0
    missed_circles = 0
    lives = 3
    game_over = False
    paused = False

def toggle_pause():
    global paused
    paused = not paused

def exit_game():
    global game_over, circles, bullets
    game_over = True
    circles.clear()
    bullets.clear()
    glutPostRedisplay()

def display():
    global score
    glClear(GL_COLOR_BUFFER_BIT)
    draw_rocket()
    draw_buttons()

    # Draw bullets
    glColor3f(1.0, 1.0, 0.0)
    for bullet in bullets:
        midpoint_circle(bullet['x'], bullet['y'], bullet['radius'])

    # Draw circles
    for circle in circles:
        if circle['type'] == 'breathing':
            glColor3f(0.0, 0.0, 1.0)
        else:
            glColor3f(1.0, 0.0, 0.0)
        midpoint_circle(circle['x'], circle['y'], circle['radius'])

    if game_over:
        render_text(window_width // 2 - 80, window_height // 2, f"Game Over!! Final Score: {score}")
        render_text(window_width // 2 - 60, window_height // 2 - 20, "Press 'R' to Restart")
        glutSwapBuffers()
        return

    glutSwapBuffers()

def render_text(x, y, text):
    glColor3f(1.0, 1.0, 1.0)
    glRasterPos2f(x, y)
    for char in text:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(char))

def main():
    glutInit(sys.argv)
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(window_width, window_height)
    glutInitWindowPosition(0, 0)
    glutCreateWindow(b"2D Rocket Shooter Game")
    glClearColor(0, 0, 0, 0)
    gluOrtho2D(0, window_width, 0, window_height)
    glutDisplayFunc(display)
    glutTimerFunc(0, timer, 0)
    glutMouseFunc(mouse)
    glutKeyboardFunc(keyboard)
    glutSpecialFunc(specialKeyListener)
    glutMainLoop()

if __name__ == "__main__":
    main()