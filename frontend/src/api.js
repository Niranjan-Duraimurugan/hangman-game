import axios from "axios";

const API_BASE_URL =
  import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 8000,
  headers: {
    "Content-Type": "application/json",
  },
});

export async function fetchCategories() {
  const { data } = await api.get("/api/categories");
  return data;
}

export async function startNewGame({ category, difficulty, playerId }) {
  const { data } = await api.post("/api/game/new", {
    category: category === "Random" ? null : category,
    difficulty,
    player_id: playerId,
  });
  return data;
}

export async function submitGuess({ gameId, letter }) {
  const { data } = await api.post("/api/game/guess", {
    game_id: gameId,
    letter,
  });
  return data;
}

export async function getGameState(gameId) {
  const { data } = await api.get(`/api/game/${gameId}`);
  return data;
}

export async function requestHint(gameId) {
  const { data } = await api.post("/api/game/hint", {
    game_id: gameId,
  });
  return data;
}

export async function restartGame(gameId) {
  const { data } = await api.post("/api/game/restart", {
    game_id: gameId,
  });
  return data;
}
