import pygame
import sys
pygame.init()
screen=pygame.display.set_mode((600,400))
pygame.display.set_caption("shapes")

WHITE = (255,255,255)

AQUA= (0,255,222)
RED= (255,61,61)
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(WHITE)
    
    pygame.draw.rect(screen,AQUA,(110,200,200,200))
    pygame.draw.circle(screen,RED,(150,100,),100)
    pygame.display.flip()