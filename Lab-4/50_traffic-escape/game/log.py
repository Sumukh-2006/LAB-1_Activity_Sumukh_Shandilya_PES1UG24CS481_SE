import pygame
import random

LANE_W = 80
LOG_LANE = 3  # Lane index 3 is the dedicated safe river/canal lane

class Log:
    def __init__(self, lane_idx, y, direction=1, speed=2.5, length=120):
        self.lane_idx = lane_idx
        lane_x = lane_idx * LANE_W
        self.width = 54
        self.height = length
        self.rect = pygame.Rect(lane_x + (LANE_W - self.width) // 2, y, self.width, self.height)
        self.direction = direction  # 1 = downward, -1 = upward
        self.speed = speed
        self.color = (139, 69, 19)
        self.bark_color = (101, 50, 15)
        self.plank_color = (160, 82, 45)

    def update(self):
        self.rect.y += int(self.direction * self.speed)

    def off_screen(self, height):
        return self.rect.top > height + 120 or self.rect.bottom < -120

    def draw(self, screen):
        # Draw wooden log / raft with planks and wood grain
        # Base log rectangle
        pygame.draw.rect(screen, self.bark_color, self.rect, border_radius=10)
        inner_rect = pygame.Rect(self.rect.x + 3, self.rect.y + 3, self.rect.width - 6, self.rect.height - 6)
        pygame.draw.rect(screen, self.color, inner_rect, border_radius=8)

        # Horizontal wood grain / planks
        for py in range(self.rect.y + 15, self.rect.bottom - 10, 22):
            pygame.draw.line(screen, self.bark_color, (self.rect.x + 4, py), (self.rect.right - 4, py), 2)
            pygame.draw.line(screen, (180, 100, 50), (self.rect.x + 6, py + 2), (self.rect.right - 6, py + 2), 1)

        # Ropes / ties on top and bottom of raft
        for ry in [self.rect.y + 12, self.rect.bottom - 16]:
            pygame.draw.rect(screen, (218, 165, 32), pygame.Rect(self.rect.x + 2, ry, self.rect.width - 4, 4), border_radius=2)

        # Subtle highlight along the left side
        pygame.draw.line(screen, (185, 115, 65), (self.rect.x + 4, self.rect.y + 8), (self.rect.x + 4, self.rect.bottom - 8), 2)
