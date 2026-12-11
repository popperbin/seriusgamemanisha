extends Node2D

func _ready() -> void:
	var actor: AnimatedSprite2D = $Cartografo
	var menu: OptionButton = $Animacion
	for clip in actor.sprite_frames.get_animation_names():
		menu.add_item(clip)
		if clip == actor.animation:
			menu.select(menu.item_count - 1)
	menu.item_selected.connect(func(i: int):
		actor.stop()
		actor.play(menu.get_item_text(i))
	)
	menu.grab_focus()
