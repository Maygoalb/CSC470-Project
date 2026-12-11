"""Give every grid tile the tag "Empty".

Run this AFTER make_grid.py made the tiles. Do NOT run make_grid.py again
(it would make a second set of tiles).

How to run: Unreal Editor -> bottom Cmd box -> type:  py "C:/path/to/fix_tags.py"
Then open Output Log and look for the line that starts with "fix_tags.py".
"""
import unreal

actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)

count = 0
for actor in actor_subsystem.get_all_level_actors():
    label = actor.get_actor_label()
    if label.startswith("Tile_"):
        actor.set_editor_property("tags", [unreal.Name("Empty")])
        count += 1
        if count == 1:
            unreal.log("fix_tags.py: first tile is {} and its tags are {}".format(
                label, actor.get_editor_property("tags")))

unreal.log("fix_tags.py: set the tag Empty on {} tiles".format(count))
