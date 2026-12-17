# Copilot instructions

## Project commands

Run these commands from `viikko7/kivi-paperi-sakset/`:

- Set up the environment: `uv sync`
- Run the game: `uv run python src/index.py`
- Run the Robot Framework suite: `uv run robot tests/robot`
- Run one test: `uv run robot --test "Player-vs-player Mode Records Wins And Draws" tests/robot/cli.robot`

No lint command is configured.

## Architecture

- `src/index.py` is the Finnish-language command-line menu and starts each selected game.
- `KiviPaperiSakset` in `src/kivi_paperi_sakset.py` is the shared game loop. Its factory selects player-versus-player, basic-AI, or improved-AI implementations; the subclasses provide the second player's move.
- `Tuomari` in `src/tuomari.py` tracks wins and draws and formats the score.
- `Tekoaly` and `TekoalyParannettu` implement the basic and history-based AI strategies. The improved-AI game supplies the human player's move to its strategy after each round.

## Project conventions

- Reuse existing code as much as possible. Do not reimplement game logic; use the shared game loop, judge, and AI classes, and keep mode-specific behavior in the existing subclasses.
- Keep the user-facing interface in Finnish. The move codes are `k` (kivi), `p` (paperi), and `s` (sakset); an invalid move ends the game.
- Source modules use direct imports between files in `src/`; run the entry point with `uv run python src/index.py` from the project directory.
- If adding a feature that uses a port on macOS, do not use port `5000`; it is already in use on Macs.
