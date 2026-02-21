import pygame
import random
from constants import *
from paddle import Paddle
from ball import Ball
from bonus import Bonus


def main():
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Pong")
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 74)

    # Load Sprite Sheet
    try:
        sprite_sheet = pygame.image.load(SPRITE_SHEET_PATH).convert_alpha()
        # Define sprite regions based on analysis
        # Paddle 1 & 2
        p1_img = sprite_sheet.subsurface(pygame.Rect(324, 64, 136, 518))
        p2_img = sprite_sheet.subsurface(pygame.Rect(571, 65, 111, 517))
        # Bonus Images
        bonus_imgs = {
            "BIG": sprite_sheet.subsurface(pygame.Rect(396, 684, 235, 237)),
            "MULTI": sprite_sheet.subsurface(pygame.Rect(656, 690, 230, 233)),
            "SPEED": sprite_sheet.subsurface(pygame.Rect(151, 693, 226, 228)),
        }
    except (pygame.error, FileNotFoundError) as e:
        print(f"Could not load sprite sheet: {e}")
        p1_img = None
        p2_img = None
        bonus_imgs = {"SPEED": None, "MULTI": None, "BIG": None}

    left_paddle = Paddle(30, WINDOW_HEIGHT // 2 - PADDLE_HEIGHT // 2, image=p1_img)
    right_paddle = Paddle(
        WINDOW_WIDTH - 30 - PADDLE_WIDTH,
        WINDOW_HEIGHT // 2 - PADDLE_HEIGHT // 2,
        image=p2_img,
    )

    # Initialize balls list with one ball
    balls = [Ball()]
    bonuses = []
    # Initialize spawn timer
    last_bonus_spawn_time = pygame.time.get_ticks()

    left_score = 0
    right_score = 0
    game_over = False

    running = True
    while running:
        current_time = pygame.time.get_ticks()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        if not game_over:
            keys = pygame.key.get_pressed()

            left_up = bool(keys[pygame.K_w])
            left_down = bool(keys[pygame.K_s])
            right_up = bool(keys[pygame.K_UP])
            right_down = bool(keys[pygame.K_DOWN])

            left_paddle.move(left_up, left_down)
            right_paddle.move(right_up, right_down)

            # Bonus spawning logic
            if current_time - last_bonus_spawn_time > BONUS_SPAWN_INTERVAL:
                b_type = random.choice(["SPEED", "MULTI", "BIG"])
                bonuses.append(Bonus(image=bonus_imgs[b_type], bonus_type=b_type))
                last_bonus_spawn_time = current_time

            # Move and update all balls
            score_occurred = False
            new_balls_to_add = []
            balls_to_remove = []

            # Iterate over a copy of the list to allow modification of the original list or safe appending
            for ball in balls[:]:
                ball.move(left_paddle, right_paddle)

                # Check collision with bonuses
                # Iterate over a copy of bonuses to allow removal
                for bonus in bonuses[:]:
                    if ball.rect.colliderect(bonus.rect):
                        if bonus.type == "SPEED":
                            ball.speed_up()
                        elif bonus.type == "BIG":
                            ball.make_big()
                        elif bonus.type == "MULTI":
                            # Create 2 new balls with slightly different velocities
                            # Use current ball's position and velocity
                            new_ball1 = Ball(
                                ball.x, ball.y, ball.dx, -ball.dy, can_score=False
                            )
                            new_ball2 = Ball(
                                ball.x, ball.y, -ball.dx, ball.dy, can_score=False
                            )
                            new_balls_to_add.append(new_ball1)
                            new_balls_to_add.append(new_ball2)

                        if bonus in bonuses:
                            bonuses.remove(bonus)

                if ball.x < 0:
                    if ball.can_score:
                        right_score += 1
                        score_occurred = True
                        break  # End round immediately
                    else:
                        balls_to_remove.append(ball)
                elif ball.x > WINDOW_WIDTH:
                    if ball.can_score:
                        left_score += 1
                        score_occurred = True
                        break  # End round immediately
                    else:
                        balls_to_remove.append(ball)

            balls.extend(new_balls_to_add)
            for b in balls_to_remove:
                if b in balls:
                    balls.remove(b)

            if score_occurred:
                balls = [Ball()]  # Reset to single ball
                bonuses = []  # Clear bonuses
                last_bonus_spawn_time = current_time  # Reset timer

            if left_score >= WINNING_SCORE or right_score >= WINNING_SCORE:
                game_over = True

        screen.fill(BLACK)
        left_paddle.draw(screen)
        right_paddle.draw(screen)

        for ball in balls:
            ball.draw(screen)

        for bonus in bonuses:
            bonus.draw(screen)

        left_text = font.render(str(left_score), True, WHITE)
        right_text = font.render(str(right_score), True, WHITE)
        screen.blit(left_text, (WINDOW_WIDTH // 4, 50))
        screen.blit(right_text, (WINDOW_WIDTH * 3 // 4, 50))

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
