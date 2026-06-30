import pygame
from constants import NUMBER_OF_CELLS, CELL_SIZE
from classes.game import Game
import sys

pygame.init()
clock = pygame.time.Clock()

screen = pygame.display.set_mode(
    (NUMBER_OF_CELLS * CELL_SIZE, NUMBER_OF_CELLS * CELL_SIZE)
)

pygame.display.set_caption("Snakey")
last_move_time = pygame.time.get_ticks()
move_delay = 75  # we moving every 75 milliseconds

ai_enabled = False
direction = None

game = Game(screen=screen, game_state="start")

while game.state:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            game.state = "game over"
            sys.exit(1)

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1 or event.key == pygame.K_2:
                game.state = "playing"

                if event.key == pygame.K_1:
                    ai_enabled = False
                if event.key == pygame.K_2:
                    ai_enabled = True

            if event.key == pygame.K_RETURN:
                if game.state == "game over":
                    game.state = "start"
                    break

            if event.key == pygame.K_DOWN:
                if game.snake.direction + pygame.Vector2(0, 1) != pygame.Vector2(0, 0):
                    game.snake.direction = pygame.Vector2(0, 1)
            if event.key == pygame.K_UP:
                if game.snake.direction + pygame.Vector2(0, -1) != pygame.Vector2(0, 0):
                    game.snake.direction = pygame.Vector2(0, -1)
            if event.key == pygame.K_LEFT:
                if game.snake.direction + pygame.Vector2(-1, 0) != pygame.Vector2(0, 0):
                    game.snake.direction = pygame.Vector2(-1, 0)
            if event.key == pygame.K_RIGHT:
                if game.snake.direction + pygame.Vector2(1, 0) != pygame.Vector2(0, 0):
                    game.snake.direction = pygame.Vector2(1, 0)

    if game.state == "game over":
        game = game.game_over()

    if game.state == "start":
        game = game.start()

    if game.state == "playing":
        current_time = pygame.time.get_ticks()
        if current_time - last_move_time >= move_delay:
            if ai_enabled:
                target = pygame.Vector2(
                    game.fruit.spawn_position_x, game.fruit.spawn_position_y
                )

                route = game.bfs_locate_fruit(target)
                new_direction = None
                if route:
                    new_direction = route[1] - route[0]
                    game.snake.direction = new_direction
                else:
                    target = game.snake.body[-1]
                    route = game.bfs_locate_fruit(target)
                    if route:
                        new_direction = route[1] - route[0]
                        game.snake.direction = new_direction

            game.snake.move()
            game.update()
            last_move_time = current_time

    if game.state == "game over":
        game = game.game_over()
        current_time = 0
        last_move_time = 0

    clock.tick(60)
pygame.quit()
