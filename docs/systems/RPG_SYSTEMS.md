# RPG systems and progression

[Equipment](../items/README.md) · [Story & quests](../story/README.md) · [UI/save](PLAYER_UI_AND_SAVE.md)

Scope and tuning draft. Combat and story do not require grinding life skills, rare drop, paid access or optional field boss. Story gates and stable IDs outrank character level.

## Progression and combat balance
- Player progresses via 26 quest flags, story-order chapter, discovered travel nodes, weapon unlocks, gear ownership, mastery, journal/collection. No weapon level or rarity. Character EXP from first clears and normal play: propose adventurer rank 1–30 as display/training breadth rather than mandatory power or content gate; prototype P1 can omit rank curve and store mastery progress only. Do not grant increased base weapon P with rank. Decide exact EXP thresholds with first slice economy/clear-time test.
- Weapon mastery = learning breadth (practice, cosmetic insignia, optional tactics), baseline basic, dodge and compatible defense always unlocked. Do not force repetition; no damage multipliers or class lock. Skills unlock through training/story at approved milestones; Grimoire 3 defaults, 5 later.
- Use main story guaranteed gear/material alternatives; higher armor/HP assists but never required rare drop. See [equipment defense/bonuses](../items/EQUIPMENT_AND_LOOT.md). Test early and final bosses with attainable gear, melee and Grimoire. Balance skill coefficients/recovery/posture using actual DPS/uptime and safe clear results.
- Postgame: all visited regions and services, M17 epilogue journal/replay, optional Atlas Trial non-canon rematch, field bosses, side quests and random encounters with maintenance/postgame variant; cosmetic and materials/collections, no resurrection or duplicate unique rewards. No endless mandatory grind loop; difficulty modes are later scope, not current promise.

## Inventory, economy and loot
- Data-driven canonical catalog; one main weapon set, one rune socket, armor five slots, two accessory slots + necklace, wing slot. Unique owned gear instance or entitlement, materials stack99 and consumables20 draft caps; quest/key items recorded separately, not sellable. Starter item and basic consumables from Guild. Stash overflow for guaranteed rewards, reject invalid unlock/shop action without consuming anything.
- Gold as sole regular currency. P1 tuning proposal: common encounter 3–8 gold + one common material when eligible; first main quest 30–80, first boss 100–150 + guaranteed story entitlement, optional help 8–20. Merchant starter salve 8, basic material 4–10, sell at 25–40% of buy; price caps and economy measured, numbers not canonical final. No negative balance or free crafting cycle. Boss repeat loot separate from one-time story; no required random drop. Actual rewards per quest are story definitions; tune numbers without changing narrative flags.
- Shop/craft service verifies ownership, recipe IDs, region flag, costs and inventory capacity, atomically consume and grant; idempotent request, log failure. Equip/unsocket at SAFE; same rune reused across weapons, socket one at a time. No weapon tier/upgrade or essence ladder, no durability penalty baseline. Gear duplicates may dismantle for Trace Dust per catalog; preserve entitlement/key items.
- First three consumables proposed vendor + quest bundle for P1; optional recipes: Salve (CON-01) 1 coastal fish (MAT-010) + 1 brine mote (MAT-003) or vendor; Seabreeze Tonic (CON-02) 1 brine mote (MAT-003) + 1 tideglass dust (MAT-004) or vendor; Saltwind Meal (CON-03) via vendor until cooking. P1 always offers vendor/quest supply, not required fishing or crafting; actual craft recipe after economy test. All other consumption quantities and drops defined per approved release. Cooldown category prevents stacking healing/resource/ward with duplicate items.
- PvP, player-to-player trading, auction and premium economy disabled baseline. If eventually approved, escrow/atomic transaction, dupe/rate limit, trade confirmation, bound item rules; monetization cosmetic only.

## Optional life skills
| Skill | Gameplay loop | Unlock direction / output |
|---|---|---|
| Fishing | interact at spot → cast → readable timing/tension action → catch or retry → sell/cook/collection | W01 S03 Nessa, two starter catches represented by MAT-010 until item expansion; optional cash/material |
| Gathering | interact named node after short wind-up; personal reward and respawn timer | W01 driftwood, W02 wheat/orchard, W03 herbs etc. |
| Mining | aim/interact node with simple feedback/2–3 hits, no idle waiting | W04 mining focus; W01 copper via quest/vendor or simple node |
| Blacksmithing | blueprint + ingredients → preview → deterministic craft | W01 forge Bram, no weapon tiers, one neutral base per family |
| Cooking | choose ingredients/recipe, short action, one food buff active | W02 Pippa, availability gating; no compulsory buff |
| Alchemy | recipe/preview, potion with shared category cooldown | W03 Yara/Alchemy Cottage; no mandatory rare boss ingredient |
| Trading | NPC vendors buy/sell, route flavor, optional jobs | W02 merchant, no player market baseline |

Mastery levels in professions are roadmap (breadth/collection and convenience), not required power. P1 only fishing one spot and basic forge; remaining recipe catalog and node locations assigned when region approved. Quest reward alternatives avoid softlock if any optional system is disabled.

## Living world, housing and collection (later)
- NPC schedules: home anchor/service anchor/short local task; main NPC never unavailable due to time. Town state after chapter is personal overlay or instance; avoid shared irreversible world change. Shop/service prompt hidden if not implemented, always leave story/dialogue.
- Housing draft: personal instanced cottage unlocked after complete regional arc; no public land competition. Decor slots/placement grid, storage/lights/forge/kitchen/garden optional features; server validate bounds and item ownership, undo/remove, no duplication. Earn furniture via quest/craft and optional trophy. Exact furniture catalog/unlock cost later.
- Mounts see [transport](../world/DUNGEONS_AND_TRANSPORT.md). Collect journal plants/fish/bestiary, achievements, cosmetic fashion and region reputation as optional breadth. No companion AI at first; postgame world events/raids/festivals/guild/auction are later proposals requiring scope approval.
