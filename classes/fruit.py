import pygame
from constants import CELL_SIZE


class Fruit:
    def __init__(self, screen, spawn_position_x, spawn_position_y):
        self.screen = screen
        self.spawn_position_y = spawn_position_y
        self.spawn_position_x = spawn_position_x

    def draw(self):
        color = (189, 90, 100)
        segment_ = pygame.Rect(
            self.spawn_position_x * CELL_SIZE,
            self.spawn_position_y * CELL_SIZE,
            CELL_SIZE,
            CELL_SIZE,
        )
        pygame.draw.rect(self.screen, color, segment_)
