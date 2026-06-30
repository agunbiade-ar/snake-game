from constants import CELL_SIZE, NUMBER_OF_CELLS
from itertools import islice

from collections import deque
from pygame import Vector2
import pygame


class Snake:
    def __init__(self, screen) -> None:
        self.spawn_position_y = screen.get_height() / (2 * CELL_SIZE)
        self.spawn_position_x = screen.get_width() / (2 * CELL_SIZE)
        self.body = deque([Vector2(self.spawn_position_x, self.spawn_position_y)])
        self.screen = screen
        self.direction = Vector2(x=1, y=0)

    def draw(self):
        color = (255, 255, 255)
        for segment in self.body:
            segment_ = pygame.Rect(
                segment.x * CELL_SIZE, segment.y * CELL_SIZE, CELL_SIZE, CELL_SIZE
            )
            pygame.draw.rect(self.screen, color, segment_)

    def move(self):
        snake_head = self.body[0]
        snake_head = snake_head + self.direction
        self.body.appendleft(snake_head)
        self.body.pop()

    def eats(self, fruit):
        snake_head = self.body[0]

        if snake_head == pygame.Vector2(fruit.spawn_position_x, fruit.spawn_position_y):
            return True
        return False

    def grow(self):
        tail = self.body[-1]
        self.body.append(tail)

    def self_collision(self):
        snake_length = len(self.body)
        if snake_length > 1:
            snake_head = self.body[0]
            snake_body = islice(self.body, 1, len(self.body))

            for segment in snake_body:
                if snake_head.x == segment.x and snake_head.y == segment.y:
                    return True
        return False

    def wall_collision(self):
        snake_head = self.body[0]
        if 0 <= snake_head.y < NUMBER_OF_CELLS and 0 <= snake_head.x < NUMBER_OF_CELLS:
            return False
        return True
