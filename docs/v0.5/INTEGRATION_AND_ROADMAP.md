# Integration, validation & research

> **Superseded oleh [v0.6 — One Weapon, Many Runes](../v0.6/README.md) untuk weapon/rune dan progression senjata.** Bagian ini adalah arsip desain v0.5; jangan implementasi rarity/tier weapon, rune per tier, Staff atau P1 weapon lama. Wings, armor, accessories, consumables yang tidak konflik tetap berlaku. Data canonical ada di [v0.6/data](../v0.6/data/README.md).

[Return to v0.5](README.md)

## Scope and canon
v0.5 gear/flight draft extends v0.3 combat and v0.4 narrative. It defines new optional systems and content, not implementation approval for all of them. No new main mission or mandatory side quests, no unapproved rewrite of region names, boss lore or v0.4 dialogue/ending. Avarn remains final boss, fair in 3 phases. Field bosses optional; existing guaranteed story and cosmetic rewards preserved. 
- Workshop access: existing SAFE forge/guild network; not an extra required NPC. S02 optional starter quest stays intact; rune onboarding service available after M02 even if S02 not taken (when feature implemented).
- W01 proof-of-concept P0: SS and ST, 1–2 basic strikes, dodge/parry, state, one simple enemy, one boss. No entire items system before core.
- P1: W01 M01–04 E101–103 D01 B01, 2 weapon families, basic inventory, starter armor/forge. Test 2 starter runes Fire + Ice (C) after core; additional Water and rarity expansion only after prototypes. Wings optional W01 post-M04 separate gated sandbox milestone *after* core, no mandatory in P1. Optional RE01/RE02 after stable as already planned.
- Expansion stages: W02–W04 introduce 2–3 new families when existing works; W06 memento equipment/curses; W07/W08 wings/sky regions and later weapon/rare kit; W05 progression and ending. All 308 item records are full vision. Only enable items whose family and feature implemented, avoid UI for unavailable data unless clearly marked roadmap.
- P1 clearable without any rune/wings or optional field boss. Every boss grounded windows for all weapon classes. No skill class requirements or rare drop/story gating. Current final weapon variant Warden's Remnant after M16; no requirement to have mythic before fighting Avarn. 

## Suggested shared systems (names illustrative; inspect project)
- Catalog loader validates stable IDs, slot, tier/enum, prerequisites, reference material, effect and tooltip. Default/safety for unknown content (do not overwrite save when definition missing). Read JSON as data source and compile into typed Luau configuration later with explicit transform, not runtime parse untrusted external URL.
- InventoryService / EquipmentService / CraftingService: authoritative slots, item ownership, atomic costs+output, idempotent requests, recipe unlock flags, rollback/failed transaction, duplicate reward protection, versioned data saves, test data only.
- CombatActionService + WeaponFamilyConfig: shared action gates, hit and resource; weapon data separate from animation asset refs; VFX attach by family adapter, no duplicated moving physics.
- RuneResolver / StatusService: after verified damage, primary target selection, eligible trigger, cooldown snapshots, per-effect dispatch, target status expiry, boss resistance, reset/cleanup; no recursion, shared immunity. Local VFX event uses element + rarity + context. Tooltip generated from same config and human rule.
- WingController / ZonePermissionService: server permission, flight energy state/cooldowns, region ceilings, collision, no-fly boundaries, prediction/correction, rescue/landing, explicit combat lock; owner opt-in to flight test. No energy recharge on unauthorized geometry.
- Content sources for engine APIs: [Codex Development Guide](../codex-development/README.md) A/C/T/P groups; [Roblox effects](https://create.roblox.com/docs/effects), [Animation events](https://create.roblox.com/docs/animation/events), [Mover constraints](https://create.roblox.com/docs/physics/mover-constraints), [Network ownership](https://create.roblox.com/docs/physics/network-ownership). Check current behavior before implementation.

## Test matrix (draft; not yet run)
| System | Scenario / expected result |
|---|---|
| Weapon family | 1 strike hits once, misses and walls respected, different chain posture/reach; no duplicate dagger hit from both child models; all reachable boss phases. |
| Mastery | Basic defense always available; first normal play unlock meaningful options; no forced repeated farming. |
| Rune cooldown | Hit once/fire burn, repeated attacks in cooldown do not add proc; AoE and multi-hit one trigger; swap/die/travel doesn't reset cooldown. |
| Rune effect values | Tick count, duration, cap, immunity; tooltip exact; boss Ice doesn't freeze/slow attack, recovery posture conversion only legal. |
| Element VFX | All weapon adapters attach at correct bone, projectile effects local visual, idle safe only, 6 tiers clearer but never obscure cue, reduced effects toggle. |
| Gear craft | Invalid ownership/gate denied, failed transaction does not consume materials, preview confirms, slot restrictions, no duplicate reward. |
| Save migration | Missing definition/corrupt load gracefully handled, no production datastore overwrite, rune cooldown/flight reset not exploitable. |
| Wing flight | Actual ascend, hover, descend, glide, boost, controls; depleted energy emergency land; recovery only grounded; death/reconnect restores controls. |
| Zone security | SAFE top/side boundaries, challenge and field boss volume prohibit flight, no region skip, no bypass puzzle, no unauthorized flight at height; landing assist validated. |
| Combat + flight | Cannot deploy during combat; no aerial attack or healing exploit; legitimate enemy/hazard forced landing; optional route not objective bypass. |
| Co-op | Two clients see effects and wings smoothly; server rejects invalid movement and reward; shared boss state fair. |
| Performance | Compare one vs multiple players, regular vs high-tier FX, 30 FPS target on owner's GTX 1650/16 GB and mobile if tested. Record settings, frame time, memory, network. No promises based on design. |

## Reference research (30 Dec 2026)
Sources consulted via published stores/developer articles/wiki documentation, not copying game assets or movesets. External mechanics are inspiration only; Arcane Vale item names, moves, visuals, numbers and implementation are original design drafts.
| Source | Extracted design principle | How adapted |
|---|---|---|
| [Shadow Fight 2 — Nekki/Google Play](https://play.google.com/store/apps/details?id=com.nekki.shadowfight&hl=en) | Mobile fighting/RPG weapon variety and animated martial arts | Different attack reach, weight, stance, rhythm; 12 original archetypes including gauntlets, chain blade and bows; no proprietary moves or gear copied. |
| [Monster Hunter Wilds — official PlayStation overview](https://www.playstation.com/en-id/games/monster-hunter-wilds/) | Weapon classes supporting different gameplay and trade-offs | Mobility vs posture breaker vs precision, classless weapon choice; bespoke Arcane combos. |
| [Diablo IV — Blizzard 2.0 overview](https://news.blizzard.com/en-gb/article/24130178/the-2-0-ptr-what-you-need-to-know) | Trigger conditions and effects for rune customization | One Arcane Element Socket, cooldown based on validated hits, 6 ranks and elemental visuals. Not Diablo's Ritual/Invocation combination or offering system. |
| [Guild Wars 2 Secrets of the Obscure — ArenaNet](https://www.guildwars2.com/en/secrets-of-the-obscure/) | Unlockable flight mastery and environmental updraft/leylines | Local unlocked aerial routes and finite updrafts at restored anchor areas; no exact mounts or maps. |
| [Terraria Wings — official game wiki](https://terraria.wiki.gg/wiki/Wings) | Limited flight duration and grounded recovery | Dedicated wing energy, hover/boost/glide, assisted land and safe-zone restriction. No copied wing design. |

## Notes for owner
All numbers, names, recipe quantities, source choices, flight durations and loot expansion are draft creative decisions. Research is public product documentation; no code imported, no rigs/assets created, no gameplay or performance testing performed. Update GDD/actual production plan only after reviewed. For future UI/visual reference use original visual concept and inspect compatible assets only after rights checks.
