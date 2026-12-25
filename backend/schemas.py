"""Pydantic request and response schemas for the Hangman API."""

from typing import List, Literal, Optional
from pydantic import BaseModel, Field

DifficultyType = Literal["easy", "medium", "hard"]
GameStatusType = Literal["playing", "won", "lost"]


class NewGameRequest(BaseModel):
    category: Optional[str] = Field(
        default=None,
        description="Word category. Omit or pass 'Random' for a random category.",
    )
    difficulty: DifficultyType = Field(
        default="medium",
        description="Difficulty level: easy, medium, or hard.",
    )
    player_id: Optional[str] = Field(
        default=None,
        description="Optional player identifier to track score and win streak.",
    )


class GuessRequest(BaseModel):
    game_id: str = Field(..., description="Unique game identifier.")
    letter: str = Field(..., min_length=1, max_length=1, description="Single A-Z letter.")


class HintRequest(BaseModel):
    game_id: str = Field(..., description="Unique game identifier.")


class RestartRequest(BaseModel):
    game_id: str = Field(..., description="Existing game identifier to restart.")


class GameStateResponse(BaseModel):
    game_id: str
    category: str
    difficulty: DifficultyType
    masked_word: str
    word_length: int
    guessed_letters: List[str]
    correct_guesses: List[str]
    wrong_guesses: List[str]
    attempts_left: int
    max_attempts: int
    wrong_count: int
    status: GameStatusType
    hints_used: int
    hints_remaining: int
    max_hints: int
    last_hint: Optional[str] = None
    hint_clue: Optional[str] = None
    score: int
    win_streak: int
    games_played: int
    games_won: int
    secret_word: Optional[str] = None
    message: str
    last_guess_correct: Optional[bool] = None
