import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))
from tekoaly_parannettu import TekoalyParannettu
from web_app import app, games, purge_expired_games

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def run_game_with_inputs(*inputs):
    result = subprocess.run(
        [sys.executable, str(PROJECT_ROOT / "src" / "index.py")],
        cwd=PROJECT_ROOT,
        input="\n".join(inputs) + "\n",
        capture_output=True,
        text=True,
        timeout=5,
    )

    if result.returncode != 0:
        raise AssertionError(
            f"Game exited with status {result.returncode}.\n"
            f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
        )

    return result.stdout


def improved_ai_tied_k_and_s_move():
    ai = TekoalyParannettu(10)
    for move in ("k", "k", "s", "k"):
        ai.aseta_siirto(move)

    return ai.anna_siirto()


def unknown_game_round_status():
    with app.test_client() as client:
        response = client.post(
            "/api/games/missing/round",
            json={"player_move": "k"},
        )
        return response.status_code


def deleted_game_round_status():
    games.clear()
    with app.test_client() as client:
        created = client.post("/api/games", json={"mode": "basic"})
        game_id = created.get_json()["game_id"]
        deleted = client.delete(f"/api/games/{game_id}")
        if deleted.status_code != 204:
            return deleted.status_code
        round_response = client.post(
            f"/api/games/{game_id}/round",
            json={"player_move": "k"},
        )
        return round_response.status_code


def expired_game_round_status():
    games.clear()
    with app.test_client() as client:
        created = client.post("/api/games", json={"mode": "basic"})
        game_id = created.get_json()["game_id"]
        games[game_id]["expires_at"] = 0
        purge_expired_games()
        round_response = client.post(
            f"/api/games/{game_id}/round",
            json={"player_move": "k"},
        )
        return round_response.status_code
