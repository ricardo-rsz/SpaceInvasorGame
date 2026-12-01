import pygame

from core.config import *
from data.scores import top_scores
from entities.player import Player
from resources.assets import load_image, load_sound
from systems.entity_spawner import EntitySpawner
from systems.gameplay import Gameplay
from systems.input_handler import InputHandler
from ui.game_renderer import GameRenderer


class Game:
    """Owns the game state and coordinates the game loop."""

    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Moving Player Game")
        self.clock = pygame.time.Clock()
        self.background = pygame.transform.scale(load_image(BACKGROUND_IMAGE, WIDTH), (WIDTH, HEIGHT))

        self.laser_sound = load_sound(LASER_SOUND)
        self.meteor_explosion_sound = load_sound(METEOR_EXPLOSION_SOUND)
        self.player_explosion_sound = load_sound(PLAYER_EXPLOSION_SOUND)
        self.powerup_activate_sound = load_sound(POWERUP_ACTIVATE_SOUND)
        self.powerup_deactivate_sound = load_sound(POWERUP_DEACTIVATE_SOUND)

        self.player = Player(375, 530)
        self.player2 = Player(445, 530, PLAYER_COLOR2, 2, PLAYER2_IMAGE, DAMAGE_PLAYER_IMAGE2)
        self.active_players = []
        self.num_players = 1

        self.obstacles = []
        self.enemies = []
        self.powerups = []
        self.laser = pygame.sprite.Group()
        self.enemy_lasers = pygame.sprite.Group()
        self.last_laser_fire_times = {
            self.player: -LASER_FIRE_DELAY,
            self.player2: -LASER_FIRE_DELAY,
        }

        self.selecting_players = True
        self.game_over = False
        self.paused = False
        self.entering_name = False
        self.player_name = ""
        self.running = True

        self.game_time = 0
        self.last_obstacle_spawn_time = 0
        self.last_enemy_spawn_time = 0
        self.last_powerup_spawn_time = 0
        self.survival_time = 0
        self.background_y1 = 0
        self.background_y2 = -HEIGHT
        self.background_speed = 5

        self.score = 0
        self.best_scores = top_scores()
        self.high_score = self.best_scores[0][1] if self.best_scores else 0
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 26)

        self.input_handler = InputHandler(self)
        self.entity_spawner = EntitySpawner(self)
        self.gameplay = Gameplay(self)
        self.renderer = GameRenderer(self)

    def run(self):
        """Run the game until the window is closed."""
        try:
            while self.running:
                dt = self.clock.tick(FPS)
                self.input_handler.handle_events()
                self.gameplay.update(dt)
                self.renderer.draw()
        finally:
            pygame.quit()

    def restart(self):
        self.score = 0
        self.obstacles = []
        self.enemies = []
        self.powerups = []
        self.laser.empty()
        self.enemy_lasers.empty()
        self.last_laser_fire_times = {
            self.player: -LASER_FIRE_DELAY,
            self.player2: -LASER_FIRE_DELAY,
        }
        for each_player in (self.player, self.player2):
            each_player.reset_position()
            each_player.reset_lives()
            each_player.reset_effects()
        self.player.reset_speed()
        self.survival_time = 0
        self.game_over = False
        self.entering_name = False
        self.selecting_players = True
