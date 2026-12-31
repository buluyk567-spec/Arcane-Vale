# Enemy and boss AI — shared design

[Bestiary](BESTIARY.md) · [Boss Encounters](BOSS_ENCOUNTERS.md) · [Boss Combat System](BOSS_COMBAT_SYSTEM.md) · [Boss Scenes](../story/BOSS_STORY_SCENES.md)

Every creature has its own **move pool, conditions, pacing and role**, but uses the same controller components. Use structured decision process, not a separate full brain for each design. 
## Shared architecture
- Perception: distance, line of sight, valid player, zone, last observed action/position. Do not read private input before action exists. Aggro/leash/return to anchor; no chase into SAFE. Far NPC suspend decision/path, not just visually hidden. Preserve encounter health/reset policy.
- FSM: Idle/Patrol → Detect/Approach → Select → Telegraph → Active → Recovery → Select, plus Stagger, PhaseTransition, Retreat/Reset, Defeated. Action cannot be canceled by ordinary selection. Reuse Nav/Movement, TargetSelector, MoveExecutor, status, health/posture and reward modules.
- Utility selection within legal state: evaluate range, LOS, cooldown, angle, phase, recent moves, target action observation, attack budget. Weight diverse choices; use seeded logging for debugging. Never infinite quick follow-up, untelegraphed global attacks or forced hits from outside camera. 
- Observe player attack/heal/dash at action commitment; use per-boss reaction delay, probability/score, cooldown and limited reaction budget. Reaction is not guaranteed: boss only parries when idle/legal guard, correct facing, parryable hit, not stagger/active/recovery. Players can bait guard, attack after expiry, heavy break posture, dash out of range and counter. Avoid perfect input-reading.
- Telegraph per move: animation wind-up, shape cue that works without color, sound cue; wind-up interrupts only if explicitly allowed. Active registers each permitted target once. Recovery always punishable, no invisible invulnerability unless named phase transition.
- Phase triggers once when HP crosses threshold; queue transition until safe, clear old effects/attacks, preserve damage valid rules, choose new pool once. Boss health/posture scaled per party on entry; avoid changing mid-swing.
- Reset if all participants dead/withdrawn, no stale adds/effects/reward; first narrative/reward flag separate from replay.

## Example decision profile (P0 controlled experiment, not final Avarn implementation)
| Trigger / legal condition | Candidate | Counter / gate |
|---|---|---|
| target 0–6 studs, not facing away | two-hit slash, possible delayed third only if range valid | clear tell, capped combo (3), final 0.8s recovery |
| target far, LOS | one gap close | mark lane, no instant teleport; miss recovery |
| observed player attack, guard legal | 0.25–0.45s reaction delay; limited defensive chance, 5s cooldown | guard tell then counter if block; bait/miss punish |
| observed heal, no recent reaction | approach telegraph, not unavoidable punish | player can evade or interrupt |
| hp crosses phase threshold | brief transition, a changed move pool | no cinematic damage |
Timings example only, not numerical stats of existing boss. Tidebound Sentinel remains fixed two phases and belly/chest vulnerability from dossier; Avarn gets distinct duelist response. Common profiles use 1–3 patterns, elite one new mechanic, field bosses optional.

## Required authoring sheet per implemented encounter
EnemyId/rig; locomotion (ground/flying controlled)/speed; health/defense/posture/damage; perception/aggro/leash; attack list IDs with startup/active/recovery, cooldown, target count, telegraph shape, valid phase/range/facing, guard/parry/positional dash response, damage & posture; reaction limits, reset policy; spawn pocket; reward profile; narrative hook/cleanup. 
Use written bestiary/dossier for common/elite and [dungeon boss move sheets](BOSS_MOVESETS_DUNGEON.md) / [field boss move sheets](BOSS_MOVESETS_FIELD.md) for each boss's stable move IDs, phase pool, legal selection, hit shape/flags, draft S/A/R/cooldown, visual/audio and counters. Apply [shared boss rules](BOSS_COMBAT_SYSTEM.md). Boss defensive reactions only where explicitly authored (Avarn), not global automatic parry for all enemies. Create final numerical sheets per region in its approved milestone, calibrate size/reach/damage against real arena and rig; not a claim all 56 encounters have final tuned frames.

## Test
Record selected move reason and rejection, phase count, reaction delay, max chain length, recovery, time-to-clear and reset; melee and Grimoire neutral, no inescapable patterns. One enemy then small mixed group, one boss, two clients later. Verify safe boundary, no paths through locked gate, no boss re-trigger reward, readable cues with effects reduced. 
