# Arcane Vale — Codex Development Guide
**Technical reading map and implementation playbooks for the coding agent** | 30 December 2026

This guide complements the developer-owner's [Builder Handbook](../builder-handbook/README.md). It is a curated external reference library plus an implementation workflow. It does not replace the game's design, make roadmap features mandatory, or claim any mechanic has been implemented/tested.

## Read in this order
1. [AGENTS.md](../../AGENTS.md) — standing repo conventions and scope.
2. [v0.3 combat & world design](../v0.3/README.md), [v0.4 story delivery](../v0.4/README.md); read only relevant linked specifications and preserve IDs.
3. [Source catalog](REFERENCE-CATALOG.md) — external primary sources sorted by task; which concepts transfer and what not to copy.
4. [Implementation playbooks](IMPLEMENTATION-PLAYBOOKS.md) — practical Roblox architecture, phased delivery, tests and failure handling.
5. [Toolchain and working workflow](TOOLCHAIN-WORKFLOW.md) — Studio MCP, Script Sync/Rojo choice, Blender pipeline, optional validation tools.
6. When editing game code, inspect the actual local project and the currently available engine APIs. These documents are not executable code.

## High-value official entry points for Codex
- [Roblox documentation index for agents](https://create.roblox.com/docs/llms.txt): route to the correct page instead of guessing API names.
- [Best practices machine-readable file](https://create.roblox.com/docs/best-practices.json): check current guidance before writing Luau.
- [Engine API index](https://create.roblox.com/docs/reference/engine/llms.txt): in-experience Luau APIs.
- [Build with a coding harness](https://create.roblox.com/docs/ai/coding-harness): official WaveSurvival starter and workflow (use as a workflow example, not as Arcane Vale's game design).
- [Studio MCP](https://create.roblox.com/docs/studio/mcp): set up a trusted agent connection if needed.
- [Official Roblox Resources](https://github.com/Roblox/resources): inspect examples and applicable license terms.
- [Luau language and type checking](https://luau.org/types/).

Prefer the Markdown representation of a specific Creator Hub page (.md suffix for documentation pages); use the docs index/search to find exact paths, don't load the enormous full documentation file. Engine API and external Open Cloud API are different. Check availability/deprecation and beta flags in the actual Studio/client.

## What to read for each task
| Task | Reference groups | Expected first deliverable |
|---|---|---|
| Core combat, parry, game feel | F, C, V, P | One weapon + one controlled target, reproducible tests |
| Monster & boss AI | A, C, P | One archetype + one boss, debug reasons and state |
| World, zone, dungeon | W, A, X | Greybox with traversal, readable landmark and collision |
| Mount, ferry, skyship | T, F, X | Ground mount / fixed-route experiment only when scoped |
| Blender animations, effects, sound | V, C | One rig plus one move validated in Studio before bulk assets |
| NPC, quest, cutscene, encounter | N, F, P | One end-to-end quest and scene with skip, failure and reset |
| UI, loot, persistence | N, F, P | Readable device-aware UI, reliable save/reward test |
| Optimization | P, X | Device measurements and comparable profiles, not guesses |
| Agent/tool workflow | F, X | Confirm correct repo, place, sync and test capability |

## Scope
Current design-only review branch retains P0/P1: arena first, W01 Luminara, 2 weapons, E101–103, D01 B01, M01–M04. RE01/RE02 only after core vertical slice is stable. Mounts, ships and additional biomes are reference material for later phases unless explicitly authorized. The final villain remains Avarn; retain the narrative designed in v0.4. Neither video talks nor examples grant permission to reproduce copyrighted content; adapt general game-development ideas into original designs.

**Reference audit:** links in the catalog were located using public documentation/search on 30 December 2026; external videos were identified from titles/descriptions (not frame-by-frame watched), and example projects/packages were not installed or executed. Refresh links and compatibility at use time.

## Arcane Vale v0.6 rune reuse audit
For all weapon/rune implementations read [Modular Integration](../v0.6/MODULAR_INTEGRATION.md) and [Owner audit](../builder-handbook/08-RUNE-REUSE-DAN-AUDIT.md), including shared definition change test and adapter-only additions; P0/P1 scope unchanged. Do not duplicate effects by weapon family.
