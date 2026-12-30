#[derive(Debug, Clone, Copy)]
pub struct State { pub x: f32, pub y: f32, pub won: bool }
impl Default for State {
    fn default() -> Self { Self { x: -3., y: 0., won: false } }
}
impl State {
    pub fn advance(&mut self, mut dx: f32, mut dy: f32, dt: f32) {
        if self.won { return; }
        let magnitude = (dx * dx + dy * dy).sqrt();
        if magnitude > 1. { dx /= magnitude; dy /= magnitude; }
        let delta = 3. * dt.clamp(0., 0.05);
        self.x = (self.x + dx * delta).clamp(-4.,4.);
        self.y = (self.y + dy * delta).clamp(-2.5,2.5);
        self.won = (self.x - 3.).hypot(self.y) < 0.45;
    }
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn reaches_goal() {
        let mut state=State::default();
        for _ in 0..60 { state.advance(1.,0.,0.05); }
        assert!(state.won);
        let x=state.x;
        state.advance(-1.,0.,0.05);
        assert_eq!(state.x,x);
    }
    #[test]
    fn clamps_board() {
        let mut state=State::default();
        for _ in 0..200 { state.advance(-1.,1.,0.05); }
        assert_eq!((state.x,state.y),(-4.,2.5));
    }
}

#[cfg(feature = "headless")]
pub mod ecs;
