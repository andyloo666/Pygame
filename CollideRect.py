import pygame
pygame.init()

# the colors, and the width and height of the screen
green = (0, 255, 0)
blue = (0, 0, 255)
pink = (255, 0, 225)
black = (0, 0, 0)
width = 850
height = 650

# box coordinates at the beginning
box_x = 415
box_y = 500

# booleans, which I will use later, in the KEYUP portion
move_left = False
move_right = False
move_up = False
move_down = False

# setting the screen and clock
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()

while True:
    # 30 fps
    MidRect = pygame.Rect(325, 285, 200, 80)
    pygame.draw.rect(screen, green, MidRect)
    clock.tick(30)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        # scanning if any keys are DOWN
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                # making the booleans true, as the key is down, so we want to move in the specified direction
                move_left = True
            if event.key == pygame.K_RIGHT:
                move_right = True
            if event.key == pygame.K_UP:
                move_up = True
            if event.key == pygame.K_DOWN:
                move_down = True
        # checking to see when the key is pressed UP again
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
        box_x -= 5
    if move_right:
        box_x += 5
    if move_up:
        box_y -= 5
    if move_down:
        box_y += 5
    # making the box, and then drawing it
    rect = pygame.Rect(box_x, box_y, 20, 20)
    pygame.draw.rect(screen, pink, rect)
    # seeing if the two rectangles are colliding or not
    if rect.colliderect(MidRect):
        pygame.draw.rect(screen, blue, MidRect)
        pygame.draw.rect(screen, pink, rect)
    else:
        pygame.draw.rect(screen, green, MidRect)
    # of course, you have to update the screen, and then fill it with black
    pygame.display.update()
    screen.fill(black)
    # then it goes back to the beginning of the while loop
