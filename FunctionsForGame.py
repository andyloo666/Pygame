import pygame
pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

white = (255, 255, 255)
red = (255, 0, 0)
blue = (0, 0, 225)
green = (0, 255, 0)
yellow = (242, 242, 5)
black = (0, 0, 0)
width = 800
height = 600

finish_x = 750
finish_y = 280



level = 1
win_text = 'Congratulations! You beat Level ' + str(level) + '!'

"""
layer_1_circle_1 = pygame.draw.circle(screen, blue, (150, 30), 10, 10)
layer_1_circle_2 = pygame.draw.circle(screen, blue, (150, 130), 10, 10)
layer_1_circle_3 = pygame.draw.circle(screen, blue, (150, 230), 10, 10)
layer_1_circle_4 = pygame.draw.circle(screen, blue, (150, 330), 10, 10)
layer_1_circle_5 = pygame.draw.circle(screen, blue, (150, 430), 10, 10)
layer_1_circle_6 = pygame.draw.circle(screen, blue, (150, 530), 10, 10)

layer_2_circle_1 = pygame.draw.circle(screen, blue, (250, 30), 10, 10)
layer_2_circle_2 = pygame.draw.circle(screen, blue, (250, 130), 10, 10)
layer_2_circle_3 = pygame.draw.circle(screen, blue, (250, 230), 10, 10)
layer_2_circle_4 = pygame.draw.circle(screen, blue, (250, 330), 10, 10)
layer_2_circle_5 = pygame.draw.circle(screen, blue, (250, 430), 10, 10)
layer_2_circle_6 = pygame.draw.circle(screen, blue, (250, 530), 10, 10)

layer_3_circle_1 = pygame.draw.circle(screen, blue, (350, 30), 10, 10)
layer_3_circle_2 = pygame.draw.circle(screen, blue, (350, 130), 10, 10)
layer_3_circle_3 = pygame.draw.circle(screen, blue, (350, 230), 10, 10)
layer_3_circle_4 = pygame.draw.circle(screen, blue, (350, 330), 10, 10)
layer_3_circle_5 = pygame.draw.circle(screen, blue, (350, 430), 10, 10)
layer_3_circle_6 = pygame.draw.circle(screen, blue, (350, 530), 10, 10)

layer_4_circle_1 = pygame.draw.circle(screen, blue, (450, 30), 10, 10)
layer_4_circle_2 = pygame.draw.circle(screen, blue, (450, 130), 10, 10)
layer_4_circle_3 = pygame.draw.circle(screen, blue, (450, 230), 10, 10)
layer_4_circle_4 = pygame.draw.circle(screen, blue, (450, 330), 10, 10)
layer_4_circle_5 = pygame.draw.circle(screen, blue, (450, 430), 10, 10)
layer_4_circle_6 = pygame.draw.circle(screen, blue, (450, 530), 10, 10)

layer_5_circle_1 = pygame.draw.circle(screen, blue, (550, 30), 10, 10)
layer_5_circle_2 = pygame.draw.circle(screen, blue, (550, 130), 10, 10)
layer_5_circle_3 = pygame.draw.circle(screen, blue, (550, 230), 10, 10)
layer_5_circle_4 = pygame.draw.circle(screen, blue, (550, 330), 10, 10)
layer_5_circle_5 = pygame.draw.circle(screen, blue, (550, 430), 10, 10)
layer_5_circle_6 = pygame.draw.circle(screen, blue, (550, 530), 10, 10)

layer_6_circle_1 = pygame.draw.circle(screen, blue, (650, 30), 10, 10)
layer_6_circle_2 = pygame.draw.circle(screen, blue, (650, 130), 10, 10)
layer_6_circle_3 = pygame.draw.circle(screen, blue, (650, 230), 10, 10)
layer_6_circle_4 = pygame.draw.circle(screen, blue, (650, 330), 10, 10)
layer_6_circle_5 = pygame.draw.circle(screen, blue, (650, 430), 10, 10)
layer_6_circle_6 = pygame.draw.circle(screen, blue, (650, 530), 10, 10)

while True:
    finish_rect = pygame.Rect(finish_x, finish_y, 20, 40)
    pygame.draw.rect(screen, yellow, finish_rect)
    clock.tick(30)
    speed = 5
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                player_x_change = -speed
                move_left = True
            if event.key == pygame.K_RIGHT:
                player_x_change = speed
                move_right = True
            if event.key == pygame.K_UP:
                player_y_change = -speed
                move_up = True
            if event.key == pygame.K_DOWN:
                player_y_change = speed
                move_down = True
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT:
                # making the booleans false, as the user has let go of the key
                move_left = False
            if event.key == pygame.K_RIGHT:
                move_right = False
            if event.key == pygame.K_UP:
                move_up = False
            if event.key == pygame.K_DOWN:
                move_down = False
    # if the booleans are true, the specified actions will be performed
    if move_left:
        player_x += player_x_change
    if move_right:
        player_x += player_x_change
    if move_up:
        player_y += player_y_change
    if move_down:
        player_y += player_y_change
"""

def level_1():
    player_x = 25
    player_y = 290

    player_x_change = 0
    player_y_change = 0

    move_left = False
    move_right = False
    move_up = False
    move_down = False

    while True:
        finish_rect = pygame.Rect(finish_x, finish_y, 20, 40)
        pygame.draw.rect(screen, yellow, finish_rect)
        clock.tick(30)
        speed = 5

        layer_1_circle_1 = pygame.draw.circle(screen, blue, (250, 30), 10, 10)
        layer_1_circle_2 = pygame.draw.circle(screen, blue, (250, 130), 10, 10)
        layer_1_circle_2 = pygame.draw.circle(screen, blue, (250, 230), 10, 10)
        layer_1_circle_4 = pygame.draw.circle(screen, blue, (250, 330), 10, 10)
        layer_1_circle_5 = pygame.draw.circle(screen, blue, (250, 430), 10, 10)
        layer_1_circle_6 = pygame.draw.circle(screen, blue, (250, 530), 10, 10)

        layer_2_circle_1 = pygame.draw.circle(screen, blue, (450, 30), 10, 10)
        layer_2_circle_2 = pygame.draw.circle(screen, blue, (450, 130), 10, 10)
        layer_2_circle_3 = pygame.draw.circle(screen, blue, (450, 230), 10, 10)
        layer_2_circle_4 = pygame.draw.circle(screen, blue, (450, 330), 10, 10)
        layer_2_circle_5 = pygame.draw.circle(screen, blue, (450, 430), 10, 10)
        layer_2_circle_6 = pygame.draw.circle(screen, blue, (450, 530), 10, 10)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    player_x_change = -speed
                    move_left = True
                if event.key == pygame.K_RIGHT:
                    player_x_change = speed
                    move_right = True
                if event.key == pygame.K_UP:
                    player_y_change = -speed
                    move_up = True
                if event.key == pygame.K_DOWN:
                    player_y_change = speed
                    move_down = True
            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    # making the booleans false, as the user has let go of the key
                    move_left = False
                if event.key == pygame.K_RIGHT:
                    move_right = False
                if event.key == pygame.K_UP:
                    move_up = False
                if event.key == pygame.K_DOWN:
                    move_down = False
        # if the booleans are true, the specified actions will be performed
        if move_left:
            player_x += player_x_change
        if move_right:
            player_x += player_x_change
        if move_up:
            player_y += player_y_change
        if move_down:
            player_y += player_y_change

        pygame.display.update()
        screen.fill(black)

"""
def level_2():


def level_3():


def level_4():


def level_5():
"""