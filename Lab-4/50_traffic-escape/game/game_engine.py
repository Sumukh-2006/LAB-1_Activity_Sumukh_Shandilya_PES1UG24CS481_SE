import pygame
import random
import os
import math
from game.player import Player, LANE_W
from game.traffic import Car, make_car
from game.log import Log, LOG_LANE
from game.highscores import HighScoreManager

LANES = 8
WIDTH = LANES * LANE_W
HEIGHT = 600
FPS = 60

class GameEngine:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Traffic Escape - Frogger Style")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("monospace", 17, bold=True)
        self.hud_font = pygame.font.SysFont("monospace", 19, bold=True)
        self.big_font = pygame.font.SysFont("monospace", 42, bold=True)
        self.score_font = pygame.font.SysFont("monospace", 22, bold=True)
        self.high_score_mgr = HighScoreManager()
        self.show_leaderboard_toggle = False
        self.reset()

    def reset(self):
        # Start player on safe bottom sidewalk at lane 1 (left of canal)
        self.player = Player(start_lane=1, start_y=HEIGHT - 75)
        self.cars = []
        self.logs = []
        self.timer = 0
        self.log_timer = 0
        self.spawn_interval = 48
        self.speed = 3.2
        self.score = 0
        self.game_over = False
        self.won = False
        self.score_saved = False
        self.frame_count = 0
        self.water_offset = 0
        self.flash_timer = 0
        self.shake_timer = 0
        self.status_message = ""
        self.status_timer = 0

        # Seed initial floating logs in the River Safe Lane (LOG_LANE = 3)
        initial_log_ys = [40, 180, 330, 480]
        for y in initial_log_ys:
            self.logs.append(Log(LOG_LANE, y, direction=1, speed=2.2, length=random.randint(110, 130)))

    def is_night(self):
        # 30-second Day/Night cycle (1800 frames at 60 FPS)
        cycle_frames = 30 * FPS
        return (self.frame_count // cycle_frames) % 2 == 1

    def cycle_time_remaining(self):
        cycle_frames = 30 * FPS
        elapsed_in_cycle = self.frame_count % cycle_frames
        return math.ceil((cycle_frames - elapsed_in_cycle) / FPS)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    self.reset()
                elif event.key == pygame.K_h:
                    self.show_leaderboard_toggle = not self.show_leaderboard_toggle
        return True

    def update(self):
        if self.game_over or self.won:
            if not self.score_saved:
                final_score = self.score // 10
                if self.won:
                    final_score += 100  # Bonus for crossing safely!
                self.high_score_mgr.add_score(final_score)
                self.score_saved = True
            return

        self.frame_count += 1
        self.water_offset = (self.water_offset + 1.2) % 40

        if self.flash_timer > 0:
            self.flash_timer -= 1
        if self.shake_timer > 0:
            self.shake_timer -= 1
        if self.status_timer > 0:
            self.status_timer -= 1

        keys = pygame.key.get_pressed()
        self.player.move(keys, min_x=0, max_x=WIDTH, min_y=5, max_y=HEIGHT - 65)

        # -----------------
        # Spawn & Update Cars (Lanes 0, 1, 2 and 4, 5, 6, 7; NOT LOG_LANE)
        # -----------------
        self.timer += 1
        if self.timer >= self.spawn_interval:
            road_lanes = [l for l in range(LANES) if l != LOG_LANE]
            lane = random.choice(road_lanes)
            self.cars.append(make_car(lane, HEIGHT, self.speed))
            self.timer = 0
            self.spawn_interval = max(24, self.spawn_interval - 0.15)

        for c in self.cars:
            c.update()
            if self.player.invincible_timer == 0 and c.rect.colliderect(self.player.rect):
                # Car collision
                self.flash_timer = 15
                self.shake_timer = 10
                self.status_message = "💥 CRASHED! LOST 1 LIFE!"
                self.status_timer = 50
                self.player.hit()
                if self.player.lives <= 0:
                    self.game_over = True
                    break

        self.cars = [c for c in self.cars if not c.off_screen(HEIGHT)]

        # -----------------
        # Spawn & Update Logs in the Safe River Lane (LOG_LANE = 3)
        # -----------------
        self.log_timer += 1
        if self.log_timer >= 55:
            # Check if top of river is clear
            top_clear = all(l.rect.y > 60 for l in self.logs)
            if top_clear:
                self.logs.append(Log(LOG_LANE, -110, direction=1, speed=2.2, length=random.randint(110, 130)))
                self.log_timer = 0

        for l in self.logs:
            l.update()
        self.logs = [l for l in self.logs if not l.off_screen(HEIGHT)]

        # -----------------
        # River & Safe Lane Mechanics (Task 2)
        # -----------------
        river_min_x = LOG_LANE * LANE_W
        river_max_x = (LOG_LANE + 1) * LANE_W
        # Only in river zone between sidewalks
        in_river_lane = (self.player.rect.centerx >= river_min_x and
                         self.player.rect.centerx < river_max_x and
                         35 < self.player.rect.centery < HEIGHT - 45)

        if in_river_lane:
            # Check if standing on a log
            colliding_log = None
            for log in self.logs:
                if log.rect.colliderect(self.player.rect):
                    colliding_log = log
                    break

            if colliding_log:
                # Safe on log! Move with the log raft
                self.player.on_log = True
                self.player.rect.y += int(colliding_log.direction * colliding_log.speed)
                # Keep inside screen bounds
                self.player.rect.y = max(5, min(HEIGHT - 65, self.player.rect.y))
            else:
                # Stepped into water without a raft -> Drowned!
                self.player.on_log = False
                if self.player.invincible_timer == 0:
                    self.flash_timer = 18
                    self.shake_timer = 12
                    self.status_message = "🌊 DROWNED IN WATER! HOP ON A LOG!"
                    self.status_timer = 60
                    self.player.hit()
                    if self.player.lives <= 0:
                        self.game_over = True
        else:
            self.player.on_log = False

        # -----------------
        # Score & Win Condition
        # -----------------
        self.score += 1
        if self.score % 300 == 0:
            self.speed = min(8.5, self.speed + 0.4)

        if self.player.rect.top <= 25:
            self.won = True

    def draw(self):
        night = self.is_night()

        # Camera shake offset when hit
        ox, oy = 0, 0
        if self.shake_timer > 0:
            ox = random.randint(-4, 4)
            oy = random.randint(-4, 4)

        # Temporary display surface for camera shake
        view_surface = pygame.Surface((WIDTH, HEIGHT))

        # Base Road Color (darker at night)
        road_color = (35, 38, 45) if night else (58, 62, 68)
        view_surface.fill(road_color)

        # -----------------
        # Draw River Safe Lane (LOG_LANE = 3)
        # -----------------
        river_x = LOG_LANE * LANE_W
        water_bg = (12, 50, 95) if night else (25, 115, 185)
        water_wave = (18, 70, 130) if night else (45, 155, 230)
        canal_rect = pygame.Rect(river_x, 0, LANE_W, HEIGHT)
        pygame.draw.rect(view_surface, water_bg, canal_rect)

        # Animated water currents / ripples
        for wy in range(-40, HEIGHT + 40, 24):
            curr_y = wy + int(self.water_offset)
            pygame.draw.line(view_surface, water_wave, (river_x + 8, curr_y), (river_x + LANE_W - 8, curr_y), 3)
            pygame.draw.line(view_surface, (255, 255, 255, 40), (river_x + 16, curr_y + 4), (river_x + LANE_W - 16, curr_y + 4), 1)

        # Canal stone borders
        stone_color = (80, 85, 90) if night else (140, 145, 150)
        pygame.draw.rect(view_surface, stone_color, pygame.Rect(river_x, 0, 4, HEIGHT))
        pygame.draw.rect(view_surface, stone_color, pygame.Rect(river_x + LANE_W - 4, 0, 4, HEIGHT))

        # -----------------
        # Draw Road Lane Markings for Traffic Lanes
        # -----------------
        lane_line_color = (65, 70, 75) if night else (100, 105, 110)
        for i in range(LANES + 1):
            if i not in [LOG_LANE, LOG_LANE + 1]:
                pygame.draw.line(view_surface, lane_line_color, (i * LANE_W, 0), (i * LANE_W, HEIGHT), 2)

        stripe_color = (160, 150, 60) if night else (225, 215, 90)
        for y in range(0, HEIGHT, 60):
            for i in range(LANES):
                if i != LOG_LANE:
                    pygame.draw.rect(view_surface, stripe_color, pygame.Rect(i * LANE_W + LANE_W // 2 - 2, y, 5, 28))

        # -----------------
        # Draw Safe Sidewalks (Top Goal & Bottom Start)
        # -----------------
        sidewalk_color = (85, 75, 65) if night else (155, 140, 125)
        curb_color = (120, 110, 100) if night else (200, 190, 175)

        # Bottom sidewalk (Starting platform)
        pygame.draw.rect(view_surface, sidewalk_color, pygame.Rect(0, HEIGHT - 50, WIDTH, 50))
        pygame.draw.line(view_surface, curb_color, (0, HEIGHT - 50), (WIDTH, HEIGHT - 50), 3)

        # Top sidewalk (Goal destination)
        pygame.draw.rect(view_surface, sidewalk_color, pygame.Rect(0, 0, WIDTH, 40))
        pygame.draw.line(view_surface, curb_color, (0, 40), (WIDTH, 40), 3)

        # Draw Goal Lily-Pads / Checkered Finish Line at the top
        for fx in range(0, WIDTH, 20):
            check_col = (240, 240, 240) if (fx // 20) % 2 == 0 else (40, 160, 60)
            pygame.draw.rect(view_surface, check_col, pygame.Rect(fx, 34, 20, 6))

        # Draw Logs in Safe Lane
        for l in self.logs:
            l.draw(view_surface)

        # Draw Cars
        for c in self.cars:
            c.draw(view_surface, is_night=night)

        # Draw Player
        self.player.draw(view_surface)

        # -----------------
        # Task 4: Day/Night Cycle Lighting & Headlights
        # -----------------
        if night:
            # Ambient Darkness Surface
            darkness_layer = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            darkness_layer.fill((8, 12, 22, 210))  # Deep midnight darkness

            # Render Headlight Beams that cut through the darkness
            for c in self.cars:
                c.draw_headlight_beam(darkness_layer)

            # Player headlights
            self.player.draw_headlight_beam(darkness_layer)

            # Blit lighting overlay
            view_surface.blit(darkness_layer, (0, 0))

        # Hit Red Flash overlay
        if self.flash_timer > 0:
            flash = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
            alpha = int((self.flash_timer / 18.0) * 110)
            flash.fill((220, 30, 30, alpha))
            view_surface.blit(flash, (0, 0))

        # -----------------
        # HUD Header Bar
        # -----------------
        hud_bar = pygame.Rect(0, 0, WIDTH, 34)
        pygame.draw.rect(view_surface, (18, 20, 26), hud_bar)
        pygame.draw.line(view_surface, (60, 65, 75), (0, 34), (WIDTH, 34), 2)

        # Lives Indicator (Task 1)
        heart_symbol = "❤️ " * max(0, self.player.lives)
        if self.player.lives <= 0:
            heart_symbol = "💀 0 LIVES"
        lives_surf = self.hud_font.render(f"Lives: {heart_symbol}", True, (255, 80, 80))
        view_surface.blit(lives_surf, (8, 6))

        # Current Score & Top High Score (Task 3)
        top_score = self.high_score_mgr.get_top_score()
        score_surf = self.hud_font.render(f"Score: {self.score // 10}", True, (240, 240, 240))
        view_surface.blit(score_surf, (225, 6))

        best_surf = self.hud_font.render(f"Top: {top_score}", True, (255, 215, 0))
        view_surface.blit(best_surf, (375, 6))

        # Day/Night Badge (Task 4)
        rem_sec = self.cycle_time_remaining()
        if night:
            cycle_surf = self.hud_font.render(f"🌙 NIGHT ({rem_sec}s)", True, (110, 190, 255))
        else:
            cycle_surf = self.hud_font.render(f"☀️ DAY ({rem_sec}s)", True, (255, 210, 70))
        view_surface.blit(cycle_surf, (485, 6))

        # Status Message Toast
        if self.status_timer > 0 and self.status_message:
            toast_surf = self.font.render(self.status_message, True, (255, 230, 120))
            toast_bg = pygame.Rect(WIDTH // 2 - toast_surf.get_width() // 2 - 10, 42, toast_surf.get_width() + 20, 26)
            toast_box = pygame.Surface((toast_bg.width, toast_bg.height), pygame.SRCALPHA)
            toast_box.fill((20, 20, 20, 200))
            view_surface.blit(toast_box, (toast_bg.x, toast_bg.y))
            pygame.draw.rect(view_surface, (255, 200, 50), toast_bg, width=1, border_radius=4)
            view_surface.blit(toast_surf, (toast_bg.x + 10, 46))

        # Game Over / Win overlays
        if self.game_over:
            self._render_end_screen(view_surface, "CRASHED - GAME OVER!", (240, 60, 60))
        elif self.won:
            self._render_end_screen(view_surface, "🎉 YOU MADE IT ACROSS! 🎉", (60, 230, 90))
        elif self.show_leaderboard_toggle:
            self._render_leaderboard(view_surface)

        # Blit view surface to screen with shake offset
        self.screen.blit(view_surface, (ox, oy))
        pygame.display.flip()

    def _render_end_screen(self, surface, title_text, title_color):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((10, 12, 18, 225))
        surface.blit(overlay, (0, 0))

        # Title Banner
        title_surf = self.big_font.render(title_text, True, title_color)
        surface.blit(title_surf, (WIDTH // 2 - title_surf.get_width() // 2, 45))

        # Final Score display
        final_score = self.score // 10 + (100 if self.won else 0)
        score_msg = self.score_font.render(f"Final Score: {final_score}", True, (255, 255, 255))
        surface.blit(score_msg, (WIDTH // 2 - score_msg.get_width() // 2, 105))

        # High Scores Card (Task 3)
        self._render_leaderboard_card(surface, center_y=300)

        # Restart Instruction
        restart_surf = self.score_font.render("Press [R] to Restart", True, (255, 220, 80))
        surface.blit(restart_surf, (WIDTH // 2 - restart_surf.get_width() // 2, 530))

    def _render_leaderboard(self, surface):
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((10, 12, 18, 220))
        surface.blit(overlay, (0, 0))

        title = self.big_font.render("TOP 5 HIGH SCORES", True, (255, 215, 0))
        surface.blit(title, (WIDTH // 2 - title.get_width() // 2, 60))
        self._render_leaderboard_card(surface, center_y=290)

        sub = self.font.render("Press [H] to close leaderboard", True, (200, 200, 200))
        surface.blit(sub, (WIDTH // 2 - sub.get_width() // 2, 510))

    def _render_leaderboard_card(self, surface, center_y):
        card_w, card_h = 420, 260
        card_x = WIDTH // 2 - card_w // 2
        card_y = center_y - card_h // 2

        card_bg = pygame.Surface((card_w, card_h), pygame.SRCALPHA)
        card_bg.fill((25, 30, 42, 240))
        surface.blit(card_bg, (card_x, card_y))
        pygame.draw.rect(surface, (255, 215, 0), pygame.Rect(card_x, card_y, card_w, card_h), width=2, border_radius=8)

        # Header
        head = self.score_font.render("🏆 HALL OF FAME (TOP 5)", True, (255, 215, 0))
        surface.blit(head, (WIDTH // 2 - head.get_width() // 2, card_y + 15))
        pygame.draw.line(surface, (70, 80, 100), (card_x + 20, card_y + 48), (card_x + card_w - 20, card_y + 48), 1)

        # Entries
        scores = self.high_score_mgr.scores
        medals = ["🥇", "🥈", "🥉", " 4.", " 5."]
        for idx in range(min(5, len(scores))):
            entry = scores[idx]
            ey = card_y + 62 + idx * 36
            medal_str = medals[idx] if idx < len(medals) else f" {idx+1}."
            rank_surf = self.hud_font.render(f"{medal_str} Rank {idx+1}", True, (220, 220, 220))
            val_surf = self.hud_font.render(f"{entry['score']} pts", True, (255, 235, 120))
            date_surf = self.font.render(f"{entry.get('date', '---')}", True, (140, 150, 170))

            surface.blit(rank_surf, (card_x + 35, ey))
            surface.blit(val_surf, (card_x + 200, ey))
            surface.blit(date_surf, (card_x + 310, ey + 2))

    def run(self):
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()
