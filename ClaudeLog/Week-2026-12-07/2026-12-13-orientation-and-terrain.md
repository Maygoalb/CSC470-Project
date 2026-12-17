# 2026-12-13: Orientation, plugins, editor connection, terrain start

## Session start: getting oriented
- **Asked:** find the Unreal project and get set up to help with it.
- **Found:** `CSC470-Project` (Unreal Engine 5.8), a team repo. Content so far: level `L_Main` with a 12x12 tile grid, `BP_Altar`, two materials, an isometric camera. No C++ source yet.

## Learned: what the Python scripts in `Scripts/` are
- They are **editor automation**, not game code. They run once inside the Unreal Editor (`py "path/to/script.py"` in the Cmd box) and use the `unreal` Python API to edit the open level. The result is saved into the `.umap` file. They never run while the game is playing.
- `make_grid.py` spawns 144 flat cubes named `Tile_X_Y`, puts them in a `Grid` folder, and tags each one `Empty`.
- `fix_tags.py` exists because the first script set tags with `tile.tags = [...]`, which did not stick. Editor properties need `set_editor_property("tags", ...)`.
- **Design concerns spotted:**
  - Tile coordinates only live in the actor *label*. Labels are editor only and are not available in a packaged game, so gameplay code cannot rely on them.
  - Occupancy is a string tag (`Empty` / `Occupied`) on 144 separate actors. Easy to typo, slow to query, no single source of truth.
  - A single grid manager that owns the cell data would be simpler and safer.

## Decision: game logic in C++
- **Why:** Blueprints are binary files, so an AI assistant cannot write or review them. C++ is plain text, reviewable in pull requests, and can be built from the command line.
- **Split:** C++ holds the rules and data. Blueprints stay thin: a Blueprint child of a C++ class picks the mesh and material.
- **Cost:** every teammate needs Visual Studio with the C++ tools, since compiled binaries are not committed.

## Learned: where C++ lives in Unreal
- A `Source/` folder next to `Content/`. The project has none yet, so it is still a "Blueprint only" project.
- In the editor: `Tools > New C++ Class` creates classes. They show up in the Content Browser under `C++ Classes`.
- Macros (`UCLASS`, `UPROPERTY`, `UFUNCTION`) expose C++ to the editor and to Blueprints.
- Rider opens the `.uproject` file directly and is the usual IDE for Unreal C++.
- The `.cs` files in `Source/` are build configuration (like a `.csproj` written as code). `Build.cs` lists the engine modules a module depends on. The two `Target.cs` files describe the game and editor builds.

## Learned: quick start for terrain and water
- Asked Claude where to start with environment work, with zero Unreal experience.
- **Terrain:** the mode dropdown at the top left of the viewport has a `Landscape` mode. `Manage` creates the terrain, `Sculpt` shapes it, `Paint` colors it with material layers.
- **Water:** comes from the `Water` plugin (`Edit > Plugins`). After a restart, lake, river and ocean actors can be dragged in and they carve the terrain on their own.
- **Foliage:** `Foliage` mode in the same dropdown paints trees and grass.
- **Team tip:** levels are binary files and cannot be merged, so experiments go in a separate test level, not `L_Main`.

## Learned: finding the useful plugins among 895
- The plugin browser lists over a thousand entries. Claude indexed the `.uplugin` files in the 5.8 install (name, category, default state, description) and filtered for visuals.
- **Short list for environment work:** PCG (rule based scattering, on by default), Water, Landscape Patch, Procedural Vegetation Editor, Dynamic Wind, Movie Render Queue, Sun Position Calculator, Volumetrics, HDRI Backdrop, Material Designer, Niagara Fluids.
- **Surprise find:** Unreal 5.8 ships an experimental `Unreal MCP` plugin plus "toolset" plugins that let an AI assistant work inside the editor (actors, Blueprints, PCG, Niagara). Not tried yet.

## Learned: Mesh Terrain vs Landscape (new in 5.8)
- Asked whether the experimental Mesh Terrain plugin conflicts with Nanite Displaced Mesh or anything else. Claude read the plugin descriptors in the engine install and Epic's "Introduction to Mesh Terrain" article.
- **No conflict:** the two plugins do not depend on or reference each other, and enabling Mesh Terrain changes nothing in existing levels.
- **But it is a separate terrain system:** it only works in a World Partition (Open World) level, needs its own companion plugins for water and PCG, uses its own material nodes instead of landscape paint layers, and Epic notes water carving is only partly ported.
- **What it buys:** real overhangs, tunnels and cliffs, built from stackable non destructive modifiers. Landscape (a heightmap) cannot do those.

## Learned: how Unreal 5.8's built in MCP server works
- No docs ship with the plugin, so Claude read its C++ source in the engine install to work out the setup.
- **Two halves:** the `Unreal MCP` plugin is only the server. The actual abilities come from separate "toolset" plugins (`EditorToolset` for actors, assets, Blueprints, materials and scene; `PCGToolset`; `NiagaraToolsets`; about 25 in total).
- **Server:** plain HTTP on this machine only, default `http://127.0.0.1:8000/mcp`, off until started with the console command `ModelContextProtocol.StartServer` or an auto start setting.
- **Client hookup:** the console command `ModelContextProtocol.GenerateClientConfig ClaudeCode` writes a `.mcp.json` file into the project folder that Claude Code reads.
- **Why it matters:** it would let the assistant place actors, build Blueprints and materials, and read the editor log directly, instead of describing clicks.
- **First test:** after enabling the toolset plugins and starting the server, Claude did a read only handshake with it. The server answered and listed 30 toolsets, including scene and actor editing, materials, PCG graphs, Niagara, editor UI screenshots, the output log, and Fab search and install. No changes were made through it yet.

## Working split for the terrain phase
- Claude is now connected to the running editor through Unreal's MCP server and can read the level directly (it found the new `L_TerrainTesting` level, its landscape and its default sky lighting without being told).
- **Human does:** lighting, sculpting and water placement, because those need an eye. Claude only says where the tools are.
- **Claude does:** fetching scanned assets from Fab and building the layered terrain material, after asking about the look.
- Foliage scatter and effects wait. Placeholder swaps and final renders are out of scope for now.

## Terrain material: groundwork
- **Art direction:** half horror, half corporate management. Mostly monochrome with deliberate colour highlights.
- **Ray tracing check:** Claude queried the live editor. Hardware ray tracing for Lumen is on, along with Lumen lighting and reflections, Virtual Shadow Maps and Substrate.
- **Asset sourcing:** Claude searched Fab from inside the editor and shortlisted eight free Quixel Megascans ground scans that suit a bleak look: forest floor, mossy forest floor, wet soil, dry grass, rock cliff, gravel, burnt forest floor and cracked soil.
- **Blocked on:** installing from Fab needs the Epic account signed in, which only the human can do.
- **Decisions:** 2K textures for now, steep slopes turn to rock automatically with hand painting on top, and as many paintable layers as practical.

## First asset pulled in by Claude: sand
- Asked for a sand material quickly. Claude searched Fab from inside the editor, picked the free Quixel Megascans "Beach Sand" scan, chose the 2K tier, and installed it. It confirmed the import by reading the editor log and the asset registry, then saved the four new assets.
- Result: `MI_uinladeo` under `Content/Fab/Megascans/Surfaces/Beach_Sand_uinladeo/`.
- By this point the human had built an island in an ocean with a monochrome sky and land and coloured water, using the Water plugin, plus an imported auto landscape material pack and a rock pack.

## Sand on the whole terrain, and reading the editor's own UI
- Claude set the landscape's material from the template grid (`M_ProcGrid`) to the scanned sand and confirmed it with an editor screenshot.
- To find out which layers exist, Claude read the Landscape panel's widget tree through the editor's UI inspection tools. Result: three edit layers, top to bottom `Water`, `Flat Middle`, `Base Landscape`, and no paint layers yet.
- **Bug explained:** the Flatten brush kept raising terrain above the picked height. Cause: sculpting on `Base Landscape` while `Flat Middle` and `Water` sit above it and add their own height. Flatten only levels the selected layer unless `Combined Layers Operation` is ticked.
- **Learned about water:** the Water plugin's ocean waves are surface motion only. They do not break on a beach or react to objects. That needs shoreline foam settings, particle effects, or a fluid simulation.

## Change of direction: visuals first, C++ later
- The project is graded on graphics quality, so the C++ setup is parked until game logic actually needs it. Terrain work happens directly in `L_Main`, one person at a time.
- **Why a build needed the editor closed:** C++ compiles to a DLL the editor loads at startup. Windows locks a loaded DLL, and the editor only reads its module list once, so a first build always means a restart.
- **Checked the render config (`Config/DefaultEngine.ini`):** the project is already on Unreal's top rendering path: DirectX 12, Lumen global illumination and reflections, Virtual Shadow Maps, ray tracing and Substrate materials. The look now depends on lighting, assets and post processing, not on engine settings.

