use bevy::prelude::*;
use gbd_bevy_starter::ecs::{Game, step};
use std::time::Duration;

fn tick(app: &mut App) {
    app.world_mut().resource_mut::<Time>().advance_by(Duration::from_millis(50));
    app.update();
}
fn main() {
    let mut app = App::new();
    app.init_resource::<Game>().init_resource::<Time>()
        .init_resource::<ButtonInput<KeyCode>>().add_systems(Update, step);
    app.world_mut().resource_mut::<ButtonInput<KeyCode>>().press(KeyCode::ArrowRight);
    for _ in 0..60 { tick(&mut app); }
    assert!(app.world().resource::<Game>().0.won, "Goal not reached");
    let x = app.world().resource::<Game>().0.x;
    {
        let mut keys = app.world_mut().resource_mut::<ButtonInput<KeyCode>>();
        keys.release(KeyCode::ArrowRight);
        keys.press(KeyCode::ArrowLeft);
    }
    tick(&mut app);
    assert_eq!(app.world().resource::<Game>().0.x, x, "Won state moved");
    {
        let mut keys = app.world_mut().resource_mut::<ButtonInput<KeyCode>>();
        keys.release(KeyCode::ArrowLeft);
        keys.press(KeyCode::KeyR);
    }
    tick(&mut app);
    let state = app.world().resource::<Game>().0;
    assert!(!state.won && state.x == -3. && state.y == 0., "Reset failed");
    println!("PLAYTEST PASS: BEVY ECS");
}
