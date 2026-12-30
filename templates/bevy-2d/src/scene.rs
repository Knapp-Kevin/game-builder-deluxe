// Original portable primitive scene backed by real Bevy ECS entities.
use bevy::prelude::*;

#[derive(Component)]
struct SceneItem { id: String, kind: String }

fn valid_id(s: &str) -> bool {
    let b = s.as_bytes();
    !b.is_empty() && b.len() <= 32 && b[0].is_ascii_lowercase()
        && b.iter().all(|c| c.is_ascii_lowercase() || c.is_ascii_digit() || *c == b'_')
}

fn transform(values: &[&str]) -> Option<Transform> {
    if values.len() != 6 { return None; }
    let n: Vec<i32> = values.iter().map(|x| x.parse::<i32>()).collect::<Result<_,_>>().ok()?;
    if !n[..3].iter().all(|x| (-100000..=100000).contains(x))
        || !n[3..].iter().all(|x| (1..=10000).contains(x)) { return None; }
    Some(Transform::from_translation(Vec3::new(n[0] as f32/1000.,n[1] as f32/1000.,-n[2] as f32/1000.))
        .with_scale(Vec3::new(n[3] as f32/1000.,n[4] as f32/1000.,n[5] as f32/1000.)))
}

pub fn apply(world: &mut World, parts: &[&str]) -> Result<String, &'static str> {
    let existing: Vec<(Entity,String)> = world.query::<(Entity,&SceneItem)>().iter(world)
        .map(|(e,i)|(e,i.id.clone())).collect();
    let find = |id: &str| existing.iter().find(|(_,name)|name==id).map(|(e,_)|*e);
    match parts {
        ["scene_list"] => (),
        ["scene_spawn", id, kind, rest @ ..] => {
            if !valid_id(id) || !matches!(*kind,"cube"|"sphere") { return Err("invalid entity"); }
            if existing.len() >= 16 || find(id).is_some() { return Err("duplicate or capacity"); }
            let t = transform(rest).ok_or("invalid transform")?;
            world.spawn((SceneItem{id:id.to_string(),kind:kind.to_string()},t));
        }
        ["scene_transform", id, rest @ ..] => {
            let e=find(id).ok_or("entity not found")?;
            let t=transform(rest).ok_or("invalid transform")?;
            world.entity_mut(e).insert(t);
        }
        ["scene_delete", id] => {
            let e=find(id).ok_or("entity not found")?;
            world.despawn(e);
        }
        _ => return Err("invalid scene command")
    }
    let mut rows: Vec<_> = world.query::<(&SceneItem,&Transform)>().iter(world).map(|(i,t)| {
        let p=t.translation; let s=t.scale;
        let mm=|x:f32| (x*1000.).round() as i32;
        (i.id.clone(),format!("{{\"id\":\"{}\",\"kind\":\"{}\",\"position_mm\":[{},{},{}],\"scale_milli\":[{},{},{}]}}",
            i.id,i.kind,mm(p.x),mm(p.y),mm(-p.z),mm(s.x),mm(s.y),mm(s.z)))
    }).collect();
    rows.sort_by(|a,b|a.0.cmp(&b.0));
    Ok(format!("{{\"version\":1,\"entities\":[{}]}}",rows.into_iter().map(|r|r.1).collect::<Vec<_>>().join(",")))
}
