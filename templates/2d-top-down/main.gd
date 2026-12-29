extends Node2D

var player := Vector2(100, 270)
var goal := Vector2(770, 270)
var won := false

func move_player(direction: Vector2, delta: float) -> void:
	player = (player + direction.normalized() * 240.0 * delta).clamp(Vector2(20, 20), Vector2(940, 520))
	won = player.distance_to(goal) < 32.0

func _ready() -> void:
	if "--smoke" in OS.get_cmdline_user_args():
		move_player(Vector2.RIGHT, 1.0)
		if player.x <= 100.0 or won:
			get_tree().quit(1)
			return
		move_player(Vector2.RIGHT, 430.0 / 240.0)
		print("PLAYTEST PASS" if won else "PLAYTEST FAIL")
		get_tree().quit(0 if won else 1)

func _process(delta: float) -> void:
	move_player(Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down"), delta)
	queue_redraw()

func _draw() -> void:
	draw_rect(Rect2(0, 0, 960, 540), Color("#18263c"))
	draw_circle(goal, 26, Color("#f0be68"))
	draw_circle(player, 18, Color("#61d6b1"))
	draw_string(ThemeDB.fallback_font, Vector2(24, 32), "Goal reached!" if won else "Arrow keys: reach the gold marker")
