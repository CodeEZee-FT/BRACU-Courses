#Task-01
from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *

start_x = 0
start_y = 500
end_x = 0
speed = -0.05
val1 = 0
val2 = 1

def draw_house(x,y):
    #DOOR KNOB
    glPointSize(5)
    glBegin(GL_POINTS)
    # glColor3f(0, 1, 1)
    glVertex2f(265, 75)
    glEnd()

    # ROOF
    glLineWidth(3)
    glBegin(GL_LINES)
    # glColor3f(0, 1, 1)
    glVertex2f(100, 150)  # LEFT
    glVertex2f(180, 230)

    # glColor3f(1, 0, 1)
    glVertex2f(180, 230)  # TOP
    glVertex2f(309, 230)

    # glColor3f(1, 0, 1)
    glVertex2f(309, 230)  # RIGHT
    glVertex2f(389, 150)

    # glColor3f(0, 1, 1)
    glVertex2f(389, 150)  # BOTTOM
    glVertex2f(100, 150)

    # HOUSE BODY
    # glColor3f(1, 0, 1)
    glVertex2f(120, 150)
    glVertex2f(120, 40)

    # glColor3f(1, 0, 1)
    glVertex2f(370, 150)
    glVertex2f(370, 40)

    # glColor3f(0, 1, 1)
    glVertex2f(370, 40)
    glVertex2f(120, 40)

    # DOOR
    # glColor3f(1, 0, 1)
    glVertex2f(280, 40)
    glVertex2f(280, 110)

    glVertex2f(280, 110)
    glVertex2f(210, 110)

    glVertex2f(210, 110)
    glVertex2f(210, 40)


    #LEFT WINDOW
    glVertex2f(150, 110)
    glVertex2f(180, 110)

    glVertex2f(180, 110)
    glVertex2f(180, 80)

    glVertex2f(180, 80)
    glVertex2f(150, 80)

    glVertex2f(150, 80)
    glVertex2f(150, 110)

    #RIGHT WINDOW
    glVertex2f(310, 110)
    glVertex2f(340, 110)

    glVertex2f(340, 110)
    glVertex2f(340, 80)

    glVertex2f(340, 80)
    glVertex2f(310, 80)

    glVertex2f(310, 80)
    glVertex2f(310, 110)

    glEnd()

def draw_rains(x,y):
    global start_x, start_y,val2
    glBegin(GL_LINES)
    glColor3f(val2, val2, val2)

    for i in range(0, 500, 30):
        glVertex2f(start_x + i, start_y)
        glVertex2f(end_x + i, start_y - 30)
        glVertex2f(start_x + i + 15, start_y - 15)
        glVertex2f(end_x + i + 15, start_y - 45)

    for i in range(0, 500, 30):
        glVertex2f(start_x + i, start_y - 50)
        glVertex2f(end_x + i, start_y - 80)
        glVertex2f(start_x + i + 15, start_y - 65)
        glVertex2f(end_x + i + 15, start_y - 95)
    glEnd()

def animate():

    global start_x, start_y, speed
    start_y = (start_y+speed)%500
    glutPostRedisplay()


def iterate():
    glViewport(0, 0, 500, 500)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0, 500, 0.0, 500, 0.0, 1.0)
    glMatrixMode(GL_MODELVIEW)


def keyboardListener(key, x, y):
    #DAY AND NIGHT HANDLING
    global val1,val2
    if key == b'd' or key == b'D':
        if 0<=val1<=0.9:
            val1 += 0.05
            val2 -= 0.1
            glColor3f(val2, val2, val2)
            print("TURNING TO DAY")
        else:
            val1 = 1
            print("DAY")
        glClearColor(val1, val1, val1, 0)

    if key == b'n' or key == b'N':
        if 0.1<=val1<=1:
            val1 -= 0.05
            val2 += 0.1
            glColor3f(val2, val2, val2)
            print("TURNING TO NIGHT")
        else:
            val1 = 0
            print("NIGHT")

        glClearColor(val1, val1, val1, 0)
    glutPostRedisplay()

def specialKeyListener(key, x, y):
    global end_x
    if key==GLUT_KEY_RIGHT and end_x!=10:
        end_x+=2
        print("Rightward rainfall")

    if key==GLUT_KEY_LEFT and end_x!=-10:
        end_x-=2
        print("Leftward rainfall")

    glutPostRedisplay()


def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    iterate()

    draw_rains(0, 0)
    draw_house(0, 0)
    glutSwapBuffers()


glutInit()
glutInitDisplayMode(GLUT_RGBA)
glutInitWindowSize(500, 500) #window size
glutInitWindowPosition(0, 0)
wind = glutCreateWindow(b"House & Rainfall") #window name
glutDisplayFunc(showScreen)
glutIdleFunc(animate)
glutKeyboardFunc(keyboardListener)
glutSpecialFunc(specialKeyListener)
glutMainLoop()