import pygame
import random

LANE_W = 80
COLORS = [
    (220, 60, 60),    # Crimson Red
    (230, 130, 30),   # Orange
    (150, 60, 190),   # Purple
    (40, 180, 90),    # Emerald Green
    (200, 180, 30),   # Gold/Yellow
    (50, 110, 220),   # Royal Blue
    (210, 70, 120),   # Hot Pink
]

class Car:
    def __init__(self, lane_idx, y, direction, speed):
        self.lane_idx = lane_idx
        self.width = 54
        self.height = 76
        lane_x = lane_idx * LANE_W
        self.rect = pygame.Rect(lane_x + (LANE_W - self.width) // 2, y, self.width, self.height)
        self.direction = direction  # 1 = downward, -1 = upward
        self.speed = speed
        self.color = random.choice(COLORS)

    def update(self):
        self.rect.y += int(self.direction * self.speed)

    def off_screen(self, height):
        return self.rect.top > height + 100 or self.rect.bottom < -100

    def draw(self, screen, is_night=False):
        # Car body with rounded corners
        pygame.draw.rect(screen, self.color, self.rect, border_radius=8)

        # Roof / shading
        roof_rect = pygame.Rect(self.rect.x + 6, self.rect.y + 16, self.rect.width - 12, self.rect.height - 32)
        roof_color = (max(0, self.color[0] - 30), max(0, self.color[1] - 30), max(0, self.color[2] - 30))
        pygame.draw.rect(screen, roof_color, roof_rect, border_radius=4)

        # Windshields (front and rear depending on direction)
        if self.direction == 1:  # Facing down
            front_win = pygame.Rect(self.rect.x + 8, self.rect.bottom - 24, self.rect.width - 16, 12)
            rear_win = pygame.Rect(self.rect.x + 8, self.rect.y + 10, self.rect.width - 16, 10)
        else:  # Facing up
            front_win = pygame.Rect(self.rect.x + 8, self.rect.y + 12, self.rect.width - 16, 12)
            rear_win = pygame.Rect(self.rect.x + 8, self.rect.bottom - 20, self.rect.width - 16, 10)

        pygame.draw.rect(screen, (180, 220, 240), front_win, border_radius=3)
        pygame.draw.rect(screen, (130, 170, 190), rear_win, border_radius=3)

        # Wheels
        for wx in [self.rect.x + 2, self.rect.right - 10]:
            for wy in [self.rect.y + 8, self.rect.bottom - 18]:
                pygame.draw.rect(screen, (25, 25, 25), pygame.Rect(wx, wy, 8, 10), border_radius=2)

        # Headlights and Taillights
        if self.direction == 1:
            # Front lights at bottom
            left_hl = (self.rect.x + 8, self.rect.bottom - 3)
            right_hl = (self.rect.right - 14, self.rect.bottom - 3)
            pygame.draw.rect(screen, (255, 255, 200), pygame.Rect(left_hl[0], left_hl[1] - 3, 6, 5), border_radius=2)
            pygame.draw.rect(screen, (255, 255, 200), pygame.Rect(right_hl[0], right_hl[1] - 3, 6, 5), border_radius=2)
            # Taillights at top
            pygame.draw.rect(screen, (220, 30, 30), pygame.Rect(self.rect.x + 8, self.rect.y, 6, 4), border_radius=1)
            pygame.draw.rect(screen, (220, 30, 30), pygame.Rect(self.rect.right - 14, self.rect.y, 6, 4), border_radius=1)
        else:
            # Front lights at top
            left_hl = (self.rect.x + 8, self.rect.y)
            right_hl = (self.rect.right - 14, self.rect.y)
            pygame.draw.rect(screen, (255, 255, 200), pygame.Rect(left_hl[0], left_hl[1], 6, 5), border_radius=2)
            pygame.draw.rect(screen, (255, 255, 200), pygame.Rect(right_hl[0], right_hl[1], 6, 5), border_radius=2)
            # Taillights at bottom
            pygame.draw.rect(screen, (220, 30, 30), pygame.Rect(self.rect.x + 8, self.rect.bottom - 4, 6, 4), border_radius=1)
            pygame.draw.rect(screen, (220, 30, 30), pygame.Rect(self.rect.right - 14, self.rect.bottom - 4, 6, 4), border_radius=1)

    def draw_headlight_beam(self, surface):
        """Draws glowing headlight cones ahead of the car for night mode."""
        beam_length = 160
        spread = 24
        if self.direction == 1:
            # Downward cone
            p1 = (self.rect.x + 6, self.rect.bottom)
            p2 = (self.rect.right - 6, self.rect.bottom)
            p3 = (self.rect.right + spread, min(surface.get_height(), self.rect.bottom + beam_length))
            p4 = (self.rect.x - spread, min(surface.get_height(), self.rect.bottom + beam_length))
        else:
            # Upward cone
            p1 = (self.rect.x + 6, self.rect.top)
            p2 = (self.rect.right - 6, self.rect.top)
            p3 = (self.rect.right + spread, max(0, self.rect.top - beam_length))
            p4 = (self.rect.x - spread, max(0, self.rect.top - beam_length))

        # Draw translucent polygon onto night surface
        pygame.draw.polygon(surface, (255, 245, 170, 75), [p1, p2, p3, p4])
        # Inner brighter core
        pygame.draw.polygon(surface, (255, 255, 220, 110), [
            ((p1[0] + p2[0]) // 2 - 8, p1[1]),
            ((p1[0] + p2[0]) // 2 + 8, p2[1]),
            ((p3[0] + p4[0]) // 2 + 15, p3[1]),
            ((p3[0] + p4[0]) // 2 - 15, p4[1])
        ])

def make_car(lane_idx, height, speed):
    direction = 1 if lane_idx % 2 == 0 else -1
    y = -100 if direction == 1 else height + 20
    return Car(lane_idx, y, direction, speed)
