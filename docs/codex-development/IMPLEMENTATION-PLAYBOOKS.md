# Implementation playbooks for Codex
[Back](README.md) | [Source IDs and links](REFERENCE-CATALOG.md) | [Setup & workflow](TOOLCHAIN-WORKFLOW.md)

Read applicable official API references during implementation. This is an **architectural proposal and test plan**, not code already shipped, and not permission to work outside the requested scope. Prefer the simplest implementation that passes the agreed tests. Names below are illustrative; discover what already exists.

## 0. Preflight and build report
1. Identify target branch, current commit, requested feature, place, existing code modules/assets, and user-approved scope. Inspect Studio only if connected to the intended place; never claim a tool or installed asset exists without observing it.
2. Read relevant combat mechanic and screenplay scene, plus relevant catalog source IDs. Start with official docs and current best-practice guidance (F01–F09). If the API is beta or deprecated, check status/availability.
3. Write a plan and test matrix. Choose minimal prototype, shared contracts, data/config changes and cleanup behavior. Do not scaffold every future system.
4. Implement, test, inspect actual output/log/screenshots, tune in small iterations. Reuse existing project modules where appropriate.
5. Report actual changes, paths, commit/revision, how to reproduce, observed test results, performance measurements, pending tests and follow-up; do not state gameplay is verified if Studio playtesting was not possible.

## 1. Core combat and game feel (C01–C12, V03–V08, P01–P06)
### Proposed contracts
- Action definitions: unique move ID, input, requirements, startup, active start/end, recovery, cancel policy, combo successor(s), target/shape/range, cost/cooldown, hit rules, animation and FX IDs, movement rules, flags (blockable, parryable, interruptible). Use validated seconds consistently rather than per-render-frame timers.
- Action state machine for player and enemies: Idle/Locomotion, Windup, Active, Recovery, Guard, Parry, Dodging, Stagger, Dead. Separate movement state where appropriate; explicitly check legal combinations.
- Client input adapter and immediate predicted visuals; server validates action ID, player state/resources, allowed timing, rate, target/geometry and progression. Never accept authoritative damage from client. Handle visual correction gracefully.
- Server attack timeline and hit queries: choose box/overlap vs swept segment/shapecast based on attack design. Exclude self and irrelevant collision groups; resolve character once per strike; respect line-of-sight/walls and hit registry. A move may hit multiple times only with explicit separate hit events.
- Resolve outcomes: invalid/miss, immunity, parry (perfect/regular if design supports), guard, damage, stagger/knockback/status. Define order and precedence in tests. Do not make a separate incompatible combat system for NPCs.
- Local visualization listens to predicted/confirmed events; animation event markers coordinate presentation. Do not make a client-side animation marker the authority for damage. Roblox Animator availability, ownership, permissions and marker timing must be tested.

### Build order (P0)
1. One simple dummy, one original weapon and one strike; show hitbox overlay and logs. Verify 1 hit, miss, and wall cases.
2. Add light combo, input buffering and cancel rules, then guard/parry and movement dash. Dash is positional mobility without automatic invulnerability; no standalone dodge mechanic.
3. Add stagger/poise or posture only as agreed. Specify legal states, timed effect and reset behavior. Prevent stun-lock/unbounded follow-up.
4. Polish individually: animation contact, hit reaction, layered original SFX, trail/burst, optional slight local hitstop, optional camera impulse. Compare with effects turned off. Make cues and target readable at low frame rates. Do not slow the entire server for one player's perfect parry.
5. Second weapon only after these fundamentals work. Skill/ultimate use the same action definitions, with camera restore and cast cancellation. Add mobile/gamepad binding if intended.

### Verification
- Active duration matches visual contact at multiple framerates; repeated overlap does not double damage.
- Attack misses correctly; illegal client requests fail; interruption, block and parry outcomes consistent.
- Combo input during valid buffer continues, outside it doesn't; strongest moves have commitment and recovery.
- Dash through obstacles rejected; no automatic dash invulnerability; validate parry window; support network simulation and clear server outcome.
- Effect cleanup on death/respawn/reset; camera and movement restore; compare device frame time with FX off/on.
- Owner playtest question: can the player recognize both hit and miss, control the character, read incoming danger and feel impact? Report subjective feedback separately from functional tests.

## 2. Enemy and boss AI (A01–A08, C, P)
### Design architecture
- Enemy definitions keyed by existing region/bestiary IDs, archetype, stats, rig, moveset, sensing parameters, movement constraints, spawn/home. AI controller observes server-visible actions and target data; no client button-reading before action is visible.
- A simple FSM provides state gates. Shared combat action executor supplies timing, hits, parry, stagger and cancel rules. Pathfinding handles navigation, not combat decisions: choose direct motion with LOS when valid, replan if blocked ahead or stuck, throttle compute, and define return/leash.
- Optional Utility scoring for important enemies: enumerate move candidates → gate by state, range, resources, facing, cooldown and target → score using observed distance/history, repetition penalty, configured weights → select legal action → commit and execute. Mandatory recovery/phase/death are not contestable scores.
- Team behavior: choose target fairly, avoid stacking via separation/attack slots, cap summons. Use centralized scheduler or throttled updates only if appropriate; activate near relevant players and clean up conns/timers after despawn. Do not scan world or pathfind each NPC every render frame.
- Debug state, current target, move, reason, score, cooldown, hit window, posture/HP and phase. Seed/randomness controls for repeatable test scenes where useful.

### Boss moveset sheet (before implementation)
For each move: canonical boss/move ID, animation brief, wind-up cue, range/shape, active timing, defense interactions, tracking commitment, movement, max combo successors, recovery/punish window, availability phase, cooldown, behavior selection rationale, VFX/SFX cue, interruption/reset. Use original choreography and approved lore. No one-size-fits-all timing: tune against the actual rig and target audience.

Baseline duelist experiment: use neutral/legal-state parry with a configurable reaction delay, finite defensive chance/score and cooldown. During active/ordinary recovery, parry forbidden unless a deliberately designed and telegraphed special cancel is explicitly approved. A successful player perfect parry interrupts a parryable move; stagger opens a finite punish window. Add branching combo with cap and required recovery. A failed parry or heavy miss provides a readable opportunity.

Phase thresholds: record pending transition on server, wait for a safe transition or implement clearly documented exception, trigger once, clear old hitboxes/timers, apply new move pool; never loop in transition lock. Narrative cues follow , not replace combat.

### Tests
- Close, far, LOS blocked, target dead/removed, outside leash; reset to stable idle.
- Spam dash/attack/heal/parry, look for false perfect reactions. Log observed action and elapsed reaction delay.
- Boss uses no blocked moves or infinite chain; attack commitment and recovery enforce a real punish window.
- Player dash/spacing and parry behave differently for specified moves; phase triggers once when multiple hits cross threshold.
- Add/zone cleanup, arena exit, two clients if co-op requested. Replay after boss defeat/reset without duplicate rewards.
- At scale, measure NPC decision/path/animation costs, not just average FPS. Compare suspended far AI vs active.

## 3. World, dungeon and visual composition (W01–W07, A08, V, P)
- Draw W01 scale plan with critical path, hub boundary, adventure route, challenge pocket, POI sightline and dungeon entrance/exit. Use original visual brief/atlas; first represent with primitives. Establish player speed and target travel times before decorating.
- Use explicit metadata: tags or config for zone ID/type, checkpoint, spawn volume, POI, travel node, interactable. One Zone/Encounter controller routes events; do not attach a custom script to every tree.
- Build collision and navigation proxies. Validate paths for humanoid enemy and player, camera at corners, ledges and return routes. Test safe-zone border interactions with ranged/projectile/aggro rules.
- Use modular art kit and separate decor from collision/gameplay. For distant sky islands use controlled background detail; first validate traversal and fall recovery. For horror region use contrast and silhouettes; do not let decorative fog obscure telegraphs/accessibility.
- Use streaming after measuring and deciding supported model modes; specify what must stay loaded. AI/spawner sleep/despawn is separate. Do not treat streaming as server simulation optimization.
- Cross-place transfer via authored region graph; server checks allowed unlock/target, loading state, retry/failure, legitimate progress and arrival spawn. Verify current Studio support/limits; test published private environment as needed, not live production.

### Tests
Player can navigate without excessive markers, reach objectives, escape a dead end, and see distinct landmarks. Enemy path and collision usable under realistic height/size. No damage in safe hub contrary to rules. Respawn after fall, encounter interruption and arrival works. Report captures from same camera, traversal times, client/server stats, memory and device.

## 4. Transport: mount / ferry / airship (T01–T07, W07, F06, P)
### Ground mount first (later scope)
Definition: ID, rig, saddle attachment, speeds/turn, allowed zones, summon rules, animation set. Mounted state gates player control/abilities; set one clear authority on mount movement. Ground/obstacle checks and stable rotation/terrain behavior; no automatic free flight. Dismount only at a valid clear walkable spot. On death/respawn/teleport/leave, release rider, restore camera/input, despawn and disconnect events safely. Test movement ownership and server validation. Test moving, spawning on slopes/walls, spam mount/dismount, failed placement and two clients if applicable. Mounted combat is explicitly a future extension.

### Airship A — transport cinematic (minimum)
Board via interactable, lock only needed controls, local shot list/playback, then server-authorized transfer or reposition at arrival, restore controls/UI. Failure/skip/death handle cleanup and travel state. Audio/visual can show voyage without simulating flight over full map.

### Airship B — fixed-route physical/kinematic vessel (later prototype)
States Docked → Boarding → Transit → Arrival → Docked. Path points, duration/speed, easing, transforms, board eligibility, passenger list and timeout. Choose scripted anchored motion or physics constraints based on actual requirements. Attachment/seating during transit is easier than freely walking. Do not expect moving anchored model to carry Humanoid passengers automatically. Build dedicated moving-platform test with 1 then 2 riders, walking/jumping/dismounting, disconnect, respawn, lag, and platform collisions. If deck passenger sync remains unstable, use restricted boarding/seat or cinematic transition. Free flight, player piloting, midair combat are separate approved milestones, not required now.

## 5. Character production / animation / effects (V01–V08, C07–C10, P)
- Keep R6 for players and confirm independent rigs for creatures, unit scale, up/forward axes, attachment/grip and format. Model original silhouette; use Blender with bpy only where helpful, save incremental .blend copies, bake animation and export test FBX in a disposable folder. Do not assume Blender control rigs/shaders translate automatically.
- Import one rig and one animation in target Studio test place. Inspect mesh orientation/skin weights/attachments, Animator playback and permissions; create marker names in project conventions. Establish reference timing and cleanup if playback fails.
- Generate original pose sheet/action brief: anticipation, contact, follow-through, recovery; no recreation of proprietary motion or asset. If using Animation Capture, only user-owned/rights-cleared videos and verify feature locally.
- Prefer in-place motion + controller for baseline. If implementing root motion, specify server movement and collision validation; test animation speed, foot sliding, cancel rules.
- Create effect definitions: attachment, lifetime, emission, color, sound ID, local/world placement, cue on confirm vs windup, quality tier and cleanup. Review readable cues, volume and optional reduced flashes/shake. Use only authorized or original assets; track original asset source/license/creator/permissions.

### Tests
Skeleton deforms at extreme pose; weapon grip/contact correct; all markers fire once; interrupted/looped animations do not leave stale hitboxes or effects; lower-quality settings remain readable. Test one complete weapon pipeline before batch import.

## 6. NPC, dialogue, quest, cutscene, encounter (N01–N07, F06, P)
Data-driven definitions keyed by canonical IDs. Dialog node text/choice/response/condition, quest start/active/objective/completed/reward and prerequisite flags, encounter offer/accept/ignore/active/outcome/cleanup. Servers validate proximity, quest state and reward conditions; dialogue UI renders alternatives, not authority.
- One NPC → one quest objective → validated completion → feedback/journal/reward → persistence test. Skip/retry/respawn preserve state and don't duplicate claims.
- Use encounter pool weights/eligibility/cap/cooldown; no collision with main quest, no mandatory optional events. Clear all summons/markers and avoid double payout in co-op. Respect RE01/RE02 P1 gating.
- Cinematic scene definitions: trigger, participant, shot focal position/time, subtitle/dialog lines, local camera, scene action and authoritative quest milestone. Read the screenplay; lore goes into in-game journal even on skip; no need voice acting. Handle death/disconnect/failure, restore UI, control and camera. Do not make all co-op players watch individual scene unless design explicitly requires sync.
- Puzzle/investigation: configure clues, interaction IDs, solve conditions, reset, hints, and progression flags. Keep design combat/exploration-first.

### Tests
All choices get correct responses; optional ignore leaves main quest usable; scene skip/failure restore controls and essential lore; no duplicate rewards even when requests repeat; fast recompletion and reconnect functional; quest journal clear.

## 7. RPG systems, UI, save and progression (N04–N07, F06, P)
- Separate item definitions from player-owned inventory state; unique IDs, stack caps, equip slots, weapon references, loot table, drop/reward rules. Server validates craft, equip, inventory capacity and trade-like operations. No client-chosen stats. Maintain gear stats as config with migration plan.
- Optional loot/pity/upgrade progression according to approved spec, not feature expansion. Handle first clear and safe idempotent reward delivery.
- UI is a view of confirmed state with predicted responsiveness where safe; health, stamina, skill cooldown, quest, dialog, parry indicator readable on target screen, controller/touch if scoped. Do not recreate existing proprietary HUD exactly.
- Persistence: versioned save schema, validated fields, failure-aware reads/writes with bounded retry/backoff and safe conflict handling, no overwriting unknown/missing load with defaults without review. Use test universe/data namespace, not production. DataStore access not proof of successful persistence; test reconnect/cross-place separately. If loading fails, choose explicit UX and no unsafe writes.

## 8. Performance and acceptance gates (P01–P07)
Target on owner's ASUS TUF F15 GTX 1650/16 GB: 30 FPS stable is a baseline *goal*, not a promise. At 30 FPS frame budget is about 33.3 ms. Choose representative test workloads after prototype scope established; record device, graphics quality, player count, AI count, effects, network conditions, location, run duration and measurements. Measure client frame time and server timing separately; compare before/after; look at spikes, memory growth, path query rate and connections. Use developer-owned test data. Do not add a library simply to meet a hypothetical performance issue.

Suggested milestone gates:
- G0 connection/backup and minimal sync + Studio playtest log.
- G1 P0 simple combat hit/parry/movement + first combo, debug, edge cases.
- G2 first enemy and prototype boss, fair decision/recovery, playable encounter.
- G3 W01 greybox and core P1 loop, 2 weapon definitions, E101–103, D01 B01, M01–M04, save.
- G4 narrative/optional events after core; gameplay regression, device/network/death/skip/reload tests.
- Further regions/transport only when owner approves and earlier gates pass.

Report passed/failed/**not run**, and distinguish code analysis from actual Studio simulation and owner subjective playtest. No metric fabrication.
