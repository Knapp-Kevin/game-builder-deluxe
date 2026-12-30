use bevy::prelude::*;
use gbd_bevy_starter::State;
#[derive(Resource, Default)]
struct Game(State);
#[derive(Component)]
struct Player;
fn main() {
    App::new().add_plugins(DefaultPlugins)
        .init_resource::<Game>()
        .add_systems(Startup,setup)
        .add_systems(Update,step)
        .run();
}
fn setup(mut commands: Commands) {
    commands.spawn(Camera2d);
    commands.spawn((Sprite::from_color(Color::srgb(0.19,0.31,0.38),Vec2::new(800.,500.)),Transform::from_xyz(0.,0.,0.)));
    commands.spawn((Sprite::from_color(Color::srgb(0.95,0.78,0.4),Vec2::splat(64.)),Transform::from_xyz(300.,0.,1.)));
    commands.spawn((Player,Sprite::from_color(Color::srgb(0.27,0.84,0.65),Vec2::splat(38.)),Transform::from_xyz(-300.,0.,2.)));
}
fn step(keys: Res<ButtonInput<KeyCode>>, time: Res<Time>, mut game: ResMut<Game>, mut player: Query<&mut Transform,With<Player>>) {
    if keys.just_pressed(KeyCode::KeyR) { game.0=State::default(); }
    let dx=(keys.any_pressed([KeyCode::ArrowRight,KeyCode::KeyD]) as i32 - keys.any_pressed([KeyCode::ArrowLeft,KeyCode::KeyA]) as i32) as f32;
    let dy=(keys.any_pressed([KeyCode::ArrowUp,KeyCode::KeyW]) as i32 - keys.any_pressed([KeyCode::ArrowDown,KeyCode::KeyS]) as i32) as f32;
    let old=game.0.won;
    game.0.advance(dx,dy,time.delta_secs());
    for mut position in &mut player { position.translation.x=game.0.x*100.; position.translation.y=game.0.y*100.; }
    if !old && game.0.won { info!("PLAYTEST PASS"); }
}
