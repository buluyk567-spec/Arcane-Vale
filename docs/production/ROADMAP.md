# Development roadmap & acceptance

[Beranda](../../README.md) · [GDD](../GDD.md) · [Audit](DESIGN_AUDIT.md) · [Codex guide](../codex-development/README.md)

Scope discipline: **the first milestone is not the whole game**. Owner approves each major expansion; do not use catalog size as deadline. 
| Phase | Deliverable | Gate before next |
|---|---|---|
| P0 Combat Lab | [Silverfang R6](../combat/SILVERFANG.md), movement, dash, Presence V1, M1 V4, Vacuum V2, Tempest V1 | Review Fallen Sovereign and retain a working lab copy |
| W01 feel test after Sword | Proposed route from Arrival Pier via Guild Plaza and Training Yard to Saltwind Shore and Broken Pier. Compare lab and terrain with the same Sword build. | Verify scale, traversal, camera clearance, hit feedback and terrain effects before expanding |
| P0.5 RPG foundation | Equipment, inventory, basic loot (IDs), quest state, save test | Valid transaction, no duplicates, no corrupt test save |
| P1a Luminara graybox | City, shore, safe/adv/challenge, 3-room D01, 6 NPC, E101–103, B01 | Complete M01–M04 on foot without rune/wings/optional quest, scale and collision tested |
| P1b Luminara slice | Low-poly kit + lighting + core HUD, journal/cinematic scenes, S02 forge and S03 fishing; S01/S04 polish | Narrative, game feel, loot, performance, checkpoint, no mandatory grind |
| P1+ approved modules | Fire + Water reuse test, RE01/RE02, optional starter wing post-M04 (each separate task); P1c solo/2–4 co-op test | Shared rune resolver tested, choice branches, no wing gate bypass, save and online regression |
| P2–P4 | W02, W03, W04 one chapter at a time | Existing combat/quest/story reused; one new zone kit, boss and approved equipment/transport |
| P5–P7 | W06, W07, W08 | Cairnback visual, optional airship travel cinematic, bridge/lift safety; one chapter per tested increment |
| P8 | W05 Skyglass, Avarn, epilogue, unlocked rematches and travel | Ending coherent when skipping optional content, no forced new gear, all clues/journal |
| Backlog | Mount, additional life skill depth/housing, co-op improvements, event/raid economy, physical airship | Separate owner approval + evidence of core stability |

**Full P1 design target, separate from the early W01 test:** Sword and Grimoire neutral, one weapon model each, 3 common and 1 boss, 4 main, 6 NPC. P0 no sprawling map. Story and world all documented; implement only authorized current phase. [Boss combat profiles and move sheets](../combat/BOSS_COMBAT_SYSTEM.md) give the full design catalog, but only B01 is P1 scope; other encounters require owner approval per milestone.

## Acceptance checklist
- [ ] First action, hit, dash/parry and hit reaction observable with real animation, 1 hit per target/action, cleanup/death/latency.
- [ ] All required boss phases fair for both starter weapons, no forced parry or rune; zero optional grind required.
- [ ] Region map main routes, safe boundaries, checkpoints, quest gate, dungeon entry/exit, no collision bypass; readable on foot.
- [ ] M01–M04 story (including skip), clear objective, quest journal/clue, reward once, reconnect/unload safe, NPC options different.
- [ ] Side/RE choice decline safe, no blocked main. Forge/merchant transactions server-valid.
- [ ] Report actual Studio/device test and frame timing, memory, NPC/VFX workload; target owner's GTX 1650/16GB 30 FPS stable as hypothesis, not guarantee. PC/mobile input/readability, two-client test only if scoped.
- [ ] Rune test when approved: single change Fire 11→17s on all adapter examples then revert; no copied model or effects per weapon. Wings: deploy/land, energy/no-flight/combat/void/checkpoints. 
No implementation yet. Do not mark any box until actual test.
