# Copilot instructions

## Project commands

Run these commands from `viikko7/kivi-paperi-sakset/`:

- Set up the environment: `uv sync`
- Run the game: `uv run python src/index.py`
- Run the web UI: `uv run python src/web_app.py` (defaults to `127.0.0.1:8000`)
- Run the Robot Framework suite: `uv run robot tests/robot`
- Run all Robot Framework tests headlessly: `./run_robot_test.sh`
- Run one test: `uv run robot --test "Player-vs-player Mode Records Wins And Draws" tests/robot/cli.robot`
- Initialize browser testing (requires Node.js and npm): `uv run rfbrowser init`
- Run browser tests: `uv run robot tests/robot/web.robot`
- Run one browser test: `uv run robot --test "Improved AI Uses Player Move History" tests/robot/web.robot`

No lint command is configured.

## Architecture

- `src/index.py` is the Finnish-language command-line menu and starts each selected game.
- `KiviPaperiSakset` in `src/kivi_paperi_sakset.py` is the shared game loop. Its factory selects player-versus-player, basic-AI, or improved-AI implementations; the subclasses provide the second player's move.
- `src/web_app.py` serves the browser UI and API. Its round endpoint uses the same game implementations and `Tuomari` as the CLI; the browser client does not implement game rules.
- `Tuomari` in `src/tuomari.py` tracks wins and draws and formats the score.
- `Tekoaly` and `TekoalyParannettu` implement the basic and history-based AI strategies. The improved-AI game supplies the human player's move to its strategy after each round.

## Project conventions

- Reuse existing code as much as possible. Do not reimplement game logic; use the shared game loop, judge, and AI classes, and keep mode-specific behavior in the existing subclasses.
- Keep the user-facing interface in Finnish. The move codes are `k` (kivi), `p` (paperi), and `s` (sakset); an invalid move ends the game.
- Source modules use direct imports between files in `src/`; run the entry point with `uv run python src/index.py` from the project directory.
- If adding a feature that uses a port on macOS, do not use port `5000`; it is already in use on Macs. The web app defaults to port `8000` and accepts `KPS_HOST` and `KPS_PORT` environment variables.
