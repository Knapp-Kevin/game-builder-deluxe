"""Run explicitly inside a disposable Unreal Editor project via Python commandlet."""
import unreal

MAP = "/Game/Maps/GBDQualification"


def main():
    if unreal.EditorAssetLibrary.does_asset_exist(MAP):
        raise RuntimeError("Qualification map already exists; use a fresh project")
    unreal.EditorAssetLibrary.make_directory("/Game/Maps")
    levels = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    if not levels.new_level(MAP):
        raise RuntimeError("Could not create qualification level")
    actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    player_start = actors.spawn_actor_from_class(unreal.PlayerStart, unreal.Vector(0, 0, 0))
    if not player_start or not levels.save_current_level():
        raise RuntimeError("Could not place player start or save level")
    if not unreal.EditorAssetLibrary.does_asset_exist(MAP):
        raise RuntimeError("Saved level not found")
    unreal.log("GBD_UNREAL_MAP_PASS")


if __name__ == "__main__":
    main()
