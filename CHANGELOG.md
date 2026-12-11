
# Changelog

## PR #1 
## 2026-12-10
### Added
- 12 by 12 grid of tiles (144 tiles) in level `L_Main`
- Tags on every tile: `Empty` or `Occupied`
- `BP_Altar` (altar made from built-in shapes)
- Materials: `M_AltarStone` (dark purple) and `M_EyeGlow` (glowing eye)

### Changed
- Altar placed on corner tile `Tile_0_0`
- Tag on `Tile_0_0` changed from `Empty` to `Occupied` (manual test)

### Fixed
- Tile tags were missing after the first script run. Fixed with a second script.

### Known issues
- The tag is changed by hand for now. Game code will do it later.
- Altar size may be too big for one tile.

### Next
- Make `BP_House`
- Add code that sets a tile to `Occupied` when a building is placed
