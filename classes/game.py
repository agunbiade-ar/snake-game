from .snake import Snake
import pygame
from constants import NUMBER_OF_CELLS, CELL_SIZE
from .fruit import Fruit
import random
from collections import deque


class Game:
    def __init__(self, screen, game_state) -> None:
        self.screen = screen
        self.snake = Snake(screen)
        self.fruit = self.spawn_fruit()
        self.game_state = game_state
        self.font = pygame.font.SysFont("Roboto Mono", size=15)
        self.state = game_state
        self.score = 0

    def draw(self):
        self.screen.fill((0, 0, 0))
        self.snake.draw()
        self.fruit.draw()

        text_surface = self.font.render(f"{self.score}", True, (255, 255, 255))
        self.screen.blit(
            text_surface,
            ((NUMBER_OF_CELLS - 2) * CELL_SIZE, (NUMBER_OF_CELLS - 4) * CELL_SIZE),
        )
        pygame.display.flip()

    def update(self):
        is_game_over = self.snake.self_collision() or self.snake.wall_collision()

        if is_game_over:
            self.state = "game over"
        else:
            self.state = "playing"
            ate_food = self.snake.eats(fruit=self.fruit)
            if ate_food:
                self.snake.grow()
                self.score += 1
                self.fruit = self.spawn_fruit()
            self.draw()

    def generate_possible_fruit_positions(self):
        possible_fruit_positions = []

        snake_body = [(segment.x, segment.y) for segment in self.snake.body]
        for i in range(NUMBER_OF_CELLS):
            for j in range(NUMBER_OF_CELLS):
                if (i, j) not in snake_body:
                    possible_fruit_positions.append((i, j))
        return possible_fruit_positions

    def pick_fruit_position(self):
        fruit_positions = self.generate_possible_fruit_positions()
        return random.choice(fruit_positions)

    def spawn_fruit(self):
        fruit_position = self.pick_fruit_position()
        return Fruit(
            self.screen,
            spawn_position_x=fruit_position[0],
            spawn_position_y=fruit_position[1],
        )

    def display_start_screen(self):
        self.screen.fill((0, 0, 0))
        game_over_surface = self.font.render(
            "1. Play as Human", True, (255, 255, 255), (0, 0, 0)
        )
        self.screen.blit(
            game_over_surface,
            ((self.screen.get_width() / 2) - 50, (self.screen.get_height() / 2) - 35),
        )

        to_continue_surface = self.font.render(
            "2. Let AI play", True, (255, 255, 255), (0, 0, 0)
        )

        self.screen.blit(
            to_continue_surface,
            ((self.screen.get_width() / 2) - 50, (self.screen.get_height() / 2) - 10),
        )
        pygame.display.flip()

    def display_game_over_screen(self):
        self.screen.fill((0, 0, 0))
        game_over_surface = self.font.render(
            "GAME OVER", True, (255, 255, 255), (0, 0, 0)
        )
        self.screen.blit(
            game_over_surface,
            ((self.screen.get_width() / 2) - 50, self.screen.get_height() / 2),
        )

        to_continue_surface = self.font.render(
            "Press Enter to start over", True, (255, 255, 255), (0, 0, 0)
        )

        self.screen.blit(
            to_continue_surface,
            ((self.screen.get_width() / 2) - 100, (self.screen.get_height() / 2) + 20),
        )
        pygame.display.flip()

    def game_over(self):
        self.display_game_over_screen()
        game = Game(screen=self.screen, game_state="game over")
        game.snake.direction = pygame.Vector2(0, 0)
        return game

    def start(self):
        self.display_start_screen()
        game = Game(self.screen, self.state)
        return game

    def find_neighbors(self, current):
        up = current + pygame.Vector2(0, -1)
        down = current + pygame.Vector2(0, 1)
        left = current + pygame.Vector2(-1, 0)
        right = current + pygame.Vector2(1, 0)

        neighbors = []
        for n in [up, down, left, right]:
            if n not in self.snake.body:
                if self.within_bounds(n):
                    neighbors.append(n)
        return neighbors

    def within_bounds(self, el):
        if 0 <= el.x < NUMBER_OF_CELLS and 0 <= el.y < NUMBER_OF_CELLS:
            return True
        return False

    def bfs_locate_fruit(self, target):
        queue = deque()
        current = self.snake.body[0]
        route = [current]
        queue.append(route)
        visited = set()

        while queue:
            current_route = queue.popleft()
            current_position = current_route[-1]

            if current_position == target:
                return current_route

            neighbors = self.find_neighbors(current=current_position)

            for neighbor in neighbors:
                if (neighbor.x, neighbor.y) not in visited:
                    queue.append([*current_route, neighbor])
                    visited.add((neighbor.x, neighbor.y))
        return None
