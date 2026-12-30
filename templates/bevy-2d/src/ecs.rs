// Shared ECS systems for both the rendered game and headless qualification.
use bevy::prelude::*;
use crate::State;

#[derive(Resource, Default)]
pub struct Game(pub State);

pub fn step(keys: Res<ButtonInput<KeyCode>>, time: Res<Time>, mut game: ResMut<Game>) {
    if keys.just_pressed(KeyCode::KeyR) { game.0 = State::default(); return; }
    let dx = (keys.any_pressed([KeyCode::ArrowRight,KeyCode::KeyD]) as i32
        - keys.any_pressed([KeyCode::ArrowLeft,KeyCode::KeyA]) as i32) as f32;
    let dy = (keys.any_pressed([KeyCode::ArrowUp,KeyCode::KeyW]) as i32
        - keys.any_pressed([KeyCode::ArrowDown,KeyCode::KeyS]) as i32) as f32;
    game.0.advance(dx,dy,time.delta_secs());
}
