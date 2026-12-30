// Original headless Bevy ECS worker. No sockets, filesystem writes or dynamic code.
use bevy::prelude::*;
use gbd_bevy_starter::ecs::{Game, step};
use std::io::{self, BufRead, Write};
use std::time::Duration;
mod scene;

fn tick(app: &mut App) {
    app.world_mut().resource_mut::<Time>().advance_by(Duration::from_millis(50));
    app.update();
}

fn main() -> io::Result<()> {
    let mut app = App::new();
    app.init_resource::<Game>().init_resource::<Time>()
        .init_resource::<ButtonInput<KeyCode>>().add_systems(Update, step);
    let mut output = io::stdout().lock();
    for line in io::stdin().lock().lines() {
        let line = line?;
        let parts: Vec<_> = line.split_ascii_whitespace().collect();
        if parts.first().is_some_and(|p| p.starts_with("scene_")) {
            match scene::apply(app.world_mut(), &parts) {
                Ok(state) => writeln!(output, "{}", state)?,
                Err(err) => writeln!(output, "{{\"error\":\"{}\"}}", err)?,
            }
            output.flush()?;
            continue;
        }
        let valid = match parts.as_slice() {
            ["state"] => true,
            ["reset"] => {
                app.world_mut().resource_mut::<ButtonInput<KeyCode>>().reset_all();
                app.world_mut().resource_mut::<ButtonInput<KeyCode>>().press(KeyCode::KeyR);
                tick(&mut app);
                app.world_mut().resource_mut::<ButtonInput<KeyCode>>().reset_all();
                true
            }
            ["move", direction, count] => {
                let key = match *direction {
                    "left" => Some(KeyCode::ArrowLeft), "right" => Some(KeyCode::ArrowRight),
                    "up" => Some(KeyCode::ArrowUp), "down" => Some(KeyCode::ArrowDown),
                    _ => None,
                };
                match (key, count.parse::<u32>()) {
                    (Some(key), Ok(n)) if (1..=120).contains(&n) => {
                        app.world_mut().resource_mut::<ButtonInput<KeyCode>>().reset_all();
                        app.world_mut().resource_mut::<ButtonInput<KeyCode>>().press(key);
                        for _ in 0..n { tick(&mut app); }
                        app.world_mut().resource_mut::<ButtonInput<KeyCode>>().reset_all();
                        true
                    }
                    _ => false,
                }
            }
            _ => false,
        };
        if valid {
            let s = app.world().resource::<Game>().0;
            writeln!(output, "{{\"x\":{},\"y\":{},\"won\":{}}}", s.x, s.y, s.won)?;
        } else {
            writeln!(output, "{{\"error\":\"invalid command\"}}")?;
        }
        output.flush()?;
    }
    Ok(())
}
