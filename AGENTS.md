# Arcane Vale — guidance for coding agents
**Canonical branch: main.** Read the root README and the current task. This is a design-only repository; no shipped game or imported assets are implied. The old review branch is historical, not a second source of truth.

## Current playable reference

Use [Silverfang](docs/combat/SILVERFANG.md) for the current Sword build, [Control Map](docs/combat/CONTROL_MAP.md) for input and [Roadmap](docs/production/ROADMAP.md) for priorities. Check the actual local build before editing. Never convert unmeasured values to zero. [Roblox AI Director](https://github.com/buluyk567-spec/Roblox-AI-Director/blob/main/CONTEXT.md) supplies methods only. Update the canonical spec and dependent data in place. Link to them elsewhere. Retain one final deliverable per purpose, editable sources and required runtime exports. Use Git history for previous revisions. Avoid duplicate backup folders and repeated reports. Protect unique user assets and uncommitted work.

## Required reading by task
- [Game Design Document](docs/GDD.md), [Production Roadmap](docs/production/ROADMAP.md) and [Design Audit](docs/production/DESIGN_AUDIT.md).
- World: [atlas and visual maps](docs/world/README.md), [layout JSON](data/world/layout_data.json). World IDs stable; normalized coordinates are schematic, not Roblox studs. Do not trace concept art literally. 
- Combat/AI: [Combat](docs/combat/README.md), including [Control Map](docs/combat/CONTROL_MAP.md), [input binding data](data/combat/input_bindings.json), prototype action states and enemy/boss rules. For any boss task also read [Boss Combat System](docs/combat/BOSS_COMBAT_SYSTEM.md) and the selected ID in [dungeon move sheets](docs/combat/BOSS_MOVESETS_DUNGEON.md) or [field move sheets](docs/combat/BOSS_MOVESETS_FIELD.md); these give stable move IDs, draft timing, AI, counterplay and animation/VFX/SFX cues. Do not infer new keybindings independently.
- Story: [Story](docs/story/README.md), use quest IDs and screenplay together; preserve all canonical choices, flags and emotional ending.
- Equipment: [Items](docs/items/README.md) and [data/items](data/items/README.md). Exactly 13 no-rarity weapons including Fist and Revolver; Grimoire only magic. 24 fixed-affinity runes; no tier ladder/Staff/weapon rarity. One base model/moveset per family, one shared RuneResolver and VFX template/preset system. Read [modular integration](docs/items/MODULAR_INTEGRATION.md) and [owner audit](docs/builder-handbook/08-RUNE-REUSE-DAN-AUDIT.md).
- RPG/UI/save: [RPG Systems](docs/systems/RPG_SYSTEMS.md), [player experience and save](docs/systems/PLAYER_UI_AND_SAVE.md).
- Technical reference: [Codex Development Guide](docs/codex-development/README.md); read relevant references/workflow only. [Builder Handbook](docs/builder-handbook/README.md) educates owner; it does not authorize extra tasks.

## Boundaries
- P0: Silverfang R6 lab. After Sword, prioritize a limited W01 traversal and combat trial on a copy. Grimoire, enemies and full P1 remain planned until requested. P1: W01 Luminara, E101–103, D01 B01, M01–M04, six NPC, core HUD/quest/persist. Fire/Water modular test only after playable core and owner approval; RE01/02 if stable; optional wings sandbox after M04. No additional weapon/region/mount/ship/housing/raid until approved. Do not expand scope just because roadmap exists.
- Inspect local project and actual tools before modifying code or place. Preserve user work, back up assets, use separate test place/branch. Do not publish, overwrite place, install tools, change sync workflow or upload private assets unexpectedly.
- Before Roblox code verify [Creator Hub docs for agents](https://create.roblox.com/docs/llms.txt), [best practices](https://create.roblox.com/docs/best-practices.json), [Engine API index](https://create.roblox.com/docs/reference/engine/llms.txt).
- Prefer typed Luau modules; config/state machine; server authority for action, damage, rewards, quests, travel, save; client effects not authoritative. Runtime path and APIs depend on actual project.
- Use original/rights-cleared assets; reference only general principles. Run isolated reuse test (Fire cooldown changed once; check all adapters; revert), report actual module paths/diff/test. No claim of animation upload, live publish or Studio playtest without evidence. Never write production DataStore in prototypes.
- Run `python tools/validate_design.py` after changes to catalog/IDs/links, and actual Studio tests when available. Report passed, failed, not run separately; explain decisions in plain Indonesian.

Inspect → plan → smallest scoped change → test → report → next owner approval.
