import React from "react";

export default function StatsBar({ game }) {
  if (!game) return null;

  const winRate =
    game.games_played > 0
      ? Math.round((game.games_won / game.games_played) * 100)
      : 0;

  return (
    <div className="stats-grid">
      <div className="stat-card">
        <span className="stat-label">CATEGORY</span>
        <span className="stat-value accent-cyan">{game.category}</span>
      </div>
      <div className="stat-card">
        <span className="stat-label">DIFFICULTY</span>
        <span className={`stat-value diff-${game.difficulty}`}>
          {game.difficulty.toUpperCase()}
        </span>
      </div>
      <div className="stat-card">
        <span className="stat-label">ATTEMPTS LEFT</span>
        <span
          className={`stat-value ${
            game.attempts_left <= 2 ? "accent-red" : "accent-green"
          }`}
        >
          {game.attempts_left} / {game.max_attempts}
        </span>
      </div>
      <div className="stat-card">
        <span className="stat-label">SCORE</span>
        <span className="stat-value accent-gold">{game.score}</span>
      </div>
      <div className="stat-card">
        <span className="stat-label">WIN STREAK</span>
        <span className="stat-value accent-purple">{game.win_streak} 🔥</span>
      </div>
      <div className="stat-card">
        <span className="stat-label">RECORD</span>
        <span className="stat-value">
          {game.games_won}/{game.games_played} ({winRate}%)
        </span>
      </div>
    </div>
  );
}
