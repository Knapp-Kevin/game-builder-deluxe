use bevy::prelude::*;
use gbd_bevy_starter::ecs::{Game, step};
#[derive(Component)]
struct Player;
fn main() {
    App::new().add_plugins(DefaultPlugins)
        .init_resource::<Game>()
        .add_systems(Startup,setup)
        .add_systems(Update,(step, sync_view).chain())
        .run();
}
fn setup(mut commands: Commands) {
    commands.spawn(Camera2d);
    commands.spawn((Sprite::from_color(Color::srgb(0.19,0.31,0.38),Vec2::new(800.,500.)),Transform::from_xyz(0.,0.,0.)));
    commands.spawn((Sprite::from_color(Color::srgb(0.95,0.78,0.4),Vec2::splat(64.)),Transform::from_xyz(300.,0.,1.)));
    commands.spawn((Player,Sprite::from_color(Color::srgb(0.27,0.84,0.65),Vec2::splat(38.)),Transform::from_xyz(-300.,0.,2.)));
}
fn sync_view(game: Res<Game>, mut player: Query<&mut Transform,With<Player>>, mut was_won: Local<bool>) {
    if game.0.won && !*was_won { info!("PLAYTEST PASS"); }
    *was_won = game.0.won;
    for mut position in &mut player { position.translation.x=game.0.x*100.; position.translation.y=game.0.y*100.; }
}
