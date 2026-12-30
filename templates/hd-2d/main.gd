extends Node3D

var player: MeshInstance3D
var goal := Vector3(3, 0.5, 0)
var won := false

func make_box(at: Vector3, size: Vector3, color: Color) -> MeshInstance3D:
	var obj := MeshInstance3D.new()
	var mesh := BoxMesh.new()
	mesh.size = size
	obj.mesh = mesh
	var material := StandardMaterial3D.new()
	material.albedo_color = color
	obj.material_override = material
	add_child(obj)
	obj.position = at
	return obj

func _ready() -> void:
	make_box(Vector3(0, -0.2, 0), Vector3(10, 0.3, 7), Color("#344966"))
	player = make_box(Vector3(-3, 0.5, 0), Vector3(0.7, 1, 0.7), Color("#61d6b1"))
	var card := QuadMesh.new()
	card.size = Vector2(0.8, 1.2)
	player.mesh = card
	(player.material_override as StandardMaterial3D).billboard_mode = BaseMaterial3D.BILLBOARD_ENABLED
	make_box(goal, Vector3(0.7, 1, 0.7), Color("#f0be68"))
	var camera := Camera3D.new()
	add_child(camera)
	camera.position = Vector3(0, 7, 8)
	camera.look_at(Vector3.ZERO)
	camera.current = true
	var light := DirectionalLight3D.new()
	add_child(light)
	light.rotation_degrees = Vector3(-55, -25, 0)
	if "--smoke" in OS.get_cmdline_user_args():
		move_player(Vector2.RIGHT, 1.0)
		if player.position.x <= -3.0 or won:
			get_tree().quit(1)
			return
		move_player(Vector2.RIGHT, 1.0)
		print("PLAYTEST PASS" if won else "PLAYTEST FAIL")
		get_tree().quit(0 if won else 1)

func move_player(direction: Vector2, delta: float) -> void:
	player.position += Vector3(direction.x, 0, direction.y).normalized() * 3.0 * delta
	player.position.x = clampf(player.position.x, -4.5, 4.5)
	player.position.z = clampf(player.position.z, -3, 3)
	won = player.position.distance_to(goal) < 0.5

func _process(delta: float) -> void:
	move_player(Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down"), delta)
