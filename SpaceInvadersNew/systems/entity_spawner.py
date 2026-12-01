from core.config import (
    ENEMY_SPAWN_DELAY,
    MIN_SPAWN_OBSTACLE_DELAY,
    POINTS_PER_DIFFICULTY_LEVEL,
    POWERUP_SPAWN_DELAY,
    SPAWN_DELAY_DECREASE,
    SPAWN_OBSTACLE_DELAY,
)
from entities.enemy import Enemy
from entities.obstacle import Obstacle
from entities.powerup import PowerUp


class EntitySpawner:
    """Creates obstacles, enemies, and power-ups on their existing schedules."""

    def __init__(self, game):
        self.game = game

    def spawn_entities(self):
        game = self.game
        difficulty_level = game.score // POINTS_PER_DIFFICULTY_LEVEL
        spawn_delay = max(
            MIN_SPAWN_OBSTACLE_DELAY,
            SPAWN_OBSTACLE_DELAY - difficulty_level * SPAWN_DELAY_DECREASE,
        )
        if game.game_time - game.last_obstacle_spawn_time > spawn_delay:
            game.obstacles.append(Obstacle())
            game.last_obstacle_spawn_time = game.game_time
        if game.game_time - game.last_enemy_spawn_time > ENEMY_SPAWN_DELAY:
            game.enemies.append(Enemy())
            game.last_enemy_spawn_time = game.game_time
        if game.game_time - game.last_powerup_spawn_time > POWERUP_SPAWN_DELAY:
            game.powerups.append(PowerUp())
            game.last_powerup_spawn_time = game.game_time
