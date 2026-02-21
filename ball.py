import pygame
import random
import math
from constants import *


class Ball:
    def __init__(self, x=None, y=None, dx=None, dy=None, can_score=True):
        self.size = BALL_SIZE
        self.speed_multiplier = 1.0
        self.can_score = can_score
        if x is not None and y is not None:
            self.x = x
            self.y = y
            self.dx = dx if dx is not None else BALL_SPEED
            self.dy = dy if dy is not None else BALL_SPEED
            self.rect = pygame.Rect(self.x, self.y, self.size, self.size)
        else:
            self.reset()

    def reset(self):
        self.size = BALL_SIZE
        self.speed_multiplier = 1.0
        self.x = WINDOW_WIDTH // 2 - self.size // 2
        self.y = WINDOW_HEIGHT // 2 - self.size // 2
        self.rect = pygame.Rect(self.x, self.y, self.size, self.size)
        direction = random.choice([-1, 1])
        base_speed = BALL_SPEED * self.speed_multiplier
        self.dx = base_speed * direction
        self.dy = base_speed * random.choice([-1, 1])
        self.can_score = True

    def move(self, left_paddle, right_paddle):
        self.x += self.dx
        self.y += self.dy

        if self.y <= 0:
            self.y = 0
            self.dy *= -1
        elif self.y >= WINDOW_HEIGHT - self.size:
            self.y = WINDOW_HEIGHT - self.size
            self.dy *= -1

        self.rect.x = int(self.x)
        self.rect.y = int(self.y)
        self.rect.width = self.size
        self.rect.height = self.size

        # Check for paddle collisions
        if self.rect.colliderect(left_paddle.rect):
            self.handle_paddle_collision(left_paddle, 1)
        elif self.rect.colliderect(right_paddle.rect):
            self.handle_paddle_collision(right_paddle, -1)

    def handle_paddle_collision(self, paddle, direction):
        # Position correction
        if direction == 1:  # Left paddle
            self.x = paddle.rect.right
        else:  # Right paddle
            self.x = paddle.rect.left - self.size

        # Calculate relative intersect y
        # Center of paddle
        paddle_center_y = paddle.rect.centery
        # Center of ball
        ball_center_y = self.rect.centery

        # Relative intersection (-PADDLE_HEIGHT/2 to PADDLE_HEIGHT/2)
        relative_intersect_y = paddle_center_y - ball_center_y

        # Normalize to -1 to 1 range
        normalized_relative_intersect_y = relative_intersect_y / (PADDLE_HEIGHT / 2)

        # Clamp to ensure it doesn't go crazy if ball is huge or hits weirdly
        normalized_relative_intersect_y = max(
            -1, min(1, normalized_relative_intersect_y)
        )

        # Calculate bounce angle (max 75 degrees or 5*PI/12 radians)
        MAX_BOUNCE_ANGLE = 5 * math.pi / 12
        bounce_angle = normalized_relative_intersect_y * MAX_BOUNCE_ANGLE

        # Current speed magnitude
        current_speed = math.sqrt(self.dx**2 + self.dy**2)

        # Calculate new velocity components
        # Note: -sin for y because y increases downwards, so positive relative_intersect (paddle below ball)
        # means ball hit upper half. Wait.
        # If paddle_center_y > ball_center_y, ball is ABOVE paddle center.
        # relative_intersect_y is POSITIVE.
        # We want ball to go UP (negative dy).
        # standard trig: y is up. Pygame: y is down.
        # Let's trust the logic: if ball hits top, it should fly up.

        self.dx = direction * current_speed * math.cos(bounce_angle)
        self.dy = current_speed * -math.sin(bounce_angle)

        # Add paddle velocity influence
        # If paddle is moving down (positive vel), impart some downward ve
        self.dy += paddle.current_vel * 0.5
 
    def draw(self, surface):
        color = WHITE
        pygame.draw.rect(surface, color, self.rect)        

    def speed_up(self):
        self.speed_multiplier *= 1.5
        self.dx *= 1.5
        self.dy *= 1.5

    def make_big(self):
        #self.size = BALL_SIZE * 2
        self.size *= 2
        self.rect.width = self.size
        self.rect.height = self.size
