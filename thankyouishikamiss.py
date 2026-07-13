import pygame
pygame.init()
screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("My first game screen")
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
font = pygame.font.SysFont("Arial", 32)
text = font.render("THANK YOU ISHIKA MISS!", True, BLACK)
text_rect = text.get_rect(center=(320, 100))
rect_width, rect_height = 200, 100
rect_x = 640 // 2 - rect_width // 2
rect_y = 480 // 2 - rect_height // 2
rectangle = pygame.Rect(rect_x, rect_y, rect_width, rect_height)
clock = pygame.time.Clock()
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    screen.fill(WHITE)
    pygame.draw.rect(screen, RED, rectangle)
    screen.blit(text, text_rect)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()