import pygame

SPEED = 5
LANE_W = 80

class Player:
    def __init__(self, start_lane=1, start_y=520):
        self.width = 44
        self.height = 58
        self.start_lane = start_lane
        self.start_x = start_lane * LANE_W + (LANE_W - self.width) // 2
        self.start_y = start_y
        self.rect = pygame.Rect(self.start_x, self.start_y, self.width, self.height)
        self.color = (50, 160, 240)
        self.lane_cooldown = 0
        self.lives = 3
        self.invincible_timer = 0
        self.on_log = False

    def reset_position(self):
        self.rect.x = self.start_x
        self.rect.y = self.start_y
        self.lane_cooldown = 0
        self.invincible_timer = 90  # 1.5 seconds of invulnerability
        self.on_log = False

    def hit(self):
        """Called when hit by a car or drowning. Decreases life and respawns if lives remain."""
        if self.invincible_timer > 0:
            return False
        self.lives -= 1
        self.reset_position()
        return True

    def move(self, keys, min_x, max_x, min_y=5, max_y=540):
        # Countdown lane cooldown
        if self.lane_cooldown > 0:
            self.lane_cooldown -= 1

        # Horizontal movement (lane switching with discrete step)
        dx = 0
        if self.lane_cooldown == 0:
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                dx = -LANE_W
            elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                dx = LANE_W
            if dx != 0:
                nx = max(min_x, min(max_x - self.rect.width, self.rect.x + dx))
                if nx != self.rect.x:
                    self.rect.x = nx
                    self.lane_cooldown = 11

        # Vertical movement (smooth and independent from lane cooldown)
        dy = 0
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            dy = -SPEED
        elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dy = SPEED

        if dy != 0:
            self.rect.y = max(min_y, min(max_y, self.rect.y + dy))

        # Countdown invulnerability
        if self.invincible_timer > 0:
            self.invincible_timer -= 1

    def draw(self, screen):
        # Flicker when invulnerable
        if self.invincible_timer > 0 and (self.invincible_timer // 6) % 2 == 1:
            return

        # Main vehicle body
        pygame.draw.rect(screen, self.color, self.rect, border_radius=8)

        # Vehicle roof
        roof = pygame.Rect(self.rect.x + 6, self.rect.y + 14, self.rect.width - 12, self.rect.height - 28)
        pygame.draw.rect(screen, (30, 110, 190), roof, border_radius=4)

        # Front windshield (facing up)
        front_windshield = pygame.Rect(self.rect.x + 7, self.rect.y + 8, self.rect.width - 14, 10)
        pygame.draw.rect(screen, (200, 240, 255), front_windshield, border_radius=3)

        # Rear windshield
        rear_windshield = pygame.Rect(self.rect.x + 7, self.rect.bottom - 16, self.rect.width - 14, 8)
        pygame.draw.rect(screen, (160, 210, 230), rear_windshield, border_radius=2)

        # Wheels
        for wx in [self.rect.x + 2, self.rect.right - 9]:
            for wy in [self.rect.y + 6, self.rect.bottom - 16]:
                pygame.draw.rect(screen, (25, 25, 25), pygame.Rect(wx, wy, 7, 10), border_radius=2)

        # Front headlights (yellow glow)
        pygame.draw.rect(screen, (255, 255, 180), pygame.Rect(self.rect.x + 5, self.rect.y, 6, 4), border_radius=2)
        pygame.draw.rect(screen, (255, 255, 180), pygame.Rect(self.rect.right - 11, self.rect.y, 6, 4), border_radius=2)

        # Rear taillights (red)
        pygame.draw.rect(screen, (230, 40, 40), pygame.Rect(self.rect.x + 5, self.rect.bottom - 4, 6, 3), border_radius=1)
        pygame.draw.rect(screen, (230, 40, 40), pygame.Rect(self.rect.right - 11, self.rect.bottom - 4, 6, 3), border_radius=1)

    def draw_headlight_beam(self, surface):
        """Draws player headlights pointing upward into the dark."""
        beam_len = 140
        spread = 22
        p1 = (self.rect.x + 5, self.rect.top)
        p2 = (self.rect.right - 5, self.rect.top)
        p3 = (self.rect.right + spread, max(0, self.rect.top - beam_len))
        p4 = (self.rect.x - spread, max(0, self.rect.top - beam_len))

        pygame.draw.polygon(surface, (255, 255, 200, 85), [p1, p2, p3, p4])
        # Bright center
        pygame.draw.polygon(surface, (255, 255, 230, 130), [
            ((p1[0] + p2[0]) // 2 - 6, p1[1]),
            ((p1[0] + p2[0]) // 2 + 6, p2[1]),
            ((p3[0] + p4[0]) // 2 + 12, p3[1]),
            ((p3[0] + p4[0]) // 2 - 12, p4[1])
        ])
