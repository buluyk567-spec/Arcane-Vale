# Modular combat + rune integration (Codex implementation plan)
[Kembali](README.md)

## Goal: author once, compose many
Think of equipment as `WeaponId + optional RuneId`, not e.g. FireSword and IceSword. Weapon data is stable; rune ownership + equipped reference cached server-side. Example:
| Combination | Mesh / animation set | Shared rune behavior | visual anchors |
|---|---|---|---|
| WP-SW + RUN-FL | Sword | Fire Burn 9%P ×3 ticks, 11s CD | blade edge and root |
| WP-WH + RUN-FL | Warhammer | EXACT SAME Fire resolver and cooldown | hammer head surface and swing endpoints |
| WP-BW + RUN-FL | Bow | EXACT SAME Burn on valid arrow impact | bow focus, arrow trail, target proc |
| WP-TM + RUN-FL | Grimoire | EXACT SAME Burn on direct spell damage | book glyph, projectile/area perimeter, target proc |
| WP-FI + RUN-FL | Fist | EXACT SAME Fire resolver and cooldown | glove/wrist idle, active hand or foot attachment for punches/kicks |
| WP-RV + RUN-FL | Revolver | EXACT SAME Burn on valid shot impact | muzzle/shot tracer, target proc; charge/reload unchanged |
| WP-SW + RUN-IC | Sword unchanged | Ice Freeze or boss posture | same Sword anchor interface |
The attack chain, hitbox, reach, attack speed, startup, recovery, root motion, damage coefficient, skill names and model never change by rune. Damage/status side-effect comes independently from the proc. No new mesh or animation to wield each combination. Visual effect is original prefab (not new physical mesh), shared palette, normalized radius, local attachment offsets, context variants idle/trail/impact. For dual weapons attach visual on both, single authoritative hit & socket.

## Authoring layers (illustrative, not actual scripts)
1. WeaponModels/WeaponFamilyConfig: rig, animation IDs, timings, hitboxes, moves, weapon resource & skill predicates. One model each family. No elemental clones. Equip gives one base model (SS/DB/FI are paired assembly).
2. WeaponVisualAdapter per weapon: standard anchor interface Root, EffectStart, EffectEnd, ProjectileOrigin (optional), Surface/AreaCentroid. Sword/Katana edge endpoints, hammer head anchors instead of sword tip, chain weapon segments bounded; bow arrow anchor, Tome book glyph/projectile cast. Scale based on weapon bounds, not player collision. Adapter receives contextual event and attaches/pools preview/idle/trail/hit; no bespoke per combination. Use Roblox Attachments/Trail/ParticleEmitter/Beam; multiple contexts from same rune preset, scale/clamp, no new physics parts each particle, no lighting spam. Use placeholder props/VFX first.
3. RuneCatalog: ID, fixed rarity, effectKind, parameters, recipe and three VFX presets. One source per rune. StatusService implements shared reusable effect kinds (dot, burst, chain, delayed, mark, skillmark, barrier, heal, freeze, pull, resource, mobility, posture etc). 24 definitions != 24 completely separate systems. One generic VFX factory/event with effect preset and anchor context. Per-rune unique shape can require content authoring, not weapon redesign.
4. Combat pipeline: client Input → CombatActionService validate state, equipped weapon, stamina/Focus and animation timing → server ray/sweep/projectile/cast verifies target/hit once → apply base damage → if eligible direct hit and not in global or affinity cooldown, RuneResolver reads server socket and snapshots P → apply bounded status/proc with boss conversion and cooldown → emit minimal visual event (owner, rune ID, action id, target pos, context); clients render shared VFX. Never trust client hit, socket, clock, target count or damage.
5. InventoryEquipment server validates ownership/gate, safe zone, swaps atomically; owned rune can be unbound free, one active socket across paired set. Save only ID and active rune slot, not derived variant or serialized catalog. Visual event cancellation on unequip/death/teleport; no cooldown reset, cleanup status/markers. Server rejects out-of-combat/EQ race, charge duplicate etc. No DataStore production writes in prototype.

## Code/data cost expectation
v0.5 proposed 72 weapon records and 72 rune records, with six model/tier specifications each. v0.6 13 base model specs (=82% fewer weapon records), 24 rune defs (=67% fewer rune records), 13 adapter configurations and shared effect library. 312 combinations (325 states with neutral), one animation set per family. Not 312 assets; still test compatibility across all combinations and author 24 effect presets. Effort reduction estimate pertains to definitions, not guaranteed developer hours. Shape-dependent artwork, animation and VFX budget work remains.

## Canon and rewards
- Quest IDs, world sequence W01→W02→W03→W04→W06→W07→W08→W05, NPC, story, 16 bosses, optional encounters all unchanged. Preserve original reward flags and blueprint names: Tideforged, Roadwarden, Heartroot, Embersteel, Mournguard, Windweave, Stormlink, Warden's Remnant. Existing armor recipes use names as before. Any historic weapon blueprint/Staff variant in story or reward text means recipe unlock/training access, themed profile/title/insignia and ordinary materials for base item/rune; no old rarity tier, no Staff executable item. Warden's Remnant after M16 retained as meaningful nonweapon badge/blueprint entitlement and armor/wings/material support, not P250. If item-name dialogue requires change later, replace only item description, preserve story and emotional scene. No retroactive new mission/mandatory elite grind.
- Equipment non-weapon remains v0.5 rules except no weapons/essence ladders. Armor/wing/accessory rarity still allowed; do not tie combat P to them. Use existing caps and defense formulas; in any formula P=100 shared; no regional tier base power. Ensure higher armor HP/defense not mandatory upgrade; test main bosses with neutral basic gear or accessible story armor where appropriate.
- Wings unchanged: M04 optional unlock, no SAFE, CHALLENGE or combat flight, no quest skip. Use [v0.5 wings design](../v0.5/WINGS_AND_FLIGHT.md) with [canonical data](data/wings.json). Non-weapon recipes valid; old MAT-062..073 no active refs.

## Scope
P0 sandbox: Sword + Grimoire neutral light/heavy, basic move/lock/dodge and parry on Sword, Grimoire ward if needed, one target. Establish game feel, cast movement/camera, one hit per strike, valid damage. P1 W01 M01–04 E101–103, D01 B01, default three Grimoire spells, core inventory. **Fire/Water modular prototype only after core** (after M02 narrative unlock; can be implemented as separate post-core sprint). P1 Sword & Grimoire only (Sword & Shield roadmap) to focus movement. Optional RE01/RE02 after stable. Flight as separately authorized prototype post-M04. 
- First prove Fire on Sword and Warhammer adapter placeholder in sandbox (not full WH P1 moveset), plus Tome projectile. Keep test models separate. Then swap Water on same Sword, compare damage/animation/hitbox unchanged. Ice experimental test dummy boss freeze-conversion before gated W04, no in-game early unlock. No new regions/NPCs/bosses before slice.
- Add one archetype at a time (e.g. shield shares Sword grip but unique defense, Katana draw, Warhammer heavy, Bow ranged). Iterate artifact controls and author spell presets after baseline. Then release region-gated runes and weapon families, no need to build all simultaneously.

## Acceptance (planned, not run)
| test | Expected |
|---|---|
| neutral vs Fire Sword, repeated light/heavy/skill | identical base timings, damage coefficients, animations/model/hitboxes; status after first valid hit; Fire 11s cooldown |
| same Fire sword / hammer / bow / tome | same resolver ID, stats, proc cooldown. anchors scaled, visual correct, no wrong bone or clipping |
| rapid daggers, paired strike, Tome burst/AoE | one proc per action with primary target and explicit cap; cooldown persists across swap, death/travel |
| all 13×24 permutations and 13 neutral | all valid IDs, attach interface, no missing VFX presets/errors, no unexpected damage multiplier; scripted data check followed by representative Studio playtest and per-family visual smoke |
| freeze/pull/slow/time | hard CC immunity, boss posture legal window, boss stays in arena and animation/time unchanged, no skip |
| balance all 12 | same P, target mixed effective DPS 90–110% median (single target), resource and uptime, test burst/posture, defense, mobility, reach and crowd; revise coefficients rather than tier |
| Grimoire loadout | only 3 active slots, same cast with every rune, paid casts share Focus, utility costs opportunity, no infinite heal/ward/markers |
| safe / reconnect / equip | no damaging proc SAFE, cooldown survives swap/rejoin, server validates and returns rune safely, status/VFX cleanup |
| wings & old reward | no weapon tier, prior flags/reward names preserved, no flight during combat/SAFE, P1 neutral completion |
Measure performance on low-end/mobile, local VFX reduced/culling, latency, frame timing and server CPU/reliability; no promise before Studio testing.

## Owner audit / definition of done for Rune reuse
Read [08 — Rune reuse and audit](../builder-handbook/08-RUNE-REUSE-DAN-AUDIT.md). Project must use one authoritative RuneCatalog and server RuneResolver/cooldown/status path; client uses shared VFX template/preset factory. Add Fist hand/foot roles and Revolver muzzle anchors via generic adapter data, not new effect code. The same canonical Fire fixture (test only 11s → 17s) must change timing on Sword, Fist, Revolver, Bow, Warhammer and Grimoire **without editing weapon definitions or VFX per combo**. Runtime clones are expected; track template source ID/config version and test actual damage/event logs, not merely renamed files. Report exact module paths/imports, git diff, static duplication scan plus test results; revert fixture and verify baseline. Do not claim playtest unless run.
