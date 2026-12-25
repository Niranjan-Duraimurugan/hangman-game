import React from "react";

export default function HangmanDrawing({ wrongCount, status }) {
  const isLost = status === "lost";
  const isWon = status === "won";

  const strokeColor = isLost
    ? "#ff3b6b"
    : isWon
      ? "#22ff99"
      : wrongCount >= 4
        ? "#ff9f43"
        : "#00f0ff";

  return (
    <div className={`hangman-card ${isLost ? "lost-glow" : isWon ? "won-glow" : ""}`}>
      <div className="hangman-header">
        <span className="panel-label">GALLOWS MONITOR</span>
        <span className={`danger-pill danger-${Math.min(wrongCount, 6)}`}>
          {wrongCount} / 6 MISTAKES
        </span>
      </div>

      <svg
        viewBox="0 0 260 240"
        className="hangman-svg"
        role="img"
        aria-label={`Hangman drawing showing ${wrongCount} of 6 wrong attempts`}
      >
        <defs>
          <filter id="neon-glow" x="-30%" y="-30%" width="160%" height="160%">
            <feGaussianBlur stdDeviation="2.5" result="blur" />
            <feMerge>
              <feMergeNode in="blur" />
              <feMergeNode in="SourceGraphic" />
            </feMerge>
          </filter>
        </defs>

        {/* Faint reference grid */}
        <g stroke="rgba(255,255,255,0.04)" strokeWidth="1">
          <line x1="20" y1="220" x2="240" y2="220" />
          <line x1="20" y1="160" x2="240" y2="160" />
          <line x1="20" y1="100" x2="240" y2="100" />
          <line x1="20" y1="40" x2="240" y2="40" />
        </g>

        <g
          fill="none"
          stroke={strokeColor}
          strokeWidth="4.5"
          strokeLinecap="round"
          strokeLinejoin="round"
          filter="url(#neon-glow)"
        >
          {/* 1. Base */}
          {wrongCount >= 1 && (
            <line x1="28" y1="215" x2="142" y2="215" className="draw-part" />
          )}

          {/* 2. Vertical pole */}
          {wrongCount >= 2 && (
            <line x1="70" y1="215" x2="70" y2="28" className="draw-part" />
          )}

          {/* 3. Horizontal pole */}
          {wrongCount >= 3 && (
            <g className="draw-part">
              <line x1="70" y1="28" x2="178" y2="28" />
              <line x1="70" y1="58" x2="102" y2="28" />
            </g>
          )}

          {/* 4. Rope */}
          {wrongCount >= 4 && (
            <line x1="178" y1="28" x2="178" y2="58" className="draw-part" />
          )}

          {/* 5. Head */}
          {wrongCount >= 5 && (
            <g className="draw-part">
              <circle cx="178" cy="78" r="20" />
              {isLost && (
                <>
                  <line x1="169" y1="72" x2="175" y2="78" strokeWidth="2.5" />
                  <line x1="175" y1="72" x2="169" y2="78" strokeWidth="2.5" />
                  <line x1="181" y1="72" x2="187" y2="78" strokeWidth="2.5" />
                  <line x1="187" y1="72" x2="181" y2="78" strokeWidth="2.5" />
                  <path d="M 171 88 Q 178 83 185 88" strokeWidth="2.5" />
                </>
              )}
            </g>
          )}

          {/* 6. Body and limbs */}
          {wrongCount >= 6 && (
            <g className="draw-part">
              {/* Torso */}
              <line x1="178" y1="98" x2="178" y2="154" />
              {/* Arms */}
              <line x1="178" y1="114" x2="150" y2="136" />
              <line x1="178" y1="114" x2="206" y2="136" />
              {/* Legs */}
              <line x1="178" y1="154" x2="154" y2="190" />
              <line x1="178" y1="154" x2="202" y2="190" />
            </g>
          )}
        </g>
      </svg>
    </div>
  );
}
