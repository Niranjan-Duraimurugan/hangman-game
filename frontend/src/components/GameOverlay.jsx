import React from "react";

export default function GameOverlay({
  status,
  secretWord,
  message,
  onPlayAgain,
  onRestart,
  loading,
}) {
  if (status !== "won" && status !== "lost") return null;

  const isWin = status === "won";

  return (
    <div className={`result-banner ${isWin ? "banner-win" : "banner-lose"}`}>
      {isWin && (
        <div className="confetti-burst" aria-hidden="true">
          <span>★</span>
          <span>✦</span>
          <span>◆</span>
          <span>★</span>
          <span>✦</span>
          <span>◆</span>
        </div>
      )}

      <div className="result-content">
        <h2 className="result-title">{isWin ? "YOU WIN!" : "GAME OVER"}</h2>
        <p className="result-subtitle">{message}</p>
        {!isWin && secretWord && (
          <p className="revealed-answer">
            Secret Word: <strong>{secretWord}</strong>
          </p>
        )}
      </div>

      <div className="result-actions">
        {isWin ? (
          <button
            type="button"
            className="btn btn-primary"
            onClick={onPlayAgain}
            disabled={loading}
          >
            Play Again
          </button>
        ) : (
          <button
            type="button"
            className="btn btn-danger"
            onClick={onRestart}
            disabled={loading}
          >
            Restart
          </button>
        )}
      </div>
    </div>
  );
}
