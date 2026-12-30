# Reference catalog for Codex
[Back](README.md) | [Implementation playbooks](IMPLEMENTATION-PLAYBOOKS.md)

Research date: 30 December 2026. Sources are starting points, not an assertion that all APIs, code or packages are compatible with the owner's installed tools. For a task, read the smallest relevant sources, cite the actual API and design principle in the build report. Use primary Roblox docs before community tutorials. External descriptions/talks are methodology references; do not pretend to know the full video without reading/watching accessible material.

## F — Foundation, official AI workflow, architecture
| ID | Source | Extract for Arcane Vale |
|---|---|---|
| F01 | [Roblox docs agent index](https://create.roblox.com/docs/llms.txt) | Targeted documents, current normalized paths, engine vs Open Cloud, deprecated APIs. |
| F02 | [Roblox AI accelerated workflows](https://create.roblox.com/docs/ai/accelerated-workflows) | Official coding-agent workflow. |
| F03 | [Coding harness / WaveSurvival starter](https://create.roblox.com/docs/ai/coding-harness) | Project layout, Script Sync, MCP, Git verification. Download/inspect starter only when needed; retain our project identities. |
| F04 | [Studio MCP setup](https://create.roblox.com/docs/studio/mcp) | Connection, tool discovery, supported operations, explicitly target Studio instance. |
| F05 | [Developer onboarding](https://create.roblox.com/docs/onboarding/developers) | Client/server, replication, inputs, physics, streaming. |
| F06 | [Client-server security](https://create.roblox.com/docs/scripting/security/client-server-boundary) | Validate requests/range/timing/rate and server-owned combat/reward outcomes. |
| F07 | [Luau types](https://luau.org/types/) | Typed config, result types and state; match existing project's conventions. |
| F08 | [Roblox Resources](https://github.com/Roblox/resources) | Official examples; inspect only relevant sample, license and asset restrictions. |
| F09 | [Codex prompting / AGENTS.md](https://developers.openai.com/cookbook/examples/codex/codex_prompting_guide) | Durable repository instructions, clear verification instructions, task-scoped change. |

## C — Combat, movement and game feel
| ID | Source | Extract |
|---|---|---|
| C01 | [Official gameplay scripting curriculum](https://create.roblox.com/docs/tutorials/curriculums/gameplay-scripting) | Real project structure from laser tag: state, player lifecycle, weapon data and hit detection. Not a ready melee system. |
| C02 | [Detect hits](https://create.roblox.com/docs/tutorials/curriculums/gameplay-scripting/detect-hits) | Understand instantaneous/projectile checks and validation. Implement original melee sweep/volume and per-strike registry. |
| C03 | [Raycasting](https://create.roblox.com/docs/workspace/raycasting) | Geometry queries, filters, LOS; client streaming can affect what is detectable. |
| C04 | [OverlapParams](https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams) | Box/radius/part overlap filters; don't mistake bounds for exact sword geometry. |
| C05 | [Input](https://create.roblox.com/docs/input) | Input action mapping across keyboard, controller, touch; keep controls configurable. |
| C06 | [Characters](https://create.roblox.com/docs/characters) | Humanoid and Character Controller Library context. Verify availability and evaluate need rather than replacing the working controller automatically. |
| C07 | [Animation events](https://create.roblox.com/docs/animation/events) | Marker synchronization for wind-up, hit windows, recovery and effects. |
| C08 | [Customize camera](https://create.roblox.com/docs/workspace/camera) | Local camera/FOV/cinematic, restoring control. |
| C09 | [Effects](https://create.roblox.com/docs/effects) | Particle, beam/trail and lighting primitives. |
| C10 | [Audio objects](https://create.roblox.com/docs/audio/objects) | Spatial and non-spatial audio; choose compatible architecture. |
| C11 | [The Art of Screenshake — Jan Willem Nijman/Vlambeer](https://www.youtube.com/watch?v=AJdEqssNZ-U) — video, engine-agnostic | Study how small feedback changes change perceived feel. Use restraint: compare no FX vs hitstop, sound, hit reaction, targeted shake, readability. Do not recreate demo game. |
| C12 | [Weapons Kit](https://create.roblox.com/docs/resources/weapons-kit) | Optional example of projectile weapon architecture, not melee base; Limited Use License, review before any reuse. |

**Practical study:** prototype one attack from zero without polish; add effects individually so playtesting shows what helps. Exact timing, hitbox and cancel rules are our implementation, not copied values.

## A — Monster, boss and encounter intelligence
| ID | Source | Extract |
|---|---|---|
| A01 | [Roblox pathfinding](https://create.roblox.com/docs/characters/pathfinding) | Agent dimensions, waypoints, blocked-path recompute, cost modifiers. |
| A02 | [Unreal Behavior Tree overview](https://dev.epicgames.com/documentation/unreal-engine/behavior-tree-in-unreal-engine-overview) | Sensing/context vs decisions vs execution; blackboard and prioritized branches. Use ideas only, not Blueprint APIs. |
| A03 | [Unreal EQS quick start](https://dev.epicgames.com/documentation/unreal-engine/environment-query-system-quick-start-in-unreal-engine) | Score candidate positions using distance/LOS/accessibility for ranged enemies; implement with Roblox queries/nav. |
| A04 | [Improving AI Decision Modeling Through Utility Theory, GDC 2010 slides](https://media.gdcvault.com/gdc10/slides/MarkDill_ImprovingAIUtilityTheory.pdf) | Dave Mark/Kevin Dill: scoring competing choices. Gate illegal states first and expose reasons. |
| A05 | [Halo Infinite bots: GDC 2022](https://www.gdcvault.com/play/1027689) · [slides](https://media.gdcvault.com/GDC%2B2022/Speaker%2BSlides/ThinkingLikePlayersHowHaloInfinitesBotsMakeDecision_ChinDeyerle_Brie.pdf) | Production example of situational decisions and shared context. Transfer high-level selection concepts, not game-specific rules or assets. |
| A06 | [Boss Up: Boss Battle Design Fundamentals and Retrospective (GDC 2018)](https://www.gamedeveloper.com/design/video-boss-battle-design-fundamentals) · [video](https://www.youtube.com/watch?v=48Ymh4Ge5j8) | Itay Keren's design discussion: make boss encounter meaningful and memorable. Study readable challenges, learning/fairness; define original boss moves. |
| A07 | [Mastering Boss Fight Design: From Concept to Implementation](https://www.youtube.com/watch?v=fHRx7dUhwkk) — Game Industry Conference talk | Example workflow from concept to an Unreal prototype; adapt the process and documentation, not exact fights or code. |
| A08 | [The Level Design Book: Encounter](https://book.leveldesignbook.com/process/combat/encounter) | Combine distinct enemy roles, spacing, waves and tactics instead of filling the map with clones. |

Do not add behavior trees AND utility scoring AND a large FSM for every creature by default. Baseline: simple FSM + selected legal moves. Add small decision scoring for boss/ranged when a playtest demonstrates value. A05 is evidence of a design approach, not access to Halo's source.

## W — World building, map/dungeon design
| ID | Source | Extract |
|---|---|---|
| W01 | [Roblox environmental art curriculum](https://create.roblox.com/docs/tutorials/curriculums/environmental-art) | Greybox, polished assets, assembled environment and optimization with example place/assets. |
| W02 | [The Level Design Book: process overview](https://book.leveldesignbook.com/process/overview) | Layout, blockout, art and lighting stages independent of engine. |
| W03 | [The Level Design Book: Blockout](https://book.leveldesignbook.com/process/blockout) | Sketch, scale figures, primitive layout, playtest, iterate. |
| W04 | [The Level Design Book: Combat](https://book.leveldesignbook.com/process/combat) | Arena roles, encounter composition and recovery spaces. |
| W05 | [Roblox Terrain Editor](https://create.roblox.com/docs/studio/terrain-editor) | Build/edit terrain, test heightmap/colormap only after scale plan. |
| W06 | [Instance streaming](https://create.roblox.com/docs/workspace/streaming) | Loading nearby Workspace content, model streaming behavior; server-side spawning/AI must be managed separately. |
| W07 | [Teleport between places](https://create.roblox.com/docs/projects/teleport) | Region boundaries, errors, arrival and current Studio teleport test support/limitations. |

Use the design atlas rather than borrowing a map from another game. For original sky islands, use landmark silhouettes, directed vistas, safe fall/arrival policy and intentional route connections. For the dark/giant-skeleton biome, study visual composition and readable enemy contrast; no replica of Elden Ring/Bloodborne locations.

## T — Transportation, mount, airship
| ID | Source | Extract |
|---|---|---|
| T01 | [Roblox Seat](https://create.roblox.com/docs/reference/engine/classes/Seat) | Rider seat binding and state; test custom rider pose, safe dismount and ejection. |
| T02 | [VehicleSeat](https://create.roblox.com/docs/reference/engine/classes/VehicleSeat) | Vehicle input and motor constraints; not required for a creature mount. |
| T03 | [Mover constraints](https://create.roblox.com/docs/physics/mover-constraints) | LinearVelocity, AlignPosition, AlignOrientation and physical force choices. |
| T04 | [Mechanical constraints](https://create.roblox.com/docs/physics/mechanical-constraints) | Moving platform/vehicle components and physical connections. |
| T05 | [Network ownership/security](https://create.roblox.com/docs/scripting/security/network-ownership) | Simulated physics ownership, responsiveness and validation. |
| T06 | [TweenService](https://create.roblox.com/docs/reference/engine/classes/TweenService) | Interpolated properties for scripted movement/camera; a tweened or pivoted model alone doesn't solve passengers standing on the deck. |
| T07 | [Teleport between places](https://create.roblox.com/docs/projects/teleport) | Cross-place transport, destination validation and retry. |

For a narrative voyage, prefer a fixed route/cinematic transition. Only develop walkable moving decks or freely piloted airships when needed; test passenger synchronization independently.

## V — Blender, animation, visual and sound production
| ID | Source | Extract |
|---|---|---|
| V01 | [Blender Manual](https://docs.blender.org/manual/en/latest/) | Modeling, armatures, skinning, keyframes, material, export; match local version. |
| V02 | [Blender Python API](https://docs.blender.org/api/blender_python_api/) | bpy automation for mesh/rig/animation/export. Test on a copy of .blend file. |
| V03 | [Roblox export requirements](https://create.roblox.com/docs/art/modeling/export-requirements) | FBX settings and specifications; choose category appropriately for model vs avatar. |
| V04 | [Roblox Importer](https://create.roblox.com/docs/studio/importer) | Import meshes, rig/skin, material and animation data; validate scale, root, orientation, permissions. |
| V05 | [Animation Editor](https://create.roblox.com/docs/animation/editor) | Poses, transitions, event markers and publishing. |
| V06 | [Animation capture](https://create.roblox.com/docs/animation/capture) | Possible keyframe starting point from authorized recording, with manual cleanup; check scope, feature status, user recording rights. |
| V07 | [Roblox Effects](https://create.roblox.com/docs/effects) | Grounded VFX, attachment, trail, particles. |
| V08 | [Roblox Audio](https://create.roblox.com/docs/audio/objects) | Sound cues, positional SFX, music vs ambient playback; use original/licensed assets only. |

Video reference input: use a description of poses, frame timing, force, rhythm and direction. Use original or authorized recordings for capture, not extraction of protected game animations. No ripping game assets, soundtrack or cutscenes.

## N — Narrative, quests, cinematics, RPG systems and UI
| ID | Source | Extract |
|---|---|---|
| N01 | [Proximity prompts](https://create.roblox.com/docs/ui/proximity-prompts) | Interaction prompts with cross-input awareness. |
| N02 | [Dungeon Delve tutorial and sample](https://create.roblox.com/docs/tutorials/use-case-tutorials/ui/proximity-prompts) | Example interactable doors/puzzles; inspect event routing, not copy dungeon layout. |
| N03 | [Camera](https://create.roblox.com/docs/workspace/camera) | Scriptable local camera path, restore camera after scene. |
| N04 | [UI design curriculum](https://create.roblox.com/docs/tutorials/curriculums/user-interface-design) | Wireframes, visual language, UI implementation and information hierarchy. Original Arcane Vale UI. |
| N05 | [DataStore](https://create.roblox.com/docs/cloud-services/data-stores) | Progress/inventory persistence, cross-place access, failures, separate test data. |
| N06 | [Client-server security](https://create.roblox.com/docs/scripting/security/client-server-boundary) | Verify quest state, interactions, inventory and reward claims; no arbitrary client rewards. |
| N07 | [Gameplay scripting curriculum](https://create.roblox.com/docs/tutorials/curriculums/gameplay-scripting) | Event/lifecycle patterns for quest triggers and encounter cleanup. |

Follow Arcane Vale's v0.4 screenplay first: specific dialogue, boss stories, random encounters, skip/journal obligations. These sources provide implementation primitives, not a drop-in story engine.

## P — Testing, performance, security
| ID | Source | Extract |
|---|---|---|
| P01 | [Studio testing modes](https://create.roblox.com/docs/studio/testing-modes) | Local playtest, client/server toggle and multiple clients. |
| P02 | [Network Simulator](https://create.roblox.com/docs/studio/network-simulator) | Latency/jitter/loss experiments. Check tool compatibility; report exact conditions. |
| P03 | [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler) · [walkthrough](https://create.roblox.com/docs/performance-optimization/microprofiler/use-microprofiler) | Identify expensive animation/physics/scripts/render tasks using frame timing. |
| P04 | [Instance streaming](https://create.roblox.com/docs/workspace/streaming) | Streaming-related client tests. |
| P05 | [Client-server security](https://create.roblox.com/docs/scripting/security/client-server-boundary) | Remote validation and rate limits. |
| P06 | [Luau CLI/static analysis](https://luau.org/getting-started/) | Test pure logic and type-check where available; not a full Roblox runtime. |
| P07 | [TestEZ documentation](https://roblox.github.io/testez/) | Optional historical BDD test framework. Check maintenance and compatibility before adopting. |

## X — Workspace and optional development tools
| ID | Source | Extract |
|---|---|---|
| X01 | [Roblox Script Sync](https://create.roblox.com/docs/scripting/sync) | Official script filesystem workflow; check beta/status locally. |
| X02 | [Roblox guide to Rojo](https://create.roblox.com/docs/projects/rojo) · [Rojo repo](https://github.com/rojo-rbx/rojo) | Partial code-driven sync vs fully managed game; pin versions and prevent destructive overlap. |
| X03 | [Wally](https://github.com/UpliftGames/wally) | Community package manager, optional when actually adding dependency. |
| X04 | [StyLua](https://github.com/JohnnyMorganz/StyLua/blob/main/README.md) | Deterministic Luau formatting. |
| X05 | [Selene](https://github.com/Kampfkarren/selene) | Static linting; configure Roblox and Luau correctly. |
| X06 | [TestEZ](https://github.com/Roblox/testez/) | Unit test/assertions; maintenance/alternatives check required. |
| X07 | [Blender Python API](https://docs.blender.org/api/blender_python_api/) | Scripted asset production and export without an extra MCP service. |

These are optional resources, not dependency declarations. Do not install or remotely execute packages just because a source recommends one. Review source, current license, security, maintenance, version and necessity.
