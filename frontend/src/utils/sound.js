// Lightweight Web Audio API sound effects (no external audio assets needed)

let audioCtx = null;

function getCtx() {
  if (!audioCtx && typeof window !== "undefined") {
    const AudioContext = window.AudioContext || window.webkitAudioContext;
    if (AudioContext) {
      audioCtx = new AudioContext();
    }
  }
  if (audioCtx && audioCtx.state === "suspended") {
    audioCtx.resume().catch(() => {});
  }
  return audioCtx;
}

function playTone(freq, duration, type = "sine", delay = 0, volume = 0.12) {
  const ctx = getCtx();
  if (!ctx) return;

  const osc = ctx.createOscillator();
  const gain = ctx.createGain();
  const start = ctx.currentTime + delay;

  osc.type = type;
  osc.frequency.setValueAtTime(freq, start);

  gain.gain.setValueAtTime(volume, start);
  gain.gain.exponentialRampToValueAtTime(0.001, start + duration);

  osc.connect(gain);
  gain.connect(ctx.destination);

  osc.start(start);
  osc.stop(start + duration);
}

export const soundEffects = {
  correct(enabled) {
    if (!enabled) return;
    playTone(523.25, 0.12, "triangle", 0, 0.14);
    playTone(659.25, 0.16, "triangle", 0.08, 0.14);
  },
  wrong(enabled) {
    if (!enabled) return;
    playTone(220, 0.16, "sawtooth", 0, 0.08);
    playTone(175, 0.2, "sawtooth", 0.1, 0.08);
  },
  hint(enabled) {
    if (!enabled) return;
    playTone(587.33, 0.1, "sine", 0, 0.12);
    playTone(880, 0.18, "sine", 0.08, 0.12);
  },
  win(enabled) {
    if (!enabled) return;
    [523.25, 659.25, 783.99, 1046.5].forEach((freq, idx) => {
      playTone(freq, 0.22, "triangle", idx * 0.1, 0.15);
    });
  },
  lose(enabled) {
    if (!enabled) return;
    [349.23, 311.13, 277.18, 220].forEach((freq, idx) => {
      playTone(freq, 0.24, "sawtooth", idx * 0.12, 0.08);
    });
  },
};
