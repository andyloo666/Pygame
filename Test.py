import pygame
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Moving Sprite')
pygame.display.flip()
red = (255, 0, 0)
blue = (0, 0, 255)
black = (0, 0, 0)
width = 800
height = 600
player_x = 50
player_y = 50
player_x_change = 0
player_y_change = 0
while True:
    speed = 5
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                player_x_change = -speed
            if event.key == pygame.K_d:
                player_x_change = speed
            if event.key == pygame.K_w:
                player_y_change = -speed
            if event.key == pygame.K_s:
                player_y_change = speed
        elif event.type == pygame.KEYUP:
            player_x_change = 0
            player_y_change = 0
    player_x += player_x_change
    player_y += player_y_change
    layer_1_circle_1 = pygame.draw.circle(screen, blue, (150, 10), 10, 10)
    pygame.display.update()
    screen.fill(black)