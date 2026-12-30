# Dungeon layouts and transport

[Atlas](README.md) · [Bosses](../combat/BOSS_ENCOUNTERS.md) · [Story order](../story/STORY_WALKTHROUGH.md)

## Critical path and room planning
All dungeon access is deliberate (no accidental fly-in). Start/checkpoint, short encounter, readable objective, boss, exit. Boss door closes only after opt-in with safe reset/exit. Players return via interactable to safe hub after clear. No PvP or wing flight inside. Ground-level entry/checkpoints must work without mount, wings or optional bosses. Use group size and line-of-sight tests before committing room scale.

| Dungeon | Access | Room sequence (blockout proposal) | Boss / exit |
|---|---|---|---|
| D01 Sunken Archive | M03 coast markers; M04 | R1 Arrival mosaics, 1–2 enemy groups E101–103; R2 valve symbol puzzle after mixed encounter; R3 dry circular arena with shallow water border | Tidebound Sentinel; archive record F01, return gate |
| D02 Broken Waystation | M06 verified signs; M07 | Entry roadbarrow guard; route-sign switch; three-gate plaza | Hollow Tollkeeper; F02, market return |
| D03 Rootbound Hollow | M09 stones; M10 | root entrance mixed flora; resonate root markers; heart chamber arena | Verdant Colossus; F03, village return |
| D04 Emberdeep Mine | M12 breaker/lift; M13 | guarded rail hall; coolant interaction; furnace with safe lanes | Furnace Warden; F04, forge return |
| D06 The Ossuary Below | M19 memorial; M20 | names gallery; match genuine echo log; bell core arena | Bell-Eater; R06, Hollowrest archive |
| D07 The Unmoored Garden | M22 weights; M23 | bridge guardian clearing; counterweight greenhouse; wide anchor arena | Windkeeper; R07, dock |
| D08 Thunderline Vault | M25 code; M26 | relay guard approach; route conductor puzzle; three-pillar arena | Tempest Conductor; R08, Stormneedle |
| D05 Skyglass Observatory | M15 lens + bridge; M16 | Prism/Sentry entry; logs and brief relay check; Atlas Spire circular final arena without cliff | Avarn 3-phase; Core Seal, refuge, M17 |

Room names/positions proposed, not additional quest IDs. Existing objective and puzzle clues take precedence. Dedicate challenge volumes and checkpoints. For W01 choose initial arena radius that permits Grimoire LOS and short melee reposition; adjust actual studs via graybox, not by multiplying atlas coordinates. Dungeon floors and vertical height are separate blockout decisions.

## Travel and mounts
| Link | Unlock | Preferred implementation |
|---|---|---|
| W01→W02, W02→W03, W03→W04 | M04, M07, M10 | safe Waystone portal + loading state |
| W04→W06 | M13 | Waystone portal, not early cross-region flight |
| W06→W07 | M20, story M21 | board airship at Hollowrest; short skippable view then server-authorized arrival |
| W07→W08 | M23 | fixed airship route/dock, ferry locally after restoration |
| W08→W05 | M26 | safe corridor via Stormneedle, arrival at Refuge Gate |
| Within W04 | M12 | interactable lift, tram as deterministic transition first |
| Within W07–08 | quest gates | stable wide bridges, lifts and checkpoints; no mandatory flying |
| Backtracking/postgame | visited/unlocked regions | Waystone list; no locked destination; story flags retained |

Mounts (later scope) optional collection: starter **Meadow Courser** ground horse (Eldermarch), **Rootstride** stout woodland deer (Sylvanreach), **Emberback** stocky mountain creature (Ironpeak). Provisional designs only, no stats superiority over wings or mandatory gate. Visual low-poly silhouettes with one shared mount movement state/controller plus per-rig saddle anchor. Interact to summon in ADVENTURE allowed unlocked ground, not safe/arena/combat; dismount safe ground, no attack while mounted baseline. Use one speed/turn preset first. Mount cannot bypass quest trigger, clip obstacles, enter void, or carry player through portal without validated transfer. Exact unlock costs/speed/new item IDs deferred until approved mount milestone (not part of current 189 item IDs).
- Flight: [Wings](../items/WINGS_AND_FLIGHT.md). Server checks active flight, ceiling, boundaries/flags, landing. 
- Airship later physical variant: Docked→Board→Transit→Arrival→Docked; passengers register, seated/attached first; no free piloting or combat. Build moving-platform lab only if cinematic version approved and stable. 
- Travel save state: source and target IDs, eligible quest flag, safe arrival; recover from failure to source/checkpoint, no consume reward twice. 
