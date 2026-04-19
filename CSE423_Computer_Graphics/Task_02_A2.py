#Task-02
import random
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

W_Width, W_Height = 500, 500
old_W_Width, old_W_Height = 500, 500

points = []
speed = 0.1
ball_size = 5
freeze = False
show_instructions = False
first_click = True

class Point:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.dark = [0,0,0]
        self.direction = [random.choice([-1, 1]), random.choice([-1, 1])]


def convert_coordinate(x,y):
    global W_Width, W_Height
    a = x - (W_Width/2)
    b = (W_Height/2) - y
    return a,b

def draw_points(x, y, s, color):
    glColor3f(color[0], color[1], color[2])
    glPointSize(s)
    glBegin(GL_POINTS)
    glVertex2f(x,y)
    glEnd()

def generate_movable_point(x, y):
    global points, first_click
    color = [random.random(), random.random(), random.random()]
    points.append(Point(x, y, color))
    first_click = False  # Hide text when first point is drawn


def draw_list_points():
    global points
    for point in points:
        draw_points(point.x, point.y, ball_size, point.color)

def draw_text(x, y, text):
    """Draw text at specified 2D position"""
    glRasterPos2f(x, y)
    for char in text:
        glutBitmapCharacter(GLUT_BITMAP_8_BY_13, ord(char))

def keyboardListener(key, x, y):
    global ball_size, speed, freeze
    if key == b'w':
        ball_size += 1
        print("Size Increased")
    elif key == b's':
        ball_size -= 1
        print("Size Decreased")
    elif key == b' ':
        freeze = not freeze
        if freeze:
            print("Freeze")
        else:
            print("Unfreeze")
    glutPostRedisplay()

def specialKeyListener(key, x, y):
    global speed
    if key == GLUT_KEY_UP:
            speed *= 2
            print("Speed Increased")
    elif key == GLUT_KEY_DOWN:
        speed /= 2
        print("Speed Decreased")
    glutPostRedisplay()

def mouseListener(button, state, x, y):
    global show_instructions

    
    # Check if clicking on info button - calculate button bounds to match display()
    button_size = min(W_Width, W_Height) * 0.04
    button_x_pixel = button_size * 1.2  # Converted from world to pixel
    button_y_pixel = button_size * 1.2  # Converted from world to pixel
    button_width_pixel = button_size * 2
    button_height_pixel = button_size * 2
    
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        # Check if click is within button bounds
        if (button_x_pixel <= x <= button_x_pixel + button_width_pixel and 
            button_y_pixel <= y <= button_y_pixel + button_height_pixel):
            show_instructions = not show_instructions
            print(f"Instructions toggled: {show_instructions}")
            glutPostRedisplay()
            return
        # Color toggle for all other left clicks
        for point in points:
            point.color, point.dark =  point.dark, point.color
    
    if button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
        c_x, c_y = convert_coordinate(x, y)
        generate_movable_point(c_x, c_y)

    if button == GLUT_LEFT_BUTTON and state == GLUT_UP:
        for point in points:
            point.color, point.dark =  point.dark, point.color

    glutPostRedisplay()

def display():
    glClearColor(0,0,0,0)
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    draw_list_points()
    
    # Draw info button (square) - responsive
    button_size = min(W_Width, W_Height) * 0.04
    button_x = -W_Width/2 + button_size*1.2
    button_y = W_Height/2 - button_size*1.2
    
    glColor3f(0.5, 0.5, 0.5)
    glBegin(GL_QUADS)
    glVertex2f(button_x, button_y)
    glVertex2f(button_x + button_size*2, button_y)
    glVertex2f(button_x + button_size*2, button_y - button_size*2)
    glVertex2f(button_x, button_y - button_size*2)
    glEnd()
    
    glColor3f(1, 1, 1)
    draw_text(button_x + button_size*0.7, button_y - button_size*1.3, "i")
    
    # Draw instructions if enabled
    if show_instructions:
        glColor3f(1, 1, 0)  # Yellow color for instructions
        draw_text(-200, 230, "RIGHT-CLICK: Add point  |  LEFT-CLICK: Toggle color")
        draw_text(-200, 210, "W: Increase size  |  S: Decrease size  |  SPACE: Freeze")
        draw_text(-200, 190, "UP: Speed x2  |  DOWN: Speed /2")
    
    # Display initial message until first click
    if first_click:
        glColor3f(1, 1, 0)  # Yellow text
        draw_text(-150, 0, "Click left button to draw points")
    
    glutSwapBuffers()

def animate():
    global points, freeze
    if not freeze:
        for point in points:
            point.x += speed * point.direction[0]
            point.y += speed * point.direction[1]

            # Bounce off walls and clamp to boundaries
            if abs(point.x) > W_Width/2:
                point.direction[0] *= -1
                point.x = max(-W_Width/2, min(W_Width/2, point.x))
            if abs(point.y) > W_Height/2:
                point.direction[1] *= -1
                point.y = max(-W_Height/2, min(W_Height/2, point.y))
    glutPostRedisplay()

def scale_points():
    """Scale all points proportionally to new window size"""
    global points, old_W_Width, old_W_Height
    for point in points:
        # Scale x and y proportionally to new window
        point.x = point.x * (W_Width / old_W_Width)
        point.y = point.y * (W_Height / old_W_Height)
        # Clamp to ensure they stay within bounds
        point.x = max(-W_Width/2, min(W_Width/2, point.x))
        point.y = max(-W_Height/2, min(W_Height/2, point.y))

def init():
    glClearColor(0,0,0,0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(-W_Width/2, W_Width/2, -W_Height/2, W_Height/2, -1, 1)

def reshape(w, h):
    global W_Width, W_Height, old_W_Width, old_W_Height
    old_W_Width = W_Width
    old_W_Height = W_Height
    W_Width = w
    W_Height = h
    scale_points()  # Scale points proportionally to new window size
    glViewport(0, 0, w, h)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(-w/2, w/2, -h/2, h/2, -1, 1)
    glMatrixMode(GL_MODELVIEW)
    glutPostRedisplay()

glutInit()
glutInitWindowSize(W_Width, W_Height)
glutInitWindowPosition(0, 0)
glutInitDisplayMode(GLUT_DEPTH | GLUT_DOUBLE | GLUT_RGB)

wind = glutCreateWindow(b"Movable Points")
init()


glutDisplayFunc(display)
glutReshapeFunc(reshape)
glutIdleFunc(animate)

glutKeyboardFunc(keyboardListener)
glutSpecialFunc(specialKeyListener)
glutMouseFunc(mouseListener)

glutMainLoop()