# HANGMAN — Neon Word Arena

A full-stack Hangman Word Guessing Game built with **Python FastAPI** (backend) and **React.js + Vite** (frontend).

## Features

- **6 Word Categories**: Programming, Technology, Animals, Sports, Countries, General Knowledge
- **3 Difficulty Levels**: Easy, Medium, Hard
- **6-Stage Animated SVG Hangman Drawing**: Base, vertical pole, horizontal pole, rope, head, body & limbs
- **Dual Input**: On-screen interactive A–Z keyboard + physical keyboard support
- **Hint System**: Up to 2 hints per game (reveals an unguessed letter and displays a clue)
- **Score & Win Streak Tracking**: Per-player score, win streak, and win/loss record
- **Sound Effects**: Web Audio API sound effects with mute toggle
- **Secure Backend State**: Secret words remain hidden on the backend until the game is won or lost

## Project Structure

```text
hangman-game/
│
├── backend/
│   ├── main.py
│   ├── game.py
│   ├── words.py
│   ├── schemas.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── GameOverlay.jsx
│   │   │   ├── HangmanDrawing.jsx
│   │   │   ├── Keyboard.jsx
│   │   │   ├── StatsBar.jsx
│   │   │   └── WordDisplay.jsx
│   │   ├── utils/
│   │   │   └── sound.js
│   │   ├── api.js
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

## API Endpoints

- `POST /api/game/new` — Start a new game
- `POST /api/game/guess` — Submit a letter guess
- `GET /api/game/{game_id}` — Retrieve current game state
- `POST /api/game/hint` — Use a hint (max 2 per game)
- `POST /api/game/restart` — Restart an existing game
- `GET /api/categories` — List available categories and difficulties

## Running the Application

### 1. Start the Backend (FastAPI)

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

- Backend URL: `http://127.0.0.1:8000`
- Swagger API Docs: `http://127.0.0.1:8000/docs`

### 2. Start the Frontend (React + Vite)

```bash
cd frontend
npm install
npm run dev
```

- Frontend URL: `http://localhost:5173`
