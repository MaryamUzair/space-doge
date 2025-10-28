import random
import time
import pygame
import sys

cl = pygame.time.Clock()
pygame.init()

screen_width = 400
screen_height = 400
exit = True
lives = 3 

spaceship_height = 50
spaceship_weght = 30
spaceship_Y = screen_height - spaceship_height
spaceship_X = 200
spaceship_speed = 3

window = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Space Collider Game")

font = pygame.font.SysFont(None, 30) 

big_space_ship = pygame.image.load("spaceship.png").convert_alpha()
space_ship = pygame.transform.scale(big_space_ship, (spaceship_weght, spaceship_height))

asteroid_img_big = pygame.image.load("asteroid.png").convert_alpha()
asteroid_img = pygame.transform.scale(asteroid_img_big, (50, 50))

class asteroid:
    def __init__(self, x, y, img):
        self.x = x
        self.y = y
        self.img = img

    def move(self):
        self.y += 1

    def draw(self):
        window.blit(self.img, (self.x, self.y))

asteroid_list = []

while exit:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and spaceship_X > 0:
        spaceship_X -= spaceship_speed

    if keys[pygame.K_RIGHT] and spaceship_X < screen_width - spaceship_weght:
        spaceship_X += spaceship_speed

    space_ship_rect = pygame.Rect(spaceship_X, spaceship_Y, space_ship.get_width(), space_ship.get_height())

    window.fill((0, 0, 0))
    window.blit(space_ship, (spaceship_X, spaceship_Y))


    lives_text = font.render(f"Lives: {lives}", True, (255, 255, 255))
    window.blit(lives_text, (10, 10))

    v = random.randint(1, 50)
    if v < 3:
        x_pos = random.randint(0, screen_width - 50)
        ast = asteroid(x_pos, -50, asteroid_img)
        asteroid_list.append(ast)

    for i in asteroid_list[:]:
        i.move()
        i.draw()
        asteroid_rect = pygame.Rect(i.x, i.y, i.img.get_width(), i.img.get_height())

        if space_ship_rect.colliderect(asteroid_rect):
            asteroid_list.remove(i)  
            lives -= 1  
            if lives <= 0:
                exit = False
                time.sleep(2)
                pygame.quit()
                sys.exit()

    cl.tick(50)
    pygame.display.update()