// Original engine-independent movement and objective rules.
export const initial = () => ({ x: -3, y: 0, won: false });
export function advance(s, dx, dy, elapsed) {
  if (s.won) return s;
  const magnitude = Math.hypot(dx, dy);
  if (magnitude > 1) { dx /= magnitude; dy /= magnitude; }
  const dt = Math.max(0, Math.min(.05, elapsed));
  const x = Math.max(-4, Math.min(4, s.x + dx * 3 * dt));
  const y = Math.max(-2.5, Math.min(2.5, s.y + dy * 3 * dt));
  return { x, y, won: Math.hypot(x - 3, y) < .45 };
}
