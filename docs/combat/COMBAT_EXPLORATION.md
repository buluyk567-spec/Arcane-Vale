# Arcane Vale — Combat & Exploration Design

**Genre:** exploration-driven action RPG. Combat is the core experience; story builds motivation and relationships; puzzle/investigation breaks rhythm and lets players discover *why* they fight. Fishing, crafting, housing, economy and social activities remain optional and do not replace combat. This draft corrects 's emotional-story-only impression.

## Core loop

Prepare at safe town → travel and discover landmark → readable encounter with varied enemies → inspect a meaningful clue / short world interaction → combat encounter that changes tactics → mini/objective or dungeon boss → guaranteed story progress + personal gear/material → return/camp/next region. 
Optional detour: secret chamber, elite pocket, field boss, loot/cache, local NPC quest. No mandatory repeated farming to unlock next main mission. 
Combat-feel priority: responsiveness, animation weight, readable opponent body, hit confirmation, distinct sound, VFX contrast, dash/parry/stagger, varied weapon moves. Narrative moments are a reward for progress, not long barriers before gameplay.

## Action balance targets (initial playtest hypotheses)

- **Combat 55–65%**, exploration/navigation/treasure 20–25%, short puzzles and investigation 10–15%, main story/dialogue/cinematics 5–10% of active adventure/dungeon chapter sessions (choose proportions adding to 100%; e.g. 60/20/12/8). Town downtime and optional life skills excluded. Player can choose to explore longer.
- A typical zone has 2–4 encounter pockets, different groups rather than full map saturation, visible point of interest, detour reward instead of repetitive kill quota. Common fight ~6–15 seconds per enemy varies with skill; no loot gate requiring dozens of repeated encounters.
- Main quest includes a beginning/goal, challenge, evidence/payoff. A "rescue" may hold a station against 1–2 waves then interact with a static safe NPC, not fragile escort. "Investigate" means inspect 2–3 markers or compare entries, not fetch 15 random items. Puzzles generally 30–90 seconds with optional hints; no significant reduction in fighting.
- Dungeon design: 3–5 distinct rooms (P1 exactly three). One entry mixed encounter, one environment/objective encounter, optional elite/shortcut, boss. Puzzle may occur while safe after room fight; boss phases never turn into prolonged pure puzzle. Avoid solving same three symbols in all dungeons by varying function.
- Field boss optional (one per each region in full vision). No main gate, no unique power mandatory, valuable blueprint alternative/cosmetic and lore. Elite optional pocket (one per region vision). Explore, take a risk, get reward.
- Short text interactions can be skipped; journal summarizes objectives. Narrative cutscenes: opening, select vista, final confrontation, finale; no mandatory repeated cinematics when retrying.

## Combat rules / game feel

- Player options: Silverfang V4 mobile five-hit chain, heavy break/stagger only on supporting profiles, dash for repositioning without automatic invulnerability, block/parry for supported weapons, sprint, lock-on optional, skills/mastery. Stamina/weapon resource encourages deliberate timing, not constant waiting. P1 Sword (without shield) and Grimoire benchmark mobile and PC per [Readme](../items/README.md).
- Sword: one-handed balanced attacks, parry/counter, modest guard. Grimoire: only magic weapon, neutral ranged spells/area control, shared Focus and slotted spell library; dash/ward, no physical parry requirement. Runes modify effects/VFX, not base attacks. Sword & Shield remains roadmap with stronger guard/counter. Other future weapons distinct by reach/recovery/role. No exclusive class mechanic to finish a boss.
- Input buffer and responsiveness; hit-stop short local-only, camera shake adjustable, clear hit/blocked/critical/parry SFX, local time perception effects cannot slow whole multiplayer server. Server authoritative hitbox/validation with accessible timing; anti exploit not described as client claims trusted. No giant screen-filling effects over enemy wind-up.
- Learnability: attack buildup -> threat -> recovery, same telegraph language across commons and bosses; fair visual/audio cues with shape, not only color. Parry window forgiving enough for latency; dash/spacing equally viable through readable telegraphs and fair hitboxes. Weapon mastery earned via normal fight, no grind to basic skills.
- Monstertype = movement archetype, defense/offense, telegraph, visual silhouette, lore. Mix archetypes, introduce one new effect per encounter where possible. Avoid one-hit kills unless deliberately opt-in high difficulty later with clear warning.
- Combat rewards support player experimentation, not lock player to one weapon or grind a mandatory rare drop. Story rewards guaranteed; drop variety optional. Gear cosmetic or sidegrade optional field boss.

## Region encounter and investigation plan

| World | Combat hook | Short investigation | Puzzle / environment twist | Optional exploration goal |
|---|---|---|---|---|
| W01 | Common melee + ranged, protect broken pier and learn guard; D01 adds heavy guardian | M02 inspect tag after fight, M03 compare pulse at 2 markers | Three-symbol katup doors in archive, optional pillar interrupt as boss action | Salt cave cache, FB01 behemoth |
| W02 | Mobile hare, bandits, shield guard + ranged dust | M05 compare cargo stamps, M06 follow three repeated roadmarks while fighting | Orient route signs of D02; fight boss using gated destination telegraph | Abandoned wagon cache, FB02 harvester |
| W03 | Plant spirit pressure, charging fauna, spore AOE | M08 trace root energy; M09 locate Oru & three rune marks through mixed pockets | Align root runes by shape/gesture, boss tether gives punish | Clearing with spirit lamp, FB03 stag |
| W04 | Armor and stagger, fast frost slide, ranged ember, hot lanes | M11 compare contracts and transport seals after defeating intercepted construct; M12 find fuse | Activate two breaker/lift switches, redirect coolant before furnace fight | Hidden ore ledge, FB04 ram |
| W06 | Fog, hound pounce, guard + echo projectile; suspense without low visibility | M19 compare three recordings with time/shape, read names, defense of memorial | Match authentic echo log vs loop (text + icon), boss bell pulse with safe lanes | Monument side path, FB06 Vigil |
| W07 | Mobile sky fauna and wind push in safe wide arenas | M21 inspect anchor damage; M22 compare weight paths | Balance three counterweights, battle continues after quick switch; no parkour grind | Hidden floating grove, FB07 Aurora Kite |
| W08 | Fast melee/relay golem, hazard lanes, sequential lightning pylon | M24 read two weather marker reports after encounter, M25 inspect code | Route three conductors, short interaction during recovery, no random lightning punish | Shelter route secret, FB08 wyvern |
| W05 | Final mix champions, precision timing, delayed echoes | M14 compare witness logs, M15 align lenses, M16 logs expose Avarn | Unlock bridge with relay alignment, final boss mostly direct duel, no puzzle that wins for player | Echo terrace trial, FB05 Marshal |

**Combat upgrade in every main quest** (preserve story objectives):
- M01 tutorial yard demo (optional dummy); M02 builds duel/mixed 2 enemy pockets; M03 short coast patrol before clue 2; M04 archive fight.
- M05 defend survey route with 1 bandit/Dustling pair; M06 fight Roadbarrow scout near wrong sign; M07 Tollkeeper.
- M08 hold leaking root against 2 Mosslings; M09 combat on path; M10 Colossus.
- M11 retrieve cargo tags from guard camp by defeating one hauler + Wisp; M12 defeat relay patrol at second breaker; M13 Furnace Warden.
- M18 opening safe orientation (rest after boss) before brief escort route marker at gate; M19 hold memorial against two short mixed groups; M20 Bell-Eater.
- M21 view island then clear bridge guardian; M22 fight Anchor Crablet + Gale Sprite before counterweight; M23 Windkeeper.
- M24 clear reachable relay marker construct; M25 one elite-like relay defense with safe hazards; M26 Tempest Conductor.
- M14 refuge breather, optional short Echo Sentry encounter on first approach; M15 fight 2 groups on bridge; M16 full legendary boss Avarn; M17 emotional epilogue without mandatory combat. Narrative bookends are intentional contrast, not 26 identical kill quests.

## Emotional payoff di setiap chapter

| Chapter | Orang yang diingat pemain | Yang dipertaruhkan saat combat | Payoff, tanpa cutscene panjang |
|---|---|---|---|
| I | Rowan, Mira, Ilyas, nelayan | Sentinel menutup catatan kedatangan; orang tertahan di laut | Kapal pertama kembali, Rowan masih menunggu Elin |
| II | Tobin dan Selene | Kurir terjebak, pasar kekurangan barang, enforcer rute | Tobin berhasil mengantar kiriman; warga mulai percaya lagi |
| III | Yara dan Oru | Colossus melawan demi melindungi akar yang sedang mati | Setelah duel, penjaga hutan sembuh; Oru menyambut pemain dengan gesture |
| IV | Garran, Ada, Korr, Isolde | Pekerja terancam automaton yang dahulu menyelamatkan mereka | Keselamatan tambang pulih; Garran memilih pekerja sebelum keuntungan |
| V | Vespera, Maeve, Tavin, Rowan (surat) | Bell-Eater menahan nama dan bukti Vesper | Pemain mendapat kabar tentang Elin tanpa menjanjikan kepulangannya |
| VI | Neris, Luma, Tessa | Pulau kebun dan ferry kehilangan anchor | Warga berpelukan saat ferry kembali; harapan muncul setelah duka |
| VII | Sable, Kestrel, Rin, Juno | Stasiun dan relay nyaris kehilangan perlindungan | Koridor badai terbuka, semua jalur siap; Mira meminta pemain pulang |
| VIII | Caelen, Arielle, Edda, Ilyas, Rowan | Avarn ingin menentukan siapa boleh hidup bebas/berjalan; player melawan langsung | Avarn dikalahkan oleh kemampuan pemain; surat Elin pulang, Caelen menerima konsekuensi, Rowan akhirnya berhenti menunggu |

Pastikan pemain bisa memahami motivasi tiap boss lewat satu atau dua clue/dialog pendek sebelum melawan; setelah pertarungan tunjukkan konsekuensinya (jalur aktif, NPC lega, cahaya berubah), bukan hanya UI reward. Ini membuat combat emosional tetapi tetap combat.

## Optional boss investigation hooks (no separate mandatory quest IDs)

| Field boss | How player learns its backstory | Short objective | Outcome |
|---|---|---|---|
| FB01 | N05 describes damaged cove beacons | Follow shell scrape, inspect one buoy | Calms Behemoth, shell ornament |
| FB02 | N10 reads harvester log | Compare cart track and canceled delivery | Repairs construct route |
| FB03 | N12 mentions poisoned grove | Inspect antler mark and herb patch | Relieves spirit; grove accessible |
| FB04 | N17 identifies ram tracks | Inspect two frost crack marks | Crew safe ridge; horn cosmetic |
| FB06 | N26 explains Vigil guarding names | Read one inscription and light memorial lantern | Liberate guardian, echo journal |
| FB07 | N27 sees ferry guide out of control | View wind trail from dock | Calm Aurora Kite, ribbon |
| FB08 | N33 reports erratic weather guardian | Inspect one signal beacon from safe route | Restore warning, storm charm |
| FB05 | N21 has old testimony | Read two witness excerpts and encounter Marshal | Expose Avarn's old restrictions |
Field bosses may be challenged without clue if already unlocked; reading clues gives story, not required repeated steps. Add quest entries only after main combat stable.

## Boss vs common vs elite

Main bosses carry emotional/narrative significance and distinct mechanics. Elites test one upgraded behavior on reusable rigs; field bosses expand lore and risk/reward off main path. See [Bestiary](BESTIARY.md) and [Boss Encounters](BOSS_ENCOUNTERS.md). Each primary boss reveals evidence or changes region state so gameplay and story converge. Puzzles are deliberately lightweight; solves unlock rooms/optional rewards or short stun windows, no combat replaced by puzzle menus.

## MVP and acceptance test

1. P0 prototype first: basic weapon movement/attacks, parry/dash, enemy telegraph, stagger, near/far feedback, camera, one common + one mini boss reused. Test responsiveness before art/story.
2. P1 W01 only: E101–E103, D01, M01–M04; E104/EL101/FB01 later. Ensure dungeon + shore encounters feel distinct, 2 weapons functional at all required phases. Solo story accessible, optional party scaling later. 
3. Playtest: Are players excited to fight again? Can players identify the next hit from animation? Does each enemy have different role? Do they use exploration between combat? Can players finish without mandatory grind? Is narrative concise while emotionally meaningful? 
4. Check target 30 fps low-spec/mobile with common+boss VFX and multiple players as applicable; not a guarantee, profile device. Use data-driven CombatConfig/MonsterConfig/BossPatternConfig, tags for attack class, telegraph shape, cooldown, recovery, stage threshold, drops, level range, NPC clue hooks. 
5. Only expand W02 after P1 playable. Eight regions, 56 encounter profiles are roadmap, not P1 promise. Final Avarn is future endgame, design now for consistent foreshadowing and combat progression.
