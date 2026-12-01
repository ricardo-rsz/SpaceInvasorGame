# CLAUDE.md

## Idioma

- **Código, nombres de variables, funciones, clases y comentarios del código: en inglés.**
- **Comunicación con Claude (respuestas, explicaciones y mensajes en el chat): en español.**

## Proyecto

Juego en Python con Pygame. Punto de entrada: `main.py`.

- `core/game.py`: inicialización, estado compartido, bucle y coordinación.
- `core/config.py`: constantes del juego (tamaño de ventana, FPS, colores y velocidades).
- `systems/input_handler.py`: selección de jugadores, entrada de nombre y controles.
- `systems/entity_spawner.py`: creación temporizada de entidades.
- `systems/gameplay.py`: actualizaciones, colisiones y puntuación.
- `ui/game_renderer.py`: dibujo del juego, HUD, selección y fin de partida.
- `entities/`: clases `Player`, `Enemy`, `Laser`, `Obstacle` y `PowerUp`.
- `world/background.py`: fondo desplazable.
- `resources/assets.py`: carga y caché de imágenes y sonidos.
- `resources/game_assets/`: recursos gráficos y de audio.
- `data/scores.py`: lectura y guardado de récords.
- `data/scores.txt`: puntuaciones locales (ignorado por Git).

## Ejecución

```bash
pip install pygame
python main.py
```

## Convenciones

- Seguir PEP 8 en el código nuevo.
- Las constantes configurables van en `core/config.py`.
- Cada clase del juego en su propio módulo.

## Flujo de trabajo: retos

- Cada reto se implementa en **un único commit**.
- Cada reto añade su propia subsección `### Reto N — <título>` en la sección `## Retos` del `README.md`, explicando qué se ha hecho y cómo.
