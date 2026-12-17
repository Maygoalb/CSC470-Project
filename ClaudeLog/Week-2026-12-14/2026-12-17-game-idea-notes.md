# 2026-12-17: Updated game idea from handwritten notes

## Asked
- Read two pages of handwritten notes (a side view sketch and a top down island map) and say whether they are understandable.
- Ask follow up questions about the updated idea. The earlier idea was an isometric monster city manager. The project needs first person.

## The updated idea, as read from the notes
- **Setting:** dystopian future. The player is sent to an island to contain a small incident.
- **Intro:** a boat ride to the island dock while an NPC reads out the contract.
- **Loop:** after the first run, the NPC reveals the player is in a time loop because earlier attempts failed. After each run the player gets cards or items and selects 3 before the next run.
- **Island layout:** dock and beach at the bottom, a tower in the centre, a mountain or volcano at the top left, with desert, jungle, a winter area, an underground area and one undecided zone.
- **Route drawn with arrows:** beach, desert, jungle, undecided zone, tower, underground, winter area. The last leg is not certain.
- **Look:** drones around the tower, snow marking the biomes as artificial, cliffs along the coast.
- **Also listed:** underground tunnels (maybe from an asset pack), music, voiced NPCs, a few puzzles.

## Learned
- `Objectives.md` already describes most of this: an island with jungle or volcano, an underground crystal mine, a coast and a desert, monsters in each section, first person escape room puzzles.
- New compared to that file: the tower, the winter area, the time loop, the cards, and the contract intro.
- The level built so far (dusk harbour, boat, lantern, fog) already fits the boat intro.
- The earlier art direction, half horror and half corporate management, fits the contract and the tower.

## Learned from git history (read only)
- The team lead rewrote `Objectives.md` on 2026-12-14 from an empty template to the island, four sections, monsters, and first person escape room puzzles.
- On 2026-12-17 the old plan's content was deleted from master: the altar Blueprint, its two materials, the altar test level, and the old `L_Main` grid level with the isometric camera.
- The island work lives in `L_MainMap` and `L_TerrainTesting`, which were not touched.
- The HUD and resources work for the old idea only exists on an unmerged branch.

## Design answers from the discussion
- **Time and goal:** roughly 6 to 8 weeks, to be confirmed. The class is computer graphics, so visuals are the grade, but real gameplay is wanted too.
- **Genre:** first person horror with little or no combat. The player runs, hides and solves things.
- **Each area is its own set piece.** Example: the jungle is a maze of lanes. A door is powered by a generator that is off. The monster breaks through walls of roots and vines to cut between lanes while the player gets the generator running.
- **The tower is the opposite:** administrative, eerie, slow clue hunting with no time pressure.
- **Items:** dying gives an item for the next run, matched to what killed the player (a shadow creature in the dark gives a flashlight or lantern). Some story points also give items. The aim is that players do not stay stuck.
- **Why the biomes exist:** each is an artificial habitat built to suit its monster, kept running by old machinery (cranes and similar). Rogue drones are possible. This was the state before the "small incident".
- **Structure:** not open world. The area order in the sketch is not final.
- **Old idea:** the isometric city manager rules are dropped. Only the corporate horror tone and the monsters carry over.

## Later decisions
- **Scope:** one route, one story. The work is effectively solo.
- **First death is not scripted.** Skilled players should progress faster, so the loop reveal has to work whenever the first death happens.

- **Death restarts the run from the start.** Some items are shortcuts, for example a "ticket to the top" that takes the player straight to the tower at the start of a run.
- **Open design point:** if an item can skip to the tower, the tower needs something that only the other areas provide, or the game can be finished on the second run.
- **Story and lore need planning next:** what the incident is, why the loop exists, who the NPC is, and how it ends.

## Story answers
- **Official incident:** slight damage to corporate facilities, a slight loss of power, and a few containment breaches. The truth behind it is undecided, possibly an experiment gone wrong.
- **The loop:** after the first loop the NPC says previous assets failed, so the player was put into a time loop as stated in the contract. It is not explained. The tone is inspired by deadpan corporate horror comedy.
- **The NPC:** a figure in a suit, maybe not a person.
- **Items:** anomalies or artifacts with strange properties, not ordinary gear.
- **Fast pass items:** reaching an area unlocks an item that starts the next run there. This replaces checkpoints.
- **Structure:** the tower is the climax, where the player learns a lot, but it is not the last area. The winter area is near the end. After the tower the player is still trapped and has to get off the island.
- **Endings:** several, including a "true end, are you really free" one that involves reaching a company owned escape boat.
- **Contract clauses so far:** if the company cannot pay because the player cannot accept payment, it owes nothing. The fee for each time reset is added to the player's debt.
- **Pitched by Claude, not decided:** three versions of what really happened (the loop machinery is itself the incident, the monsters are former assets, or the incident is a cover for harvesting artifacts), and tying the endings to the debt counter.

## Story corrections (these replace the pitches above where they differ)
- **Corporate understatement is the joke.** "Slight loss of power" means almost nothing has power. Official wording always plays a disaster down.
- **The loop is not part of the island.** The company controls the resets from outside and only started them after previous assets failed. The pitch that the loop machinery caused the incident is dropped.
- **Monsters are not human at all.** The pitch that they are former assets is dropped.
- **Previous assets** were people sent in before the player.
- **The real objective:** a "best boss" coffee mug, left behind by the one person who escaped.
- **Debt:** it lasts for generations, stated in micro print that makes up the paper of the contract itself. Secret endings that escape the debt are a later idea.
- **The NPC:** a humanoid robot, or a faceless figure with a mask or shadow face. Undecided.
- **Names** for the game and the company are still needed.
- **Scope:** the one route of dock, jungle, tower and winter is too small. The full game is meant to be bigger than the first sketch.

## Further story decisions
- **Stated objective:** the company asks for a "very important item relating to the advancement of the corporation and all of humankind". The player is not told it is a mug.
- **Cause of the incident:** coffee from the mug was spilled onto a control panel. The mug is both the cause and the objective.
- **Company name:** wanted in the style of a monster rehabilitation or reutilization corporation. It should sound fun and kind, and be able to flip into something sinister. No game title is needed yet.
- **Map:** more biomes than the first sketch, and the structure must leave room to keep adding biomes as work gets done.
- **Pitched by Claude, not decided:** the name "Second Chance" (the kind slogan also describes the billed resets), an acronym with a public and an internal meaning, a ring of numbered habitats around the tower where unbuilt ones are closed gates, and one lore card per habitat (official line, creature and its rule, failing machine, task, item, fast pass).

## Company chosen and structure feedback
- **Company:** C.A.R.E. Corp, with the slogan "C.A.R.E. Corp cares about YOUR future!"
- **Acronym:** Containment, Acquisition, Reutilization, Extraction. "It is what the company does, with care."
- **Ads:** the monsters are not as seen in the company's advertising, which uses modified images.
- **Areas:** each can have several creatures, and not every area has a fast pass. Biomes are not to be reduced to a fixed card or checklist. The habitat card pitch is dropped.

## Changed in the repo
- Added `StoryAndLore.md` at the repo root. It gathers everything decided in this session into one place for future work, with open questions and undecided ideas kept in separate sections.

## Progress check (from screenshots and the repo)
- **Built, about 5 hours of work:** the arrival area in `L_MainMap`. Wooden pier with the boat, a shipping container with a painted logo, concrete seawalls and broken slabs, rock spires, barrels, a lit lantern, dusk fog and grey sea.
- **Not started:** any gameplay. There is no C++ source and no game Blueprints. The only player character is the template one in `Content/DemoNavigation` (move, look, jump, sprint).
- **Asset packs already in the project:** `Frostscape` (winter), `SciFI_Lite_Assets` and `TheSettlement` (industrial and interior pieces that could serve the tower), `RockEnv_Pack`, and a landscape auto material pack.
- **Problem found:** `Config/DefaultEngine.ini` still sets the editor startup map and game default map to `L_Main`, which was deleted from master. They should point at `L_MainMap`.

## Concern raised
- Scope. The project is graded on graphics, and the idea lists five biomes, an underground, a tower, a run loop with cards, voiced NPCs and puzzles. A smaller polished slice may score better than a wide thin one.

## Changed
- No Unreal content. The only new file besides this log is `StoryAndLore.md`.
