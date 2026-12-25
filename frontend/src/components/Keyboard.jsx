import React from "react";

const ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ".split("");

export default function Keyboard({
  correctGuesses,
  wrongGuesses,
  disabled,
  onGuess,
}) {
  const correctSet = new Set(correctGuesses);
  const wrongSet = new Set(wrongGuesses);

  return (
    <div className="keyboard-grid" role="group" aria-label="Letter keyboard">
      {ALPHABET.map((letter) => {
        const isCorrect = correctSet.has(letter);
        const isWrong = wrongSet.has(letter);
        const isUsed = isCorrect || isWrong;

        return (
          <button
            key={letter}
            type="button"
            className={`key-btn ${
              isCorrect ? "key-correct" : isWrong ? "key-wrong" : ""
            }`}
            disabled={disabled || isUsed}
            onClick={() => onGuess(letter)}
            aria-label={`Guess letter ${letter}`}
          >
            {letter}
          </button>
        );
      })}
    </div>
  );
}
