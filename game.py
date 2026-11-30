circle_speed = int(input("What would you like the speed of the circles to be? (As some reference, 3 is very easy, "
                         "5 is medium, and 10 is already very hard. "))

import pygame

import math


def collision(rleft, rtop, width, height,   # rectangle definition
              center_x, center_y, radius):  # circle definition
    # Detect collision between a rectangle and circle.

    # complete boundbox of the rectangle
    rright, rbottom = rleft + width/2, rtop + height/2

    # bounding box of the circle
    cleft, ctop = center_x-radius, center_y-radius
    cright, cbottom = center_x+radius, center_y+radius

    # trivial reject if bounding boxes do not intersect
    if rright < cleft or rleft > cright or rbottom < ctop or rtop > cbottom:
        return False  # no collision possible

    # check whether any point of rectangle is inside circle's radius
    for x in (rleft, rleft+width):
        for y in (rtop, rtop+height):
            # compare distance between circle's center point and each point of
            # the rectangle with the circle's radius
            if math.hypot(x-center_x, y-center_y) <= radius:
                return True  # collision detected

    # check if center of circle is inside rectangle
    if rleft <= center_x <= rright and rtop <= center_y <= rbottom:
        return True  # overlaid

    return False  # no collision detected
pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption('My Game')
# pygame.display.flip()
white = (255, 255, 255)
red = (255, 0, 0)
blue = (0, 0, 225)
green = (0, 255, 0)
yellow = (242, 242, 5)
black = (0, 0, 0)
width = 800
height = 600

player_x = 25
player_y = 290

finish_x = 750
finish_y = 280

move_left = False
move_right = False
move_up = False
move_down = False

player_x_change = 0
player_y_change = 0

level = 1
win_text = 'Congratulations! You won!'
lose_text = 'Game Over! You lost. Thanks for playing!'

normal_font = pygame.font.SysFont('Comic Sans MS', 30)
large_font = pygame.font.SysFont('Comic Sans MS', 50)

odd_layer_c1_y, odd_layer_c2_y, odd_layer_c3_y, odd_layer_c4_y, odd_layer_c5_y, odd_layer_c6_y = 100, 200, 300, 400, \
                                                                                                 500, 600

even_layer_c1_y, even_layer_c2_y, even_layer_c3_y, even_layer_c4_y, even_layer_c5_y, even_layer_c6_y = 0, 100, 200, \
                                                                                                       300,\
                                                                                                       400, 500

clock = pygame.time.Clock()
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

    player = pygame.Rect(player_x, player_y, 20, 20)
    pygame.draw.rect(screen, green, player)

    if level == 1:

        layer_1_circ_1 = pygame.draw.circle(screen, blue, (150, odd_layer_c1_y), 10, 10)
        layer_1_circ_2 = pygame.draw.circle(screen, blue, (150, odd_layer_c2_y), 10, 10)
        layer_1_circ_3 = pygame.draw.circle(screen, blue, (150, odd_layer_c3_y), 10, 10)
        layer_1_circ_4 = pygame.draw.circle(screen, blue, (150, odd_layer_c4_y), 10, 10)
        layer_1_circ_5 = pygame.draw.circle(screen, blue, (150, odd_layer_c5_y), 10, 10)
        layer_1_circ_6 = pygame.draw.circle(screen, blue, (150, odd_layer_c6_y), 10, 10)

        layer_2_circ_1 = pygame.draw.circle(screen, blue, (250, even_layer_c1_y), 10, 10)
        layer_2_circ_2 = pygame.draw.circle(screen, blue, (250, even_layer_c2_y), 10, 10)
        layer_2_circ_3 = pygame.draw.circle(screen, blue, (250, even_layer_c3_y), 10, 10)
        layer_2_circ_4 = pygame.draw.circle(screen, blue, (250, even_layer_c4_y), 10, 10)
        layer_2_circ_5 = pygame.draw.circle(screen, blue, (250, even_layer_c5_y), 10, 10)
        layer_2_circ_6 = pygame.draw.circle(screen, blue, (250, even_layer_c6_y), 10, 10)

        layer_3_circ_1 = pygame.draw.circle(screen, blue, (350, odd_layer_c1_y), 10, 10)
        layer_3_circ_2 = pygame.draw.circle(screen, blue, (350, odd_layer_c2_y), 10, 10)
        layer_3_circ_3 = pygame.draw.circle(screen, blue, (350, odd_layer_c3_y), 10, 10)
        layer_3_circ_4 = pygame.draw.circle(screen, blue, (350, odd_layer_c4_y), 10, 10)
        layer_3_circ_5 = pygame.draw.circle(screen, blue, (350, odd_layer_c5_y), 10, 10)
        layer_3_circ_6 = pygame.draw.circle(screen, blue, (350, odd_layer_c6_y), 10, 10)

        layer_4_circ_1 = pygame.draw.circle(screen, blue, (450, even_layer_c1_y), 10, 10)
        layer_4_circ_2 = pygame.draw.circle(screen, blue, (450, even_layer_c2_y), 10, 10)
        layer_4_circ_3 = pygame.draw.circle(screen, blue, (450, even_layer_c3_y), 10, 10)
        layer_4_circ_4 = pygame.draw.circle(screen, blue, (450, even_layer_c4_y), 10, 10)
        layer_4_circ_5 = pygame.draw.circle(screen, blue, (450, even_layer_c5_y), 10, 10)
        layer_4_circ_6 = pygame.draw.circle(screen, blue, (450, even_layer_c6_y), 10, 10)

        layer_5_circ_1 = pygame.draw.circle(screen, blue, (550, odd_layer_c1_y), 10, 10)
        layer_5_circ_2 = pygame.draw.circle(screen, blue, (550, odd_layer_c2_y), 10, 10)
        layer_5_circ_3 = pygame.draw.circle(screen, blue, (550, odd_layer_c3_y), 10, 10)
        layer_5_circ_4 = pygame.draw.circle(screen, blue, (550, odd_layer_c4_y), 10, 10)
        layer_5_circ_5 = pygame.draw.circle(screen, blue, (550, odd_layer_c5_y), 10, 10)
        layer_5_circ_6 = pygame.draw.circle(screen, blue, (550, odd_layer_c6_y), 10, 10)

        layer_6_circ_1 = pygame.draw.circle(screen, blue, (650, even_layer_c1_y), 10, 10)
        layer_6_circ_2 = pygame.draw.circle(screen, blue, (650, even_layer_c2_y), 10, 10)
        layer_6_circ_3 = pygame.draw.circle(screen, blue, (650, even_layer_c3_y), 10, 10)
        layer_6_circ_4 = pygame.draw.circle(screen, blue, (650, even_layer_c4_y), 10, 10)
        layer_6_circ_5 = pygame.draw.circle(screen, blue, (650, even_layer_c5_y), 10, 10)
        layer_6_circ_6 = pygame.draw.circle(screen, blue, (650, even_layer_c6_y), 10, 10)

        odd_layer_c1_y -= circle_speed
        odd_layer_c2_y -= circle_speed
        odd_layer_c3_y -= circle_speed
        odd_layer_c4_y -= circle_speed
        odd_layer_c5_y -= circle_speed
        odd_layer_c6_y -= circle_speed
        even_layer_c1_y += circle_speed
        even_layer_c2_y += circle_speed
        even_layer_c3_y += circle_speed
        even_layer_c4_y += circle_speed
        even_layer_c5_y += circle_speed
        even_layer_c6_y += circle_speed

        if odd_layer_c1_y <= 0:
            odd_layer_c1_y, odd_layer_c2_y, odd_layer_c3_y, odd_layer_c4_y, odd_layer_c5_y, \
            odd_layer_c6_y = 100, 200, 300, 400, 500, 600
        if even_layer_c6_y >= 600:
            even_layer_c1_y, even_layer_c2_y, even_layer_c3_y, even_layer_c4_y, even_layer_c5_y, \
            even_layer_c6_y = 0, 100, 200, 300, 400, 500

        layer_1_c1_y = layer_3_c1_y = layer_5_c1_y = odd_layer_c1_y
        layer_1_c2_y = layer_3_c2_y = layer_5_c2_y = odd_layer_c2_y
        layer_1_c3_y = layer_3_c3_y = layer_5_c3_y = odd_layer_c3_y
        layer_1_c4_y = layer_3_c4_y = layer_5_c4_y = odd_layer_c4_y
        layer_1_c5_y = layer_3_c5_y = layer_5_c5_y = odd_layer_c5_y
        layer_1_c6_y = layer_3_c6_y = layer_5_c6_y = odd_layer_c6_y

        layer_2_c1_y = layer_4_c1_y = layer_6_c1_y = even_layer_c1_y
        layer_2_c2_y = layer_4_c2_y = layer_6_c2_y = even_layer_c2_y
        layer_2_c3_y = layer_4_c3_y = layer_6_c3_y = even_layer_c3_y
        layer_2_c4_y = layer_4_c4_y = layer_6_c4_y = even_layer_c4_y
        layer_2_c5_y = layer_4_c5_y = layer_6_c5_y = even_layer_c5_y
        layer_2_c6_y = layer_4_c6_y = layer_6_c6_y = even_layer_c6_y

        if collision(player_x, player_y, 20, 20, 150, layer_1_c1_y, 10) \
                or collision(player_x, player_y, 20, 20, 150, layer_1_c2_y, 10) \
                or collision(player_x, player_y, 20, 20, 150, layer_1_c3_y, 10) \
                or collision(player_x, player_y, 20, 20, 150, layer_1_c4_y, 10) \
                or collision(player_x, player_y, 20, 20, 150, layer_1_c5_y, 10) \
                or collision(player_x, player_y, 20, 20, 150, layer_1_c6_y, 10) \
                or collision(player_x, player_y, 20, 20, 250, layer_2_c1_y, 10) \
                or collision(player_x, player_y, 20, 20, 250, layer_2_c2_y, 10) \
                or collision(player_x, player_y, 20, 20, 250, layer_2_c3_y, 10) \
                or collision(player_x, player_y, 20, 20, 250, layer_2_c4_y, 10) \
                or collision(player_x, player_y, 20, 20, 250, layer_2_c5_y, 10) \
                or collision(player_x, player_y, 20, 20, 250, layer_2_c6_y, 10) \
                or collision(player_x, player_y, 20, 20, 350, layer_3_c1_y, 10) \
                or collision(player_x, player_y, 20, 20, 350, layer_3_c2_y, 10) \
                or collision(player_x, player_y, 20, 20, 350, layer_3_c3_y, 10) \
                or collision(player_x, player_y, 20, 20, 350, layer_3_c4_y, 10) \
                or collision(player_x, player_y, 20, 20, 350, layer_3_c5_y, 10) \
                or collision(player_x, player_y, 20, 20, 350, layer_3_c6_y, 10) \
                or collision(player_x, player_y, 20, 20, 450, layer_4_c1_y, 10) \
                or collision(player_x, player_y, 20, 20, 450, layer_4_c2_y, 10) \
                or collision(player_x, player_y, 20, 20, 450, layer_4_c3_y, 10) \
                or collision(player_x, player_y, 20, 20, 450, layer_4_c4_y, 10) \
                or collision(player_x, player_y, 20, 20, 450, layer_4_c5_y, 10) \
                or collision(player_x, player_y, 20, 20, 450, layer_4_c6_y, 10) \
                or collision(player_x, player_y, 20, 20, 550, layer_5_c1_y, 10) \
                or collision(player_x, player_y, 20, 20, 550, layer_5_c2_y, 10) \
                or collision(player_x, player_y, 20, 20, 550, layer_5_c3_y, 10) \
                or collision(player_x, player_y, 20, 20, 550, layer_5_c4_y, 10) \
                or collision(player_x, player_y, 20, 20, 550, layer_5_c5_y, 10) \
                or collision(player_x, player_y, 20, 20, 550, layer_5_c6_y, 10) \
                or collision(player_x, player_y, 20, 20, 650, layer_6_c1_y, 10) \
                or collision(player_x, player_y, 20, 20, 650, layer_6_c2_y, 10) \
                or collision(player_x, player_y, 20, 20, 650, layer_6_c3_y, 10) \
                or collision(player_x, player_y, 20, 20, 650, layer_6_c4_y, 10) \
                or collision(player_x, player_y, 20, 20, 650, layer_6_c5_y, 10) \
                or collision(player_x, player_y, 20, 20, 650, layer_6_c6_y, 10):
            screen.fill(white)
            screen.blit(normal_font.render(lose_text, True, black), (100, 275))
            pygame.display.update()
            pygame.time.wait(2000)
            exit()
    """
    elif level == 2:
        asdf
    elif level == 3:
        asdf
    elif level == 4:
        asdf
    elif level == 5:
        asdf
    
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
    """



    if player.colliderect(finish_rect):
        screen.fill(white)
        screen.blit(normal_font.render(win_text, True, black), (225, 275))
        pygame.display.update()
        pygame.time.wait(2000)
        exit()
    pygame.display.update()
    screen.fill(black)
