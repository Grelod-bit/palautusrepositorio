const menuScreen = document.querySelector("#menu-screen");
const gameScreen = document.querySelector("#game-screen");
const gameTitle = document.querySelector("#game-title");
const turnPrompt = document.querySelector("#turn-prompt");
const errorMessage = document.querySelector("#error-message");
const gameResult = document.querySelector("#game-result");
const opponentMove = document.querySelector('[data-testid="opponent-move"]');
const playerOneScore = document.querySelector('[data-testid="score-player-one"]');
const playerTwoScore = document.querySelector('[data-testid="score-player-two"]');
const drawCount = document.querySelector('[data-testid="draw-count"]');
const playerTwoLabel = document.querySelector("#player-two-label");
const moveButtons = [...document.querySelectorAll("[data-move]")];
const games = {
    pvp: { title: "Ihminen vastaan ihminen", secondPlayer: "Pelaaja 2" },
    basic: { title: "Perus-tekoälyä vastaan", secondPlayer: "Tietokone" },
    improved: { title: "Parannettua tekoälyä vastaan", secondPlayer: "Parannettu tekoäly" },
};
const moveNames = { k: "kivi", p: "paperi", s: "sakset" };

let activeGameId = null;
let activeMode = null;
let firstPlayerMove = null;
let gameFinished = false;
let returnToMenuTimer = null;

async function requestJson(url, options = {}) {
    const response = await fetch(url, {
        ...options,
        headers: { "Content-Type": "application/json", ...options.headers },
    });
    const data = response.status === 204 ? {} : await response.json();
    if (!response.ok) {
        throw new Error(data.error || "Pyyntöä ei voitu käsitellä.");
    }
    return data;
}

function showError(message) {
    errorMessage.textContent = message;
    errorMessage.hidden = false;
}

function clearError() {
    errorMessage.textContent = "";
    errorMessage.hidden = true;
}

function cancelReturnToMenuTimer() {
    if (returnToMenuTimer !== null) {
        clearTimeout(returnToMenuTimer);
        returnToMenuTimer = null;
    }
}

function showMenu() {
    cancelReturnToMenuTimer();
    activeGameId = null;
    activeMode = null;
    firstPlayerMove = null;
    gameFinished = false;
    gameScreen.hidden = true;
    menuScreen.hidden = false;
    clearError();
}

async function startGame(mode) {
    cancelReturnToMenuTimer();
    clearError();
    try {
        const game = await requestJson("/api/games", {
            method: "POST",
            body: JSON.stringify({ mode }),
        });
        activeGameId = game.game_id;
        activeMode = game.mode;
        firstPlayerMove = null;
        gameFinished = false;
        gameTitle.textContent = games[activeMode].title;
        playerTwoLabel.textContent = games[activeMode].secondPlayer;
        turnPrompt.textContent = activeMode === "pvp"
            ? "Pelaaja 1 valitsee siirron"
            : "Sinä valitset siirron";
        playerOneScore.textContent = "0";
        playerTwoScore.textContent = "0";
        drawCount.textContent = "0";
        opponentMove.textContent = "—";
        gameResult.textContent = "";
        gameResult.hidden = true;
        moveButtons.forEach((button) => {
            button.disabled = false;
        });
        menuScreen.hidden = true;
        gameScreen.hidden = false;
    } catch (error) {
        showError(error.message);
    }
}

async function submitRound(playerMove, secondPlayerMove = null) {
    moveButtons.forEach((button) => {
        button.disabled = true;
    });
    clearError();
    try {
        const result = await requestJson(`/api/games/${activeGameId}/round`, {
            method: "POST",
            body: JSON.stringify({
                player_move: playerMove,
                opponent_move: secondPlayerMove,
            }),
        });
        opponentMove.textContent = moveNames[result.opponent_move];
        playerOneScore.textContent = result.score.player;
        playerTwoScore.textContent = result.score.opponent;
        drawCount.textContent = result.score.draws;
        firstPlayerMove = null;
        gameFinished = result.game_over;
        if (gameFinished) {
            const winner = result.winner === "player"
                ? "Pelaaja 1"
                : games[activeMode].secondPlayer;
            gameResult.textContent = `Peli päättyi! ${winner} voitti.`;
            gameResult.hidden = false;
            returnToMenuTimer = setTimeout(() => {
                returnToMenuTimer = null;
                returnToMenu();
            }, 3000);
        } else {
            turnPrompt.textContent = activeMode === "pvp"
                ? "Pelaaja 1 valitsee siirron"
                : "Sinä valitset siirron";
        }
    } catch (error) {
        showError(error.message);
        if (activeMode === "pvp" && firstPlayerMove) {
            turnPrompt.textContent = "Pelaaja 2 valitsee siirron";
        }
    } finally {
        moveButtons.forEach((button) => {
            button.disabled = gameFinished;
        });
    }
}

async function selectMove(move) {
    if (gameFinished) {
        return;
    }

    if (activeMode === "pvp" && firstPlayerMove === null) {
        firstPlayerMove = move;
        turnPrompt.textContent = "Pelaaja 2 valitsee siirron";
        return;
    }

    if (activeMode === "pvp") {
        await submitRound(firstPlayerMove, move);
    } else {
        await submitRound(move);
    }
}

async function returnToMenu() {
    cancelReturnToMenuTimer();
    if (activeGameId) {
        try {
            await requestJson(`/api/games/${activeGameId}`, { method: "DELETE" });
        } catch (error) {
            showError(error.message);
            return;
        }
    }
    showMenu();
}

document.querySelectorAll("[data-mode]").forEach((button) => {
    button.addEventListener("click", () => startGame(button.dataset.mode));
});

moveButtons.forEach((button) => {
    button.addEventListener("click", () => selectMove(button.dataset.move));
});

document.querySelector('[data-testid="back-to-menu"]').addEventListener("click", returnToMenu);
