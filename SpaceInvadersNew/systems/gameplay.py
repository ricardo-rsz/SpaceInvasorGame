import pygame

from core.config import LASER_FIRE_DELAY
from entities.laser import Laser


class Gameplay:
    """Updates entities, applies collisions, and tracks scoring."""

    def __init__(self, game):
        self.game = game

    def update(self, dt):
        game = self.game
        if game.selecting_players or game.game_over or game.paused:
            return

        game.game_time += dt
        game.survival_time = game.game_time // 1000
        game.entity_spawner.spawn_entities()
        alive_players = [player for player in game.active_players if player.is_alive()]
        self.update_player_effects(alive_players)
        self.update_powerups(alive_players)
        self.update_obstacles(alive_players)
        self.update_enemies(alive_players)
        self.update_players()
        self.fire_player_lasers(alive_players)

        if not any(player.is_alive() for player in game.active_players):
            game.game_over = True
            game.entering_name = True
            game.player_name = ""

    def update_player_effects(self, alive_players):
        game = self.game
        for player in alive_players:
            if player.update_effects(game.game_time):
                game.powerup_deactivate_sound.play()

    def update_powerups(self, alive_players):
        game = self.game
        remaining_powerups = []
        for powerup in game.powerups:
            powerup.move()
            collector = next(
                (player for player in alive_players if player.rect.colliderect(powerup.rect)),
                None,
            )
            if collector:
                powerup.apply(collector, game.game_time)
                game.powerup_activate_sound.play()
            elif not powerup.is_off_screen():
                remaining_powerups.append(powerup)
        game.powerups = remaining_powerups

    def update_obstacles(self, alive_players):
        game = self.game
        for obstacle in game.obstacles:
            obstacle.move()
            for player in alive_players:
                if pygame.sprite.collide_mask(player, obstacle) and player.take_hit(game.game_time):
                    game.player_explosion_sound.play()

        game.laser.update()
        remaining_obstacles = []
        for obstacle in game.obstacles:
            hit_by_laser = False
            for shot in game.laser.sprites():
                if pygame.sprite.collide_mask(shot, obstacle):
                    shot.kill()
                    hit_by_laser = True
                    game.meteor_explosion_sound.play()
                    remaining_obstacles.extend(obstacle.split())
                    self.add_score(2)
                    break
            if not hit_by_laser and not obstacle.is_off_screen():
                remaining_obstacles.append(obstacle)
            elif not hit_by_laser:
                self.add_score(2)
        game.obstacles = remaining_obstacles

    def update_enemies(self, alive_players):
        game = self.game
        for enemy in game.enemies:
            enemy.move()
            if enemy.should_fire(game.game_time):
                game.enemy_lasers.add(enemy.fire())
                game.laser_sound.play()

        game.enemy_lasers.update()
        for shot in game.enemy_lasers.sprites():
            for player in alive_players:
                if pygame.sprite.collide_mask(shot, player):
                    shot.kill()
                    if player.take_hit(game.game_time):
                        game.player_explosion_sound.play()
                    break

        remaining_enemies = []
        for enemy in game.enemies:
            hit_by_laser = False
            for shot in game.laser.sprites():
                if pygame.sprite.collide_mask(shot, enemy):
                    shot.kill()
                    hit_by_laser = True
                    game.meteor_explosion_sound.play()
                    self.add_score(3)
                    break
            if not hit_by_laser and not enemy.is_off_screen():
                remaining_enemies.append(enemy)
        game.enemies = remaining_enemies

    def update_players(self):
        game = self.game
        if game.player.is_alive():
            game.player.moveArrows()
        if game.num_players == 2 and game.player2.is_alive():
            game.player2.moveWASD()

    def fire_player_lasers(self, alive_players):
        game = self.game
        for player in alive_players:
            if game.game_time - game.last_laser_fire_times[player] >= LASER_FIRE_DELAY:
                game.laser.add(Laser(player.rect.centerx, player.rect.top))
                game.laser_sound.play()
                game.last_laser_fire_times[player] = game.game_time

    def add_score(self, points):
        self.game.score += points
        self.game.high_score = max(self.game.high_score, self.game.score)
