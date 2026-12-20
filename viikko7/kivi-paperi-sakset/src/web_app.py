import os
import time
from uuid import uuid4

from flask import Flask, jsonify, render_template, request

from kivi_paperi_sakset import KiviPaperiSakset
from tuomari import Tuomari

app = Flask(__name__, template_folder="templates", static_folder="static")
games = {}
GAME_TYPES = {"pvp": "a", "basic": "b", "improved": "c"}
MOVES = {"k", "p", "s"}
GAME_TTL_SECONDS = float(os.environ.get("KPS_GAME_TTL_SECONDS", "3600"))
MAX_ACTIVE_GAMES = int(os.environ.get("KPS_MAX_ACTIVE_GAMES", "1000"))


def purge_expired_games():
    now = time.monotonic()
    expired_ids = [
        game_id
        for game_id, game_state in games.items()
        if game_state["expires_at"] <= now
    ]
    for game_id in expired_ids:
        games.pop(game_id, None)


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/games")
def create_game():
    purge_expired_games()
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict) or payload.get("mode") not in GAME_TYPES:
        return jsonify(error="Tuntematon pelimuoto."), 400

    if len(games) >= MAX_ACTIVE_GAMES:
        return jsonify(error="Liikaa aktiivisia pelejä."), 503

    mode = payload["mode"]
    game = KiviPaperiSakset.luo_peli(GAME_TYPES[mode])
    game_id = uuid4().hex
    games[game_id] = {
        "mode": mode,
        "game": game,
        "judge": Tuomari(),
        "expires_at": time.monotonic() + GAME_TTL_SECONDS,
    }

    return jsonify(game_id=game_id, mode=mode)


@app.post("/api/games/<game_id>/round")
def play_round(game_id):
    purge_expired_games()
    game_state = games.get(game_id)
    if game_state is None:
        return jsonify(error="Peliä ei löytynyt."), 404

    game_state["expires_at"] = time.monotonic() + GAME_TTL_SECONDS

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify(error="Siirto puuttuu."), 400

    game = game_state["game"]
    judge = game_state["judge"]
    if game.peli_paattynyt(judge):
        return jsonify(error="Peli on jo päättynyt."), 409

    player_move = payload.get("player_move")
    opponent_move = payload.get("opponent_move")
    if player_move not in MOVES:
        return jsonify(error="Virheellinen siirto."), 400

    if game_state["mode"] == "pvp":
        if opponent_move not in MOVES:
            return jsonify(error="Toisen pelaajan siirto puuttuu."), 400
    elif opponent_move is not None:
        return jsonify(error="Tietokone valitsee vastustajan siirron."), 400

    opponent_move = game.pelaa_kierros(player_move, opponent_move, judge)
    game_over = game.peli_paattynyt(judge)
    winner = None
    if game_over:
        winner = (
            "player"
            if game.voittajan_nimi(judge) == "Pelaaja 1"
            else "opponent"
        )

    return jsonify(
        player_move=player_move,
        opponent_move=opponent_move,
        game_over=game_over,
        winner=winner,
        score={
            "player": judge.ekan_pisteet,
            "opponent": judge.tokan_pisteet,
            "draws": judge.tasapelit,
        },
    )


@app.delete("/api/games/<game_id>")
def delete_game(game_id):
    purge_expired_games()
    if games.pop(game_id, None) is None:
        return jsonify(error="Peliä ei löytynyt."), 404
    return "", 204


if __name__ == "__main__":
    app.run(
        host=os.environ.get("KPS_HOST", "127.0.0.1"),
        port=int(os.environ.get("KPS_PORT", "8000")),
        debug=False,
    )
