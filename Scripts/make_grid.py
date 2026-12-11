"""Make a 12 x 12 grid of tiles in the open Unreal level.

How to run: Unreal Editor -> bottom Cmd box -> type:  py "C:/path/to/make_grid.py"
Needs the "Python Editor Script Plugin" turned on (Edit -> Plugins).

Each tile is a flat cube named Tile_X_Y.
Each tile has ONE tag that says if a building is on it:
    Empty     = no building on this tile
    Occupied  = a building is on this tile
Gameplay code changes the tag when the player places a building.
"""
import unreal

GRID_SIZE = 12          # 12 x 12 tiles
TILE_SIZE = 100.0       # one tile is 100 units (1 meter)
GAP = 0.95              # a small gap between tiles so you can see the grid
THICKNESS = 0.05        # tile height (cube is 100 units, so 5 units)

actor_subsystem = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
cube_mesh = unreal.load_asset("/Engine/BasicShapes/Cube.Cube")

# center the grid around (0, 0)
offset = (GRID_SIZE - 1) * TILE_SIZE / 2.0

count = 0
with unreal.ScopedEditorTransaction("Make 12x12 grid"):
    for x in range(GRID_SIZE):
        for y in range(GRID_SIZE):
            location = unreal.Vector(x * TILE_SIZE - offset,
                                     y * TILE_SIZE - offset,
                                     THICKNESS * 100.0 / 2.0)
            tile = actor_subsystem.spawn_actor_from_class(unreal.StaticMeshActor, location)
            tile.set_actor_label("Tile_{}_{}".format(x, y))
            tile.set_folder_path("Grid")
            tile.static_mesh_component.set_static_mesh(cube_mesh)
            tile.set_actor_scale3d(unreal.Vector(GAP, GAP, THICKNESS))
            tile.tags = [unreal.Name("Empty")]
            count += 1

unreal.log("make_grid.py: made {} tiles".format(count))
