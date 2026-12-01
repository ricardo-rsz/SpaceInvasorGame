import pygame

from core.config import (
    DEFAULT_PLAYER_NAME,
    MAX_NAME_LENGTH,
    PLAYER_SPEED_STEP,
)
from data.scores import save_score, top_scores


class InputHandler:
    """Dispatches keyboard and window events to the game state."""

    def __init__(self, game):
        self.game = game

    def handle_events(self):
        game = self.game
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game.running = False
            elif game.selecting_players:
                self.handle_player_selection(event)
            elif game.entering_name:
                self.handle_name_entry(event)
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE and not game.game_over:
                game.paused = not game.paused
            elif event.type == pygame.KEYDOWN and not game.game_over and not game.paused:
                self.handle_game_key(event)
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r and game.game_over:
                game.restart()

    def handle_player_selection(self, event):
        game = self.game
        if event.type != pygame.KEYDOWN or event.unicode not in ("1", "2"):
            return
        game.num_players = int(event.unicode)
        game.active_players = [game.player, game.player2] if game.num_players == 2 else [game.player]
        game.selecting_players = False
        game.game_time = 0
        game.last_obstacle_spawn_time = 0
        game.last_enemy_spawn_time = 0
        game.last_powerup_spawn_time = 0

    def handle_name_entry(self, event):
        game = self.game
        if event.type != pygame.KEYDOWN:
            return
        if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
            save_score(game.player_name.strip() or DEFAULT_PLAYER_NAME, game.score)
            game.best_scores = top_scores()
            game.entering_name = False
        elif event.key == pygame.K_BACKSPACE:
            game.player_name = game.player_name[:-1]
        elif (
            event.unicode.isprintable()
            and event.unicode not in ("", ";")
            and len(game.player_name) < MAX_NAME_LENGTH
        ):
            game.player_name += event.unicode

    def handle_game_key(self, event):
        game = self.game
        if event.key in (pygame.K_PLUS, pygame.K_KP_PLUS) or event.unicode == "+":
            game.player.change_speed(PLAYER_SPEED_STEP)
            game.player2.change_speed(PLAYER_SPEED_STEP)
        elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS) or event.unicode == "-":
            game.player.change_speed(-PLAYER_SPEED_STEP)
            game.player2.change_speed(-PLAYER_SPEED_STEP)
