import pygame
import random
from constants import *


class Bonus:
    def __init__(self, image=None, bonus_type=None):
        self.x = random.randint(100, WINDOW_WIDTH - 100)
        self.y = random.randint(50, WINDOW_HEIGHT - 50)
        self.type = (
            bonus_type if bonus_type else random.choice(["SPEED", "MULTI", "BIG"])
        )
        self.rect = pygame.Rect(self.x, self.y, BONUS_SIZE, BONUS_SIZE)
        self.image = image
        if self.image:
            self.image = pygame.transform.scale(self.image, (BONUS_SIZE, BONUS_SIZE))

    def draw(self, surface):
        if self.image:
            surface.blit(self.image, self.rect)
        else:
            if self.type == "SPEED":
                color = RED
            elif self.type == "MULTI":
                color = GREEN
            elif self.type == "BIG":
                color = BLUE
            else:
                color = YELLOW
            pygame.draw.rect(surface, color, self.rect)
