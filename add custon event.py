import pygame
import random
pygame.init()
import pygame

pygame.init()
window = pygame.display.set_mode((400, 400))
window.fill((255, 255, 255))
BLACK = (0, 20, 0)
pygame.draw.circle(window, BLACK, (300, 300), 50)
pygame.draw.circle(window, BLACK, (100, 100), 50, 3)
pygame.display.update()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()
# checking if keydown event happened or not
if event.type == pygame.KEYDOWN:
    print("A key has been pressed")

    if event.key == pygame.K_UP:
        print("Key Up has been pressed")