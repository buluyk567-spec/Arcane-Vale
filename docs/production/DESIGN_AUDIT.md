# Design audit & open decisions

## 2 Januari 2027 • Koreksi dari prototipe

Gunakan [Silverfang R6](../combat/SILVERFANG.md). WP-SW tetap sama. Gerak, dash dan dua skill mengikuti bukti lokal. Durasi combo, jangkauan M1 dan koefisien lama dicabut karena memakai empat hit. Laporan Play Solo tidak membuktikan kesiapan multiplayer atau parry penuh. Catatan di bawah menggambarkan tahap desain sebelumnya.
31 Desember 2026 · [Back to roadmap](ROADMAP.md)

## Audit results
Canonical storyline, 8 named regions/cities/towers/dungeons, 26 main quests and 26 scenes, 35 named characters, 20 side quests and 20 scenes, 8 guild jobs, 24 optional encounters, 32 common + 8 elite + 16 bosses. All 16 bosses have in-game story scenes. Endgame Avarn and M17 are retained. 13 neutral weapon definitions, 24 unique affinity runes, 189 distinct item IDs, 12 wings. No weapon rarity; 8/6/6/4 rune rarity distribution. Full visual reference, top-down maps and normalized layout now in repo. 
Previous contradictory starter weapon/blueprint references replaced with Sword and Grimoire, weapon-free-tier blueprint entitlement. Old branches/files are Git history, not active design. One active main repo tree.

## Closed concept holes (draft)
- World layout image/data, progression order, access graph and room sequence.
- Combat input/state/timing starting sheet; reusable AI specification with punish windows.
- [16 boss combat profiles](../combat/BOSS_COMBAT_SYSTEM.md) and 94 named/identified moves or phase/recovery actions, with distinct styles, phase pools, conditional selection, shape/defense, draft timings, animation/VFX/SFX and counters. No final animation, code, numerical damage, hitbox dimensions, or engine tests inferred.
- RPG economy/loot/housing/life skill boundaries and UI/save/endgame outline.
- Visual lighting/asset pipeline, flight/mount/airship staged transport, P0→P8 plan.

## Owner decision — 31 Desember 2026
- Remove standalone Dodge, perfect dodge, C binding and its prototype i-frame/timing/resource values. Keep dash (Shift) for positional mobility without automatic invulnerability and weapon-compatible parry/guard (F). Dash tuning uses the owner's asset and playtest; boss attacks must remain avoidable by spacing/dash without invulnerability. Future Fist Flow trigger uses valid perfect parry or chain finisher; former mobility armor dodge-cost reductions provisionally apply to dash stamina cost only if the chosen dash charges stamina. These dependent substitutions are draft balancing, not approved final values.

## Important decisions still provisional / future deliverables
| Area | What is intentionally not final | When |
|---|---|---|
| Combat | Per-action frame data, animation/asset IDs, full skill/ultimate hitbox curves, enemy HP/damage/posture, boss parry response chance and timings | P0/P1 playtest first, then individual family/region |
| World | actual stud scale, elevation, map density, dungeon room geometry, NPC/encounter spawn coordinates and final collision; map labels/POIs are topology | W01 blockout then each zone |
| UI & camera | final HUD wireframes/mockups, character creator/fashion visuals, actual key bindings/camera tuning, cutscene shot transforms | P0/P1 |
| Progression | rank/EXP curve, exact drops, price/recipe economy and mastery rewards; proposed gold values and caps are hypotheses | P1 economics |
| Online / saves | concrete Luau module names, DataStore integration, place split, server capacities, multiplayer scaling, synchronization | actual Studio project |
| Art | production-ready meshes, rig, actual anim/audio/VFX assets, source/license manifest per imported asset, performance budgets | staged art pass |
| Optional systems | mount costs/stats, furniture catalog, deeper cooking/alchemy/fishing, guild/auction/event/raid; none blocks main story | only after owner approves |
| Rune balance | owner previously wanted higher rarity to feel stronger; current accepted design prioritizes distinctive effects and richer VFX without automatic power multiplier. Keep Rare viable; confirm before changing design | after Fire/Water test |

All new tuning proposals (control mapping, movement/dash/parry/feedback numbers, prices/currency/rank concept, mount names and room sequence) are **draft defaults, not owner-approved final balance**. Validate with Indra before committing runtime or future expansions. No Studio playtest, engine integration, APK, assets imported, performance result or final test claims. 
