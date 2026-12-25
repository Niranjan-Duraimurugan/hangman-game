"""Core Hangman game state and logic."""

from dataclasses import dataclass, field
import random
from typing import Dict, List, Optional
import uuid

from fastapi import HTTPException

from schemas import DifficultyType, GameStateResponse, GameStatusType
from words import CATEGORIES, DIFFICULTIES, WORD_BANK

MAX_ATTEMPTS = 6
MAX_HINTS = 2

DIFFICULTY_BASE_POINTS: Dict[str, int] = {
    "easy": 100,
    "medium": 150,
    "hard": 220,
}


@dataclass
class PlayerStats:
    score: int = 0
    win_streak: int = 0
    games_played: int = 0
    games_won: int = 0


@dataclass
class HangmanGame:
    game_id: str
    player_id: str
    category: str
    difficulty: DifficultyType
    secret_word: str
    clue: str
    guessed_letters: List[str] = field(default_factory=list)
    correct_guesses: List[str] = field(default_factory=list)
    wrong_guesses: List[str] = field(default_factory=list)
    attempts_left: int = MAX_ATTEMPTS
    status: GameStatusType = "playing"
    hints_used: int = 0
    last_hint: Optional[str] = None
    hint_clue: Optional[str] = None
    last_guess_correct: Optional[bool] = None

    def masked_word(self) -> str:
        return " ".join(
            ch if ch in self.correct_guesses else "_" for ch in self.secret_word
        )

    def is_word_complete(self) -> bool:
        return all(ch in self.correct_guesses for ch in self.secret_word)


class GameManager:
    """Manages active Hangman games and per-player statistics."""

    def __init__(self) -> None:
        self._games: Dict[str, HangmanGame] = {}
        self._players: Dict[str, PlayerStats] = {}

    def _get_or_create_player(self, player_id: Optional[str]) -> tuple[str, PlayerStats]:
        pid = (player_id or "default").strip() or "default"
        if pid not in self._players:
            self._players[pid] = PlayerStats()
        return pid, self._players[pid]

    def _pick_word(
        self,
        category: Optional[str],
        difficulty: DifficultyType,
        exclude_word: Optional[str] = None,
    ) -> tuple[str, str, str]:
        if difficulty not in DIFFICULTIES:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid difficulty '{difficulty}'. Choose from {DIFFICULTIES}.",
            )

        if category and category.lower() not in ("all", "random"):
            matched = next(
                (c for c in CATEGORIES if c.lower() == category.strip().lower()),
                None,
            )
            if not matched:
                raise HTTPException(
                    status_code=400,
                    detail=f"Invalid category '{category}'. Choose from {CATEGORIES}.",
                )
            chosen_category = matched
        else:
            chosen_category = random.choice(CATEGORIES)

        candidates = WORD_BANK[chosen_category][difficulty]
        if exclude_word and len(candidates) > 1:
            filtered = [item for item in candidates if item[0] != exclude_word]
            if filtered:
                candidates = filtered

        word, clue = random.choice(candidates)
        return chosen_category, word, clue

    def _to_response(self, game: HangmanGame, message: str) -> GameStateResponse:
        stats = self._players.get(game.player_id, PlayerStats())
        expose_secret = game.status in ("won", "lost")
        return GameStateResponse(
            game_id=game.game_id,
            category=game.category,
            difficulty=game.difficulty,
            masked_word=game.masked_word(),
            word_length=len(game.secret_word),
            guessed_letters=list(game.guessed_letters),
            correct_guesses=list(game.correct_guesses),
            wrong_guesses=list(game.wrong_guesses),
            attempts_left=game.attempts_left,
            max_attempts=MAX_ATTEMPTS,
            wrong_count=MAX_ATTEMPTS - game.attempts_left,
            status=game.status,
            hints_used=game.hints_used,
            hints_remaining=MAX_HINTS - game.hints_used,
            max_hints=MAX_HINTS,
            last_hint=game.last_hint,
            hint_clue=game.hint_clue,
            score=stats.score,
            win_streak=stats.win_streak,
            games_played=stats.games_played,
            games_won=stats.games_won,
            secret_word=game.secret_word if expose_secret else None,
            message=message,
            last_guess_correct=game.last_guess_correct,
        )

    def _get_game_or_404(self, game_id: str) -> HangmanGame:
        game = self._games.get(game_id)
        if not game:
            raise HTTPException(status_code=404, detail="Game not found.")
        return game

    def _award_win(self, game: HangmanGame) -> int:
        stats = self._players[game.player_id]
        base = DIFFICULTY_BASE_POINTS.get(game.difficulty, 150)
        attempt_bonus = game.attempts_left * 15
        hint_penalty = game.hints_used * 20
        streak_bonus = stats.win_streak * 25
        earned = max(25, base + attempt_bonus + streak_bonus - hint_penalty)
        stats.score += earned
        stats.win_streak += 1
        stats.games_played += 1
        stats.games_won += 1
        return earned

    def _record_loss(self, game: HangmanGame) -> None:
        stats = self._players[game.player_id]
        stats.win_streak = 0
        stats.games_played += 1

    def create_game(
        self,
        category: Optional[str] = None,
        difficulty: DifficultyType = "medium",
        player_id: Optional[str] = None,
    ) -> GameStateResponse:
        pid, _ = self._get_or_create_player(player_id)
        chosen_category, word, clue = self._pick_word(category, difficulty)
        game_id = str(uuid.uuid4())
        game = HangmanGame(
            game_id=game_id,
            player_id=pid,
            category=chosen_category,
            difficulty=difficulty,
            secret_word=word,
            clue=clue,
        )
        self._games[game_id] = game
        return self._to_response(
            game, f"New {difficulty} game started in {chosen_category}!"
        )

    def get_game(self, game_id: str) -> GameStateResponse:
        game = self._get_game_or_404(game_id)
        return self._to_response(game, "Game state retrieved.")

    def make_guess(self, game_id: str, letter: str) -> GameStateResponse:
        game = self._get_game_or_404(game_id)
        if game.status != "playing":
            raise HTTPException(
                status_code=400,
                detail=f"Game is already over ({game.status}). Start a new game or restart.",
            )

        letter = letter.strip().upper()
        if len(letter) != 1 or not letter.isalpha() or not letter.isascii():
            raise HTTPException(
                status_code=400,
                detail="Invalid input. Please enter a single A-Z letter.",
            )

        if letter in game.guessed_letters:
            raise HTTPException(
                status_code=400,
                detail=f"Letter '{letter}' has already been guessed.",
            )

        game.guessed_letters.append(letter)

        if letter in game.secret_word:
            game.correct_guesses.append(letter)
            game.last_guess_correct = True
            if game.is_word_complete():
                game.status = "won"
                earned = self._award_win(game)
                return self._to_response(
                    game, f"YOU WIN! '{game.secret_word}' solved (+{earned} pts)!"
                )
            return self._to_response(game, f"Nice! '{letter}' is in the word.")

        game.wrong_guesses.append(letter)
        game.attempts_left = max(0, game.attempts_left - 1)
        game.last_guess_correct = False

        if game.attempts_left == 0:
            game.status = "lost"
            self._record_loss(game)
            return self._to_response(
                game, f"GAME OVER! The word was '{game.secret_word}'."
            )

        return self._to_response(
            game,
            f"Oops! '{letter}' is not in the word. {game.attempts_left} attempts left.",
        )

    def use_hint(self, game_id: str) -> GameStateResponse:
        game = self._get_game_or_404(game_id)
        if game.status != "playing":
            raise HTTPException(
                status_code=400,
                detail="Cannot use a hint after the game has ended.",
            )

        if game.hints_used >= MAX_HINTS:
            raise HTTPException(
                status_code=400,
                detail=f"Maximum of {MAX_HINTS} hints per game reached.",
            )

        unguessed = [
            ch for ch in dict.fromkeys(game.secret_word) if ch not in game.correct_guesses
        ]
        if not unguessed:
            raise HTTPException(status_code=400, detail="No letters left to reveal.")

        revealed = random.choice(unguessed)
        game.guessed_letters.append(revealed)
        game.correct_guesses.append(revealed)
        game.hints_used += 1
        game.last_hint = revealed
        game.hint_clue = game.clue
        game.last_guess_correct = True

        if game.is_word_complete():
            game.status = "won"
            earned = self._award_win(game)
            return self._to_response(
                game,
                f"Hint revealed '{revealed}' — YOU WIN! (+{earned} pts)",
            )

        return self._to_response(
            game,
            f"Hint used! Revealed '{revealed}'. Clue: {game.clue}",
        )

    def restart_game(self, game_id: str) -> GameStateResponse:
        game = self._get_game_or_404(game_id)
        _, new_word, new_clue = self._pick_word(
            game.category, game.difficulty, exclude_word=game.secret_word
        )
        game.secret_word = new_word
        game.clue = new_clue
        game.guessed_letters = []
        game.correct_guesses = []
        game.wrong_guesses = []
        game.attempts_left = MAX_ATTEMPTS
        game.status = "playing"
        game.hints_used = 0
        game.last_hint = None
        game.hint_clue = None
        game.last_guess_correct = None

        return self._to_response(
            game, f"Game restarted in {game.category} ({game.difficulty})!"
        )
