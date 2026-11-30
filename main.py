import pygame
pygame.init()
# initialize some colors
green = (0, 255, 0)
pink = (235, 52, 225)
black = (0, 0, 0)
# width and height of the screen
width = 1000
height = 800
# the coordinates for the 2 boxes
box_1_x = 100
box_1_y = 350
box_2_x = 900
box_2_y = 450
# setting the display
screen = pygame.display.set_mode((width, height))
clock = pygame.time.Clock()
while True:
    # the fps
    clock.tick(45)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
    # DO STUFF
    rect_1 = pygame.Rect(box_1_x, box_1_y, 20, 20)
    pygame.draw.rect(screen, green, rect_1)
    # move to the right one step
    box_1_x += 1

    rect_2 = pygame.Rect(box_2_x, box_2_y, 20, 20)
    pygame.draw.rect(screen, pink, rect_2)
    # move to the left one step
    box_2_x -= 1
    pygame.display.update()
    screen.fill(black)
