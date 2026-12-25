import React from "react";

export default function WordDisplay({ maskedWord, secretWord, status }) {
  const letters =
    status === "lost" && secretWord
      ? secretWord.split("")
      : (maskedWord || "").split(" ").filter(Boolean);

  const revealedSet = new Set(
    (maskedWord || "").split(" ").filter((ch) => ch && ch !== "_")
  );

  return (
    <div className="word-display" aria-label="Word to guess">
      {letters.map((char, idx) => {
        const isBlank = char === "_";
        const isMissedReveal = status === "lost" && !revealedSet.has(char);

        return (
          <div
            key={`${idx}-${char}`}
            className={`letter-slot ${
              isBlank
                ? "slot-blank"
                : isMissedReveal
                  ? "slot-missed"
                  : status === "won"
                    ? "slot-won"
                    : "slot-revealed"
            }`}
          >
            <span>{isBlank ? "" : char}</span>
          </div>
        );
      })}
    </div>
  );
}
