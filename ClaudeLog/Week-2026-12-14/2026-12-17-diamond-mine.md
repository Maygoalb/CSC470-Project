# 2026-12-17: Diamond mine added to L_MainMap

## Asked
Add a new section to the world with a mine entrance and a mine inside it, as realistic as possible, with diamonds placed at random. Rule from the human: do not change anything that already exists, only add.

## Learned
- **Where it went:** the island's existing content sits around x -3,500 to 10,000, y -13,000 to -1,500. North of that, below the north cliff of the high plateau, is an empty flat strip at z 1,223 (about x 8,600 to 13,500, y -1,500 to 3,900). The mine is built there.
- **Why the mine sits above the ground:** the terrain is a height field, so a tunnel can only enter it through a landscape hole. Cutting holes would change the existing landscape. Instead the tunnels are rock tube meshes laid on the flat ground and buried under a hill of large rocks, so from outside it reads as a rocky outcrop with a mine portal.
- **RockEnv_Pack tunnel pieces:** `SM_Tunnel_Cave_1` is a straight 15.5 m tube (about 7.4 m wide, 3.7 m tall inside) with its origin at one open end. 2 and 6 are T pieces, 3 is an L turn, 4 a cross, 5 a ramp, 9 has a vertical shaft, 13 is a thick rock ring. `SM_Tunnel_Cave_10` has a floor 67 cm higher than piece 1, so mixing them leaves a step.
- **Tunnel collision is one sided:** line traces from outside go straight through the tunnel shell and only hit it from inside. Fine for the player, who walks inside it, but checks from outside need screenshots, not traces.
- **Editor connection gotcha:** `set_actor_transform` with only a location also resets rotation and scale to defaults. Always read the full transform, change the location, and send it all back.
- **Saving new World Partition actors:** saving one actor fails before its file exists, and saving the level alone did not write them. Saving all unsaved packages wrote them (one file per actor under `__ExternalActors__`, plus one per outliner folder under `__ExternalObjects__`). Git afterwards showed only new files; no existing tracked file was modified.
- **Ground bump inside the corner:** the terrain rises up to about 1.9 m above the tunnel floor in the south half of the corner piece. It is covered with a rubble pile of rocks rather than editing the terrain.
- **Fab:** Quixel's free "Old Mine" pack (Unreal format, supports 5.8) would add wooden mine timbers, but the editor was not signed in to Fab, so it was not installed. Steel supports from the Settlement pack were used instead, which matches a modern diamond mine.

## Changed (all new, nothing existing edited)
- **New assets in `Content/Mine/`:**
  - Four rough diamond meshes generated as OBJ files and imported: two rounded octahedrons, a flat triangular twin (macle), and a rounded stone. These are the shapes real uncut diamonds come in.
  - `M_RoughDiamond`: pale ice tint, low roughness, a little metallic for an adamantine lustre, and a faint blue edge glint so stones are findable in the dark. The tint, glow and roughness are parameters.
  - `MI_Kimberlite`: blue grey tint of the rock pack material for the ore face, since diamonds are mined from kimberlite.
- **New actors in `L_MainMap`, all in the outliner folder `Mine`:**
  - `Mine/Tunnels`: a 31 m main tunnel running west from a portal at about (13,100, 0), an L turn, and a 31 m north branch ending at a kimberlite working face near (9,045, 3,800).
  - `Mine/Supports`: steel posts and cap beams every 4 to 4.5 m, plus a heavier double set at the portal.
  - `Mine/Lighting`: ceiling panel lamps with warm 3,200 K point lights, and a beacon lantern with a light outside the entrance, matching the lanterns elsewhere in the level.
  - `Mine/Props`: a ventilation duct along each tunnel, fuel drums, a hand cart, gravel, a muck pile at the face, and the rubble pile in the corner.
  - `Mine/Hill`: about 35 large rocks forming the hill and the cut around the portal, plus the kimberlite face rocks.
  - `Mine/Diamonds`: 81 diamonds placed at random by tracing from the tunnel centre to the walls. 53 are set into walls and ceiling, 10 lie loose on the floor and 18 are clustered in the kimberlite face. They are about 7 to 18 cm, larger than typical real stones so they read in play. Each has the actor tag `Diamond` for future pickup logic.
- **Checked:** screenshots from inside each tunnel and from outside, and a play test that starts at the entrance (walkable, lit, no mine related errors in the log).

## Problems hit while building (all fixed)
- **Step in the floor:** a `Tunnel_Cave_10` piece left a 67 cm step, so it was replaced with a mirrored `SM_Tunnel_Cave_1`.
- **Supports poking through the roof:** posts and the duct were moved inward until they sat fully inside the tube.
- **Lost rotations:** the transform reset described above stood cap beams on end and flattened the hill rocks. Those pieces were rebuilt with a move helper that keeps rotation and scale.
- **Sky showing at the working face:** a second large rock was placed behind the kimberlite face to close the gaps.
- **Diamonds too small to see:** stones were scaled up 1.8x and the material's edge glow and ambient glow were raised.
- **Kimberlite looked like normal rock:** its blue grey tint was strengthened.

## Camera tour
On request, the editor viewport was flown through seven stops so the human could watch from Unreal: the outside approach and portal, the main tunnel with its supports and lights, the corner turn and rubble pile, the north branch, the kimberlite face with its diamond cluster, loose floor diamonds, and diamonds set into a tunnel wall. The viewport was only moved; nothing in the level changed.

## Open issues (not fixed yet, waiting on approval)
- The beacon lantern outside the entrance floats slightly above the ground.
- Sandy terrain still shows between the rocks of the corner rubble pile.
- Minor: a faint texture seam is visible on some tunnel walls, which comes from the rock pack itself. Left as is.
