"""FastAPI application and REST API routes for the Hangman game."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from game import GameManager
from schemas import (
    GameStateResponse,
    GuessRequest,
    HintRequest,
    NewGameRequest,
    RestartRequest,
)
from words import CATEGORIES, DIFFICULTIES

app = FastAPI(
    title="Hangman Word Guessing Game API",
    description="REST API for a full-featured Hangman game with categories, difficulty levels, hints, and score tracking.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

manager = GameManager()


@app.get("/")
def root():
    return {
        "message": "Hangman Word Guessing Game API is running.",
        "docs": "/docs",
    }


@app.get("/api/categories")
def get_options():
    return {
        "categories": CATEGORIES,
        "difficulties": DIFFICULTIES,
    }


@app.post("/api/game/new", response_model=GameStateResponse)
def start_new_game(payload: NewGameRequest = NewGameRequest()):
    return manager.create_game(
        category=payload.category,
        difficulty=payload.difficulty,
        player_id=payload.player_id,
    )


@app.post("/api/game/guess", response_model=GameStateResponse)
def submit_guess(payload: GuessRequest):
    return manager.make_guess(game_id=payload.game_id, letter=payload.letter)


@app.get("/api/game/{game_id}", response_model=GameStateResponse)
def get_game_state(game_id: str):
    return manager.get_game(game_id=game_id)


@app.post("/api/game/hint", response_model=GameStateResponse)
def get_hint(payload: HintRequest):
    return manager.use_hint(game_id=payload.game_id)


@app.post("/api/game/restart", response_model=GameStateResponse)
def restart_game(payload: RestartRequest):
    return manager.restart_game(game_id=payload.game_id)
