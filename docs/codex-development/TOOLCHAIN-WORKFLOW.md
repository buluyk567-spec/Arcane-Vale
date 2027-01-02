# Toolchain and workflow — Codex + Studio + Blender
[Back](README.md) | [Reference catalog](REFERENCE-CATALOG.md)

This is a proposed setup guide, not an installation or migration. The current review repo is design documentation; inspect actual game workspace before selecting tools. Aim for no unnecessary paid tools and avoid adding dependencies or background servers without need. Verify versions and access when performing setup.

## Priority
| Priority | Tool | Reason / official or project source |
|---|---|---|
| Essential | Roblox Studio + built-in MCP | Agent can use documented tool operations on the intended open place when connection exists. [Official](https://create.roblox.com/docs/studio/mcp) |
| Essential | Codex + Git/GitHub | Local source editing, plan, review and reproducible commits. [Prompting guide](https://developers.openai.com/cookbook/examples/codex/codex_prompting_guide) |
| Essential for custom art | Blender | Model/rig/animate, automate with [bpy](https://docs.blender.org/api/blender_python_api/), export FBX/test import. |
| Pick one sync workflow | Roblox [Script Sync](https://create.roblox.com/docs/scripting/sync) or [Rojo](https://create.roblox.com/docs/projects/rojo) | Source control + Studio synchronization. Don't let both manage the same folders. |
| Essential testing | Studio Output, [Testing Modes](https://create.roblox.com/docs/studio/testing-modes), [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler), [Network Simulator](https://create.roblox.com/docs/studio/network-simulator) | Observe actual errors, gameplay, multi-client latency and performance. |
| Optional | [StyLua](https://github.com/JohnnyMorganz/StyLua/blob/main/README.md) | Consistent formatting for Luau. Not a correctness check. |
| Optional | [Selene](https://github.com/Kampfkarren/selene), [Luau CLI](https://luau.org/getting-started/) | Static checks; not substitutes for Studio; choose compatible configuration. |
| Optional | [Wally](https://github.com/UpliftGames/wally) | Dependencies only if one is actually justified. |
| Optional | [TestEZ](https://roblox.github.io/testez/) or current compatible test runner | Unit tests of pure rules, FSM and calculations; inspect maintenance status and project fit first. |
| Optional | [Roblox Animation Capture](https://create.roblox.com/docs/animation/capture) | Can provide keyframe starting points from owner-created/authorized video; cleanup and import test still necessary. |

No third-party Roblox MCP required: use Roblox's own official server. Blender can be scripted directly by Codex via Python if local Blender access exists; an additional Blender MCP is optional only after reviewing provider, permissions, trust, installation source and need. Never expose account secrets, private places, or arbitrary local file access to unknown tools.

## Step A — establish actual workspace
1. Confirm local clone path, branch (main or approved development branch), current git status and backup of place/assets. Confirm which files are canonical.
2. Open a disposable Baseplate/Combat Sandbox place separate from the main map. Confirm installed Roblox Studio version and that the owner is signed in. Follow official MCP setup; if the client supports Quick Connect, select Codex CLI per documentation. Use trusted local connection and the explicit place/Studio ID. Do not publish or overwrite the existing place to test tooling.
3. Verify: list Studio instances, inspect chosen place, create a harmless test script/part only in sandbox with owner request, execute a playtest and inspect Output, remove test object afterward. If unavailable, report exact blocker and provide reproducible manual steps rather than claim connection.
4. Read official [coding harness tutorial](https://create.roblox.com/docs/ai/coding-harness) and optional [video walkthrough](https://create.roblox.com/docs/videos/how-to-start-coding-with-ai-on-roblox-mcp). Its WaveSurvival starter gives useful folder conventions; use as reference, do not replace existing project.

## Step B — choose sync strategy
**Option 1: Studio-native Script Sync + MCP (suggested minimal initial workflow if supported).** The official coding harness guide shows local folder mappings for ServerScriptService, ReplicatedStorage and StarterPlayerScripts. Confirm availability/settings and test script synchronization in both desired editing directions, file/folder conflicts and deletions. Script Sync manages scripts, not necessarily all environment objects/assets. Keep backup/version strategy for Studio-built maps.

**Option 2: Rojo partial management + MCP (suggested when the project requires stronger filesystem tooling).** Git is source of truth for managed scripts, Studio for maps/assets. Define exact managed paths. Use Rojo's official/community guide, pin versions, set safe mapping/ignore rules, test sync with new place or duplicate. Explicitly configure paths before linking real Studio services; do not wipe manually built instances. Fully managed Rojo is only an approved migration after reviewing scope and backups. Do not use Script Sync and Rojo simultaneously on the same files.

Choose based on actual current setup; don't introduce a new sync tool if existing workflow is proven. Do not install tools in the user's workspace as a side effect of reading this guide.

Example development tree (illustrative, not created):
```
Arcane-Vale/
  AGENTS.md
  docs/                         # approved story/design/reference
  src/
    shared/                     # typed config, common contracts
    server/                     # authoritative actions, damage, AI, quests, saves
    client/                     # input, UI, camera, presentation
  assets/                       # manifest or rights-cleared source files per policy
  tests/                        # pure rules / Studio test runner when configured
  default.project.json          # only if Rojo chosen
```
A Script Sync project might map different names directly to Roblox services. Respect actual verified folder layout. Decide how .blend/FBX and .rbxl/.rbxlx are backed up/managed; avoid syncing binary churn to ordinary Git if unsuitable. Keep an asset manifest with ID, author/source, license/ownership, export info, rig and importing place.

## Step C — Blender pipeline
1. Owner opens installed Blender; confirm version, access and target model/rig. If Codex can run Blender CLI or bpy locally, use scripts for controlled asset creation/export; if not, provide script and steps the owner can run.
2. Produce one original object/rig and one movement animation before bulk assets; maintain a single editable source per asset and use version control for revisions, preview front/side, verify deformation and export settings.
3. Import FBX to sandbox using official Roblox requirements; verify orientation, scale, bone names, grip/attachment, animation playback, permissions and marker timing. Save record of source and approved asset version. A rig mismatch is a reason to fix pipeline, not generate dozens more animations.
4. Iterate with owner feedback; video links are evidence/reference only, extract abstract rhythm/pose principles, not copyrighted assets or motions verbatim.

## Step D — repeatable build cycle
- Read task and use catalog references → plan small feature → implement code in canonical place → sync/inspect correct Studio instance → playtest and record console/screenshots/profiler → owner reviews feel → tune → commit with message.
- Do not claim remote/connected tooling can control the user's local Studio/Blender unless connection is confirmed. The task should still progress using documentation/specs and clear scripts/tests when direct access is absent.
- If introducing a dependency, document reason, exact tested version/license, integrity/trust, alternatives and removal path; no package/autoupdate until approved. Pin if actually used.
- On user device measure memory/frame time; don't run high-poly Blender preview + large multi-client game simultaneously without checking memory. Compare in isolation and avoid performance conclusions from development tools alone.

## Quick prompts
- “Use AGENTS.md and codex-development guide. Inspect my current Studio connection and repo before changing anything. Tell me whether existing Script Sync/Rojo workflow is active; don't migrate it automatically.”
- “Build the P0 attack sandbox using refs C01–C07, F06 and P01–P02. Show hitbox and logs, test hit/miss/parry, report what ran.”
- “Review the imported rig using V03–V06. Validate one original animation and contact timing; don't build the whole moveset yet.”
- “Use A01/A04/A06 to propose a boss controller with state gates and legal move scoring, compare simple FSM vs utility, then implement only agreed P0.”
