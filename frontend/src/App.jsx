import React, { useCallback, useEffect, useRef, useState } from "react";
import {
  fetchCategories,
  requestHint,
  restartGame,
  startNewGame,
  submitGuess,
} from "./api";
import GameOverlay from "./components/GameOverlay";
import HangmanDrawing from "./components/HangmanDrawing";
import Keyboard from "./components/Keyboard";
import StatsBar from "./components/StatsBar";
import WordDisplay from "./components/WordDisplay";
import { soundEffects } from "./utils/sound";

const DEFAULT_CATEGORIES = [
  "Programming",
  "Technology",
  "Animals",
  "Sports",
  "Countries",
  "General Knowledge",
];

function getOrCreatePlayerId() {
  const key = "hangman_player_id";
  let id = localStorage.getItem(key);
  if (!id) {
    id = `player_${Math.random().toString(36).slice(2, 10)}`;
    localStorage.setItem(key, id);
  }
  return id;
}

export default function App() {
  const playerIdRef = useRef(getOrCreatePlayerId());

  const [categories, setCategories] = useState(DEFAULT_CATEGORIES);
  const [selectedCategory, setSelectedCategory] = useState("Random");
  const [selectedDifficulty, setSelectedDifficulty] = useState("medium");
  const [game, setGame] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [soundEnabled, setSoundEnabled] = useState(true);

  const handleNewGame = useCallback(
    async (categoryOverride, difficultyOverride) => {
      const category = categoryOverride ?? selectedCategory;
      const difficulty = difficultyOverride ?? selectedDifficulty;
      setLoading(true);
      setError("");
      try {
        const data = await startNewGame({
          category,
          difficulty,
          playerId: playerIdRef.current,
        });
        setGame(data);
      } catch (err) {
        setError(
          err?.response?.data?.detail ||
            "Could not connect to the FastAPI backend. Make sure it is running on http://127.0.0.1:8000."
        );
      } finally {
        setLoading(false);
      }
    },
    [selectedCategory, selectedDifficulty]
  );

  useEffect(() => {
    fetchCategories()
      .then((data) => {
        if (Array.isArray(data?.categories) && data.categories.length > 0) {
          setCategories(data.categories);
        }
      })
      .catch(() => {
        // Fallback to default categories if initial options call fails
      });
    handleNewGame("Random", "medium");
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const handleGuess = useCallback(
    async (rawLetter) => {
      if (!game || game.status !== "playing" || loading) return;
      const letter = rawLetter.toUpperCase();
      if (game.guessed_letters.includes(letter)) return;

      setLoading(true);
      setError("");
      try {
        const updated = await submitGuess({
          gameId: game.game_id,
          letter,
        });
        setGame(updated);

        if (updated.status === "won") {
          soundEffects.win(soundEnabled);
        } else if (updated.status === "lost") {
          soundEffects.lose(soundEnabled);
        } else if (updated.last_guess_correct) {
          soundEffects.correct(soundEnabled);
        } else {
          soundEffects.wrong(soundEnabled);
        }
      } catch (err) {
        setError(err?.response?.data?.detail || "Failed to submit guess.");
      } finally {
        setLoading(false);
      }
    },
    [game, loading, soundEnabled]
  );

  const handleHint = async () => {
    if (!game || game.status !== "playing" || loading || game.hints_remaining <= 0) {
      return;
    }
    setLoading(true);
    setError("");
    try {
      const updated = await requestHint(game.game_id);
      setGame(updated);
      if (updated.status === "won") {
        soundEffects.win(soundEnabled);
      } else {
        soundEffects.hint(soundEnabled);
      }
    } catch (err) {
      setError(err?.response?.data?.detail || "Failed to get hint.");
    } finally {
      setLoading(false);
    }
  };

  const handleRestart = async () => {
    if (!game || loading) return;
    setLoading(true);
    setError("");
    try {
      const updated = await restartGame(game.game_id);
      setGame(updated);
    } catch (err) {
      setError(err?.response?.data?.detail || "Failed to restart game.");
    } finally {
      setLoading(false);
    }
  };

  // Physical keyboard support (A-Z)
  useEffect(() => {
    const onKeyDown = (e) => {
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      const tag = e.target?.tagName?.toLowerCase();
      if (tag === "input" || tag === "select" || tag === "textarea") return;

      const key = e.key.toUpperCase();
      if (/^[A-Z]$/.test(key)) {
        handleGuess(key);
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [handleGuess]);

  return (
    <div className="app-shell">
      <div className="bg-orb orb-1" aria-hidden="true" />
      <div className="bg-orb orb-2" aria-hidden="true" />

      <header className="top-bar">
        <div className="brand">
          <h1 className="game-title">HANGMAN</h1>
          <span className="game-subtitle">NEON WORD ARENA</span>
        </div>

        <div className="controls-bar">
          <select
            className="select-control"
            value={selectedCategory}
            onChange={(e) => setSelectedCategory(e.target.value)}
            aria-label="Select category"
          >
            <option value="Random">Random Category</option>
            {categories.map((cat) => (
              <option key={cat} value={cat}>
                {cat}
              </option>
            ))}
          </select>

          <select
            className="select-control"
            value={selectedDifficulty}
            onChange={(e) => setSelectedDifficulty(e.target.value)}
            aria-label="Select difficulty"
          >
            <option value="easy">Easy</option>
            <option value="medium">Medium</option>
            <option value="hard">Hard</option>
          </select>

          <button
            type="button"
            className="btn btn-primary"
            onClick={() => handleNewGame(selectedCategory, selectedDifficulty)}
            disabled={loading}
          >
            New Game
          </button>

          <button
            type="button"
            className="btn btn-secondary"
            onClick={handleRestart}
            disabled={!game || loading}
          >
            Restart
          </button>

          <button
            type="button"
            className="btn btn-icon"
            onClick={() => setSoundEnabled((prev) => !prev)}
            aria-label={soundEnabled ? "Mute sound effects" : "Enable sound effects"}
            title={soundEnabled ? "Sound On" : "Sound Off"}
          >
            {soundEnabled ? "🔊" : "🔇"}
          </button>
        </div>
      </header>

      {error && (
        <div className="error-banner" role="alert">
          <span>⚠ {error}</span>
          <button
            type="button"
            className="error-dismiss"
            onClick={() => setError("")}
            aria-label="Dismiss error"
          >
            ✕
          </button>
        </div>
      )}

      <StatsBar game={game} />

      <main className="arena-grid">
        <section className="left-panel">
          <HangmanDrawing
            wrongCount={game?.wrong_count ?? 0}
            status={game?.status ?? "playing"}
          />
        </section>

        <section className="right-panel">
          <div className="play-card">
            <div className="play-card-top">
              <span className="panel-label">
                DECODE THE SECRET WORD ({game?.word_length ?? 0} LETTERS)
              </span>
              <button
                type="button"
                className="btn btn-hint"
                onClick={handleHint}
                disabled={
                  !game ||
                  game.status !== "playing" ||
                  game.hints_remaining <= 0 ||
                  loading
                }
              >
                💡 Hint ({game?.hints_remaining ?? 0} left)
              </button>
            </div>

            {game?.hint_clue && (
              <div className="hint-banner">
                <strong>Clue:</strong> {game.hint_clue}
                {game.last_hint && (
                  <span className="hint-chip">Revealed: {game.last_hint}</span>
                )}
              </div>
            )}

            <WordDisplay
              maskedWord={game?.masked_word}
              secretWord={game?.secret_word}
              status={game?.status}
            />

            <p className="status-message">
              {game?.message || "Starting a new game..."}
            </p>

            <GameOverlay
              status={game?.status}
              secretWord={game?.secret_word}
              message={game?.message}
              onPlayAgain={() => handleNewGame(selectedCategory, selectedDifficulty)}
              onRestart={handleRestart}
              loading={loading}
            />

            <div className="guess-history">
              <div className="guess-box guess-box-correct">
                <span className="guess-box-title">CORRECT GUESSES</span>
                <div className="guess-pills">
                  {game?.correct_guesses?.length ? (
                    game.correct_guesses.map((ch) => (
                      <span key={ch} className="pill pill-correct">
                        {ch}
                      </span>
                    ))
                  ) : (
                    <span className="pill-empty">None yet</span>
                  )}
                </div>
              </div>

              <div className="guess-box guess-box-wrong">
                <span className="guess-box-title">WRONG GUESSES</span>
                <div className="guess-pills">
                  {game?.wrong_guesses?.length ? (
                    game.wrong_guesses.map((ch) => (
                      <span key={ch} className="pill pill-wrong">
                        {ch}
                      </span>
                    ))
                  ) : (
                    <span className="pill-empty">None yet</span>
                  )}
                </div>
              </div>
            </div>

            <Keyboard
              correctGuesses={game?.correct_guesses ?? []}
              wrongGuesses={game?.wrong_guesses ?? []}
              disabled={!game || game.status !== "playing" || loading}
              onGuess={handleGuess}
            />

            <p className="keyboard-tip">
              Tip: Type A–Z on your physical keyboard or tap the keys above.
            </p>
          </div>
        </section>
      </main>
    </div>
  );
}
