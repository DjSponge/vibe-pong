import pygame
from constants import *


class Paddle:
    def __init__(self, x, y, image=None):
        self.x = x
        self.y = y
        self.width = PADDLE_WIDTH
        self.height = PADDLE_HEIGHT
        self.rect = pygame.Rect(x, y, self.width, self.height)
        self.current_vel = 0
        self.image = image
        if self.image:
            self.image = pygame.transform.scale(self.image, (self.width, self.height))

    def move(self, up, down):
        self.current_vel = 0
        if up and down:
            return
        if up and self.y > 0:
            self.y -= PADDLE_SPEED
            self.current_vel = -PADDLE_SPEED
        if down and self.y < WINDOW_HEIGHT - self.height:
            self.y += PADDLE_SPEED
            self.current_vel = PADDLE_SPEED
        self.rect.y = int(self.y)

    def draw(self, surface):
        if self.image:
            surface.blit(self.image, self.rect)
        else:
            pygame.draw.rect(surface, WHITE, self.rect)
