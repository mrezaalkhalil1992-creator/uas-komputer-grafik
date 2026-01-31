import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# =====================
# Gambar Kubus 3D RGB
# =====================
def draw_cube_rgb():
    vertices = (
        (1, -1, -1),
        (1, 1, -1),
        (-1, 1, -1),
        (-1, -1, -1),
        (1, -1, 1),
        (1, 1, 1),
        (-1, -1, 1),
        (-1, 1, 1)
    )

    edges = (
        (0,1),(1,2),(2,3),(3,0),
        (4,5),(5,7),(7,6),(6,4),
        (0,4),(1,5),(2,7),(3,6)
    )

    colors = (
        (1,0,0),  # merah
        (0,1,0),  # hijau
        (0,0,1),  # biru
        (1,1,0),  # kuning
        (1,0,1),  # magenta
        (0,1,1)   # cyan
    )

    glBegin(GL_LINES)
    for i, edge in enumerate(edges):
        glColor3fv(colors[i % len(colors)])
        for vertex in edge:
            glVertex3fv(vertices[vertex])
    glEnd()

# =====================
# Gambar Persegi 2D
# =====================
def draw_square():
    glBegin(GL_QUADS)
    glVertex2f(-0.5, -0.5)
    glVertex2f(0.5, -0.5)
    glVertex2f(0.5, 0.5)
    glVertex2f(-0.5, 0.5)
    glEnd()

# =====================
# Program Utama
# =====================
def main():
    pygame.init()
    display = (900, 600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Kubus 3D RGB & Persegi 2D")

    # ---- PROJECTION MATRIX ----
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, display[0] / display[1], 0.1, 50.0)

    # ---- MODELVIEW MATRIX ----
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    glTranslatef(0.0, 0.0, -10)

    glEnable(GL_DEPTH_TEST)

    clock = pygame.time.Clock()

    # Transformasi Kubus 3D
    cube_pos = [-3.0, 0.0, 0.0]
    cube_rot = [0.0, 0.0, 0.0]
    cube_scale = 1.0

    # Transformasi Persegi 2D
    square_pos = [3.0, 0.0]
    square_rot = 0.0
    square_scale = 1.0
    shear_x = 0.0
    reflect_x = 1.0

    running = True
    while running:
        clock.tick(60)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()

        # =====================
        # KONTROL KUBUS 3D
        # =====================
        if keys[K_a]: cube_pos[0] -= 0.05
        if keys[K_d]: cube_pos[0] += 0.05
        if keys[K_w]: cube_pos[1] += 0.05
        if keys[K_s]: cube_pos[1] -= 0.05
        if keys[K_q]: cube_pos[2] += 0.05
        if keys[K_e]: cube_pos[2] -= 0.05

        if keys[K_j]: cube_rot[1] -= 2
        if keys[K_l]: cube_rot[1] += 2
        if keys[K_i]: cube_rot[0] -= 2
        if keys[K_k]: cube_rot[0] += 2

        if keys[K_z]: cube_scale += 0.02
        if keys[K_x]: cube_scale -= 0.02

        # =====================
        # KONTROL PERSEGI 2D
        # =====================
        if keys[K_LEFT]: square_pos[0] -= 0.05
        if keys[K_RIGHT]: square_pos[0] += 0.05
        if keys[K_UP]: square_pos[1] += 0.05
        if keys[K_DOWN]: square_pos[1] -= 0.05

        if keys[K_u]: square_rot += 2
        if keys[K_o]: square_rot -= 2

        if keys[K_h]: shear_x += 0.02
        if keys[K_r]: reflect_x *= -1

        # =====================
        # RENDERING
        # =====================
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        # ---- Kubus 3D ----
        glPushMatrix()
        glTranslatef(*cube_pos)
        glScalef(cube_scale, cube_scale, cube_scale)
        glRotatef(cube_rot[0], 1, 0, 0)
        glRotatef(cube_rot[1], 0, 1, 0)
        glRotatef(cube_rot[2], 0, 0, 1)
        draw_cube_rgb()
        glPopMatrix()

        # ---- Persegi 2D ----
        glPushMatrix()
        glTranslatef(square_pos[0], square_pos[1], 0)
        glRotatef(square_rot, 0, 0, 1)
        glScalef(square_scale * reflect_x, square_scale, 1)

        shear_matrix = [
            1, shear_x, 0, 0,
            0, 1,       0, 0,
            0, 0,       1, 0,
            0, 0,       0, 1
        ]
        glMultMatrixf(shear_matrix)

        glColor3f(0, 1, 0)
        draw_square()
        glPopMatrix()

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
