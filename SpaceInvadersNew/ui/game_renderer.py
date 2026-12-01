import pygame

from core.config import HEIGHT, TOP_SCORES_COUNT, WIDTH
from world.background import draw_background


class GameRenderer:
    """Draws the game world, player selection, HUD, and end-of-game screen."""

    def __init__(self, game):
        self.game = game

    def draw(self):
        game = self.game
        game.background_y1, game.background_y2 = draw_background(
            game.screen,
            game.background,
            game.background_y1,
            game.background_y2,
            game.background_speed,
        )
        if game.selecting_players:
            self.draw_player_selection()
            pygame.display.flip()
            return

        for player in game.active_players:
            if player.is_alive() or player.death_animation_active():
                player.draw(game.screen, game.game_time)
        for obstacle in game.obstacles:
            obstacle.draw(game.screen)
        for enemy in game.enemies:
            enemy.draw(game.screen)
        for shot in game.laser:
            game.screen.blit(shot.image, shot.rect)
        for shot in game.enemy_lasers:
            game.screen.blit(shot.image, shot.rect)
        for powerup in game.powerups:
            powerup.draw(game.screen, game.small_font)

        self.draw_hud()
        pygame.display.flip()

    def draw_player_selection(self):
        game = self.game
        title_text = game.font.render("Number of players?", True, (255, 255, 255))
        options_text = game.font.render("Press 1 or 2", True, (255, 255, 255))
        game.screen.blit(
            title_text,
            (WIDTH // 2 - title_text.get_width() // 2, HEIGHT // 2 - title_text.get_height()),
        )
        game.screen.blit(
            options_text,
            (WIDTH // 2 - options_text.get_width() // 2, HEIGHT // 2 + 10),
        )

        ranking_y = HEIGHT // 2 + 70
        ranking_title = game.font.render(f"TOP {TOP_SCORES_COUNT}", True, (255, 215, 0))
        game.screen.blit(ranking_title, (WIDTH // 2 - ranking_title.get_width() // 2, ranking_y))
        if not game.best_scores:
            empty_text = game.small_font.render("No scores yet", True, (200, 200, 200))
            game.screen.blit(
                empty_text,
                (WIDTH // 2 - empty_text.get_width() // 2, ranking_y + 40),
            )
        for position, (name, saved_score) in enumerate(game.best_scores, start=1):
            entry_text = game.small_font.render(
                f"{position}. {name}  {saved_score}",
                True,
                (255, 255, 255),
            )
            game.screen.blit(
                entry_text,
                (WIDTH // 2 - entry_text.get_width() // 2, ranking_y + 10 + position * 28),
            )

    def draw_hud(self):
        game = self.game
        score_text = game.font.render(
            f"Score: {game.score}    High Score: {game.high_score}",
            True,
            (255, 255, 255),
        )
        game.screen.blit(score_text, (10, 10))
        time_text = game.font.render(f"Time: {game.survival_time}s", True, (255, 255, 255))
        game.screen.blit(time_text, (10, 40))

        speed_label = f"Speed P1: {game.player.current_speed()}"
        if game.num_players == 2:
            speed_label += f"  P2: {game.player2.current_speed()}"
        game.screen.blit(game.font.render(speed_label, True, (255, 255, 255)), (10, 70))

        lives_y = 100
        for index, player in enumerate(game.active_players, start=1):
            lives_text = game.font.render(f"P{index} Lives: {player.lives}", True, player.color)
            game.screen.blit(lives_text, (10, lives_y))
            effects = []
            if player.speed_boost:
                effects.append(f"SPEED {(player.speed_boost_until - game.game_time) // 1000 + 1}s")
            if player.has_shield(game.game_time):
                effects.append(f"SHIELD {(player.shield_until - game.game_time) // 1000 + 1}s")
            if effects:
                effects_text = game.small_font.render("  ".join(effects), True, player.color)
                game.screen.blit(effects_text, (lives_text.get_width() + 25, lives_y + 4))
            lives_y += 30

        if game.game_over:
            self.draw_game_over()
        if game.paused:
            pause_text = game.font.render("PAUSE", True, (255, 255, 255))
            game.screen.blit(
                pause_text,
                (
                    WIDTH // 2 - pause_text.get_width() // 2,
                    HEIGHT // 2 - pause_text.get_height() // 2,
                ),
            )

    def draw_game_over(self):
        game = self.game
        game_over_text = game.font.render("Game Over", True, (255, 0, 0))
        game.screen.blit(
            game_over_text,
            (
                WIDTH // 2 - game_over_text.get_width() // 2,
                HEIGHT // 2 - game_over_text.get_height() // 2,
            ),
        )
        if game.entering_name:
            cursor = "_" if (pygame.time.get_ticks() // 500) % 2 == 0 else " "
            name_text = game.font.render(
                f"Enter your name: {game.player_name}{cursor}",
                True,
                (255, 255, 255),
            )
            game.screen.blit(
                name_text,
                (WIDTH // 2 - name_text.get_width() // 2, HEIGHT // 2 + game_over_text.get_height()),
            )
            hint_text = game.small_font.render("Press ENTER to save", True, (200, 200, 200))
            game.screen.blit(
                hint_text,
                (
                    WIDTH // 2 - hint_text.get_width() // 2,
                    HEIGHT // 2 + game_over_text.get_height() + 40,
                ),
            )
        else:
            restart_text = game.font.render("Press R to restart", True, (255, 255, 255))
            game.screen.blit(
                restart_text,
                (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + game_over_text.get_height()),
            )
