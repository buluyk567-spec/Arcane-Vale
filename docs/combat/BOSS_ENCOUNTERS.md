# Arcane Vale — Boss Encounters 

[Identitas combat dan standar moveset](BOSS_COMBAT_SYSTEM.md) · [Skill dungeon boss](BOSS_MOVESETS_DUNGEON.md) · [Skill field boss](BOSS_MOVESETS_FIELD.md) · [Dialog & scene](../story/BOSS_STORY_SCENES.md)

Dossier ini menjadi sumber identitas, cerita, arena, reward, fase dan hasil encounter. Contoh serangan di bawah adalah ringkasan; gerakan terperinci, legal condition AI, hit shape, timing draft, animasi/VFX/SFX dan counterplay sekarang ada di dokumen moveset yang ditautkan. Gunakan ID move dari sheet saat implementation, tidak membuat ulang identitas boss.

## Prinsip combat-first

Setiap wilayah memiliki satu **boss dungeon utama** yang terikat pada cerita, dan satu **field boss opsional** dengan lore dan encounter masing-masing (bukan quest tambahan wajib). Total 16 desain. Boss punya alasan bertarung: beberapa pelindung yang terkorupsi, sebagian musuh asli. Siluet, kekuatan, ritme serangan, dan arena berbeda. Tidak ada gate yang mewajibkan satu weapon class atau perfect parry. Interaksi dapat membuka kelemahan, tetapi pemain harus memenangkan pertarungan. Difficulty bergantung kemampuan membaca pola, bukan HP berlebihan atau grind. Final boss adalah villain legendaris yang dilawan langsung, bukan mesin atau puzzle.

**Antagonis legendaris:** **Avarn, the First Warden** (N35), pelindung kuno dan salah satu pencipta Starway, kemudian dijuluki Sovereign Without Roads. Dahulu membuka jalan bagi semua orang, lalu memaksa komunitas tunduk kepadanya demi izin perjalanan. Warden lain menyegel tubuhnya yang masih hidup dalam stasis di bawah junction Atlas Spire setelah ia mencoba menguasai seluruh jaringan. Avarn tidak dibangkitkan dari kematian oleh Echo Loom. Caelen secara bertahap melemahkan segelnya dengan mengaktifkan Atlas. Avarn memanipulasi gema jalur dan menjanjikan pemulihan Vesper kepada Caelen. Sebenarnya ia ingin merampas kebebasan seluruh kota: satu suara menentukan siapa dapat pergi atau pulang. Ia sengaja memperparah kehancuran Vesper agar tragedi itu dapat ia manfaatkan. Caelen tetap bertanggung jawab karena dengan sadar menarik daya wilayah lain.

## Ringkasan visual dan alasan pertarungan (Bahasa Indonesia)

| Boss | Wujud fisik | Kekuatan khas | Hubungan dengan cerita |
|---|---|---|---|
| B01 Tidebound Sentinel | Penjaga batu-perunggu bercangkang, inti prisma mercusuar, lengan bilah dayung | Gelombang air dan sweep | Penjaga arsip pelaut, data kedatangan dirusak Avarn |
| FB01 Saltwind Behemoth | Kura-kura raksasa bercangkang halus, koral dan mata amber | Sapuan kaki dan rush ombak | Pelindung teluk menjadi agresif akibat sinyal pelampung rusak |
| B02 Hollow Tollkeeper | Humanoid gatekeeper tinggi dengan papan tol, dial wajah, polearm bel | Berpindah antar-gerbang, duel jangkauan jauh | Diprogram ulang untuk mengawal rute yang hilang |
| FB02 Thresh | Kereta panen otomatis berkaki kayu, roda tembaga, gulungan jerami | Tebasan roda dan charge | Mesin petani terjebak loop jalur sehingga merusak ladang |
| B03 Verdant Colossus | Raksasa pohon berakar, lengan ranting, mahkota bunga dan inti amber | Akar, sweep cabang, spora | Pelindung hutan berusaha mencegah kerusakan akar |
| FB03 Thorncrown Stag | Rusa roh raksasa bertanduk rangkaian bunga dan duri | Charge, antler sweep dan daun tajam | Menjaga grove setelah kehilangan pasangan roh |
| B04 Furnace Warden | Construct besi besar, lengan palu piston, dada tungku, 3 cerobong | Pukulan berat, pelat armor dan jalur panas | Automaton keselamatan tambang kelebihan daya akibat kontrak Caelen |
| FB04 Rimehorn | Domba gunung raksasa, tanduk besi, mantel frost dan pelat bahu | Hantaman tanduk, stomp dan charge | Pemandu tambang menjadi agresif karena sinyal terganggu |
| B06 Bell-Eater | Construct menara lonceng berongga, cloak batu, cincin bronze dan topeng amber | Gelombang resonansi, staff dan marker gema | Menjaga rekaman suci; gema Vesper diselewengkan |
| FB06 Cairnback's Last Vigil | Construct berkaki empat dengan cangkang batu menyerupai fragmen tulang purba | Shockwave, sapuan lempeng cangkang | Pelindung makam makhluk purba; **bukan kerangka Cairnback hidup kembali** |
| B07 Windkeeper | Penjaga melayang berbentuk cone, tiga sirip layar, pemberat di bawah | Angin, glide, sweep counterweight | Menjaga keseimbangan kebun, rusak karena memusatkan beban |
| FB07 Aurora Kite | Pari langit raksasa putih dengan sayap pastel seperti kain dan ekor bulu | Wing slap, dive dan bolt udara | Pemandu kapal yang tersesat akibat anchor rusak |
| B08 Tempest Conductor | Construct tinggi tembaga, lengan garpu, tiga cincin isolator keramik | Petir terarah, pilar konduktor | Pengelola badai yang diperintah mengalirkan daya ke Atlas |
| FB08 Stormwake Wyvern | Wyvern orisinal bersayap seperti layar kaca, urat tembaga, ekor panjang | Dash, petir dan sapuan ekor | Penjaga stasiun mengira sinyal rusak sebagai ancaman |
| FB05 Unwritten Marshal | Penjaga humanoid armor batu putih dan pelat cermin, halberd segmented | Delayed echo, tusukan, mirror-step | Enforcer legendaris yang menutup rute atas perintah Avarn |
| B05 Avarn | Pendekar kuno berarmor indigo, mahkota kompas patah, bilah Terminus | Duel pedang, manipulasi jalur, gema serangan, ultimate kompas | Villain tiran yang ingin menguasai semua perjalanan; dimanipulasi oleh keinginannya sendiri untuk kontrol |

Rincian di bawah memakai istilah moveset teknis bahasa Inggris agar nama attack dan ID mudah dipakai saat implementasi; seluruh deskripsi fisik, tujuan, kekuatan, dan hubungan cerita utama juga diringkas dalam tabel di atas.

## W01 — Luminara Coast

### B01 / D01 — **Tidebound Sentinel**
- **Latar cerita dan alasan bertarung:** An ancient archive guardian called the Sentinel was built to safeguard sailors' maps, and names of those traveling. Its instructions corrupted by Avarn's first intentional pulse. It treats everyone as a trespasser because its route registry reads "not arrived." The player frees its core, not kills a living prisoner.
- **Fisik:** Tall heavy quadrupedal-stance stone-bronze guardian with circular shell-like back, three fins, glowing chest like a lighthouse prism and long sweeping oar-blade arms. Blue-green stone and amber lamp, silhouette distinct from crab common enemies.
- **Arena:** Dry circular reading chamber with shallow water border, pillars decorative; three valve puzzle pre-fight only. Wide view, clear exits and checkpoint. 
- **Phase 1 (~100–50%):** Oar Sweep (horizontal arc; parry-able when arm moves forward), Breakwater Slam (broad circle with raised arms; dash/step out of radius), Tide Line (line telegraphed by light before wave), clear recovery after each heavy. 
- **Phase 2:** Two pillars resonate, retain sweep and slam, introduce alternating water crescents with readable safe lane. Interact with one nearby pillar at a time during post-attack recovery OR stagger boss to open both; keeps action active, puzzle optional alternative. Core vulnerable for several hits. 
- **Kekalahan dan hadiah:** Restored core says "Arrival acknowledged." F01 guaranteed, Tideforged blueprint, optional shell prism cosmetic. Reveals route C01 and broken arrival record. Story: evokes Rowan waiting for a ship.
- **Batas P1:** this one main boss, simple two-phase fight; if testing shows phase two too costly, reduce to two pillars as VFX indicators of stagger window, still meaningful combat.

### FB01 — **The Saltwind Behemoth**
Optional field boss (after M04, roadmap later). Giant tide turtle with smooth-shell lighthouse-shaped coral growth, teal fins, amber eyes, salt barnacles. Once a gentle protector of the cove, resonant buoy beacons now agitate it. Alternates forelimb sweeps and wave rushes; stays in a broad arena. Half HP shell turns, reveals vulnerabilities when it overextends and presses down after charge. Defeat = subduing/purifying and creature retreats peacefully. Reward Saltwind Carapace charm/personal material, coastal record revealing keeper once followed Elin's boat. No route fragment or level gate.

## W02 — Eldermarch

### B02 / D02 — **Hollow Tollkeeper**
- **Latar cerita:** Built to defend travelers and collect toll tokens; repeated roads and forged caps caused it to guard a route that no longer existed. Avarn repurposes the authority seal.
- **Fisik:** Lean humanoid gate construct, long polearm with bell-like rectangular head, layered wooden and iron toll plates, cloak of narrow strips stamped with route symbols, face a rotating dial. Legs tall, copper feet.
- **Arena:** Three gates in a road station plaza, marker above each, full readable ground. Puzzle order signs to enter; during combat gates are positioning mechanic.
- **Phase 1:** Long polearm thrust (parryable, wind-up pulls shaft back), short reverse sweep, gate dash announced by lit destination mark; recovery after dash.
- **Phase 2:** Two false gate echoes spawn but destination marker is the only solid gate; avoid two crossing lanes then punish when actual Tollkeeper finishes. Can heavy stagger dial core. No color-only puzzle.
- **Kekalahan dan hadiah:** Restore toll record, F02, Roadwarden blueprint, coin motif cosmetic. Inscription from original seal proves someone rewrote the route.
### FB02 — **Thresh, the Runaway Harvester**
A huge autonomous harvesting cart with four wooden limbs, wheat-plaited gold body, turning copper thresh wheel on shoulder, lantern eyes. Created to support farmers, it continued following a faulty road loop and destroys crops while trying to gather them. Slow wide scything wheel, clear turn signal, hay-volley arcs; at half HP wheel jams after a charge, exposing mechanism. Reward Harvest Wheel charm, wheat alloy, farming journal. Disables peacefully; farmers put it back to work later without requiring combat repeat.

## W03 — Sylvanreach

### B03 / D03 — **Verdant Colossus**
- **Latar cerita:** The oldest wood guardian watched over Heartroot alongside the village. As the root network is drained, it lashes out to prevent more damage. Oru's gestures reveal it is frightened, not malicious.
- **Fisik:** Wide bipedal living tree creature, legs like entwined roots, huge branch arms with leaves on one, heart crystal embedded in chest and amber flowers on crown. Asymmetric profile, light-green moss and lavender spores. 
- **Arena:** circular root clearing with four anchor roots, no blocking foliage. Puzzle match 3 rune roots beforehand.
- **Phase 1:** Root jab from ground with embossed marker, long branch sweep (parryable arm), overhead bloom slam (dash out of marked area). Expose heart after heavy.
- **Phase 2:** Three slow moving spore patches leave safe gap, root tether briefly grounds boss. Attack tether or heavy stagger while boss recovers; no mandatory harvesting or potion.
- **Kekalahan dan hadiah:** Heart crystal dims, braches relax, Oru guides its restored guardian away. F03, Heartroot blueprint, budding leaf cosmetic. Diagram reveals distribution of energy and proof of sound-memory distinction.
### FB03 — **The Thorncrown Stag**
Giant gentle stag spirit with antlers woven from white flowering branches, split dark bark hooves, violet flowers along flanks. Lost partner spirit during Starway drain (not revivable). Wide antler sweeps, charge through marked lanes, leaf shard volleys from antlers; at half HP sheds thorns and becomes fast in short two-hit lunges, recover long. Subdued then kneels; Yara explains it was protecting poisoned grove. Reward Thorncrown ornament, heartbark, optional inscription about memories. No main arc gate.

## W04 — Ironpeak

### B04 / D04 — **Furnace Warden**
- **Latar cerita:** A once reliable safety automaton ran the mine and prevented accidents. Caelen's crystal contracts forced overheating; corrupted instructions now override its safety protocol. Garran recognizes old forge stamp.
- **Fisik:** squat iron giant with three chimney vents, enormous piston-like hammer forearm, furnace bell chamber in chest, slate plated legs, glowing molten seams (stylized). Silhouette heavy and low versus Colossus.
- **Arena:** circular forge with two cooling units and three safe lanes, visible amber hazard stripes. Cooling puzzle before battle opens arena, not repeated full puzzles.
- **Phase 1:** Hammerfall overhead, two-hit alternating piston punches (parry-able), vent cone of heat warning. Heavy punish exposed side joints after hammerfall.
- **Phase 2:** Core overheats; rotate around telegraphed heat lanes, use short interaction on already active coolant while boss is exhausted or heavy stagger after vent. Vulnerability changes from armor to chest, no attack immunity timer.
- **Kekalahan dan hadiah:** Warden powers down and safety lights turn green. F04, Embersteel blueprint, forge emblem. Ledger states Caelen used destination **Atlas Spire**. Avarn's crown-split emblem appears as machine control.
### FB04 — **Rimehorn, the Ironclad Ram**
Large mountain ram with curled iron-like horns, frost-blue wool, copper cracks and crystal shoulder plates. Old mine workers once followed it safely through blizzards. It lashes out at loud overloaded signal; not villain. Short charged lane, stomp ring, horn hook if close (parryable). At half HP sheds frozen shell, quicker charges and a wide recovery at end. Reward Rimehorn plate, cosmetic horn motif; no need to defeat for M11–13.

## W06 — Mournbone Reach

### B06 / D06 — **The Bell-Eater**
- **Latar cerita:** Vespera's predecessors built this tall keeper to protect memorial recordings under Cairnback. It has been consuming the conflicting resonances Avarn injected into their archives. The machine wants silence and traps any voice it hears; Maeve believes it can be freed.
- **Fisik:** tall hollow bronze construct with elongated cloak-like stone panels, bell-shaped chest cavity and a rotating black-gold ring around shoulders; face small luminous amber mask. No human bones or gore; body carved like a memorial bell.
- **Arena:** open ossuary chamber beneath ancient shell ribs and five bell markers, soft amber lights cut through grey mist. Pre-door puzzle selects recording with matching timestamp, no timed audio requirement.
- **Phase 1:** Bell Staff Sweep (parryable), pulse outward from chest (two visible rings, safe lanes), short slam that leaves a clear recovery. 
- **Phase 2:** Absorbs three echo markers, projects staggered wave lanes and tries to silence the core. Break an exposed marker during recoveries or heavy stagger bell ring; player interrupts the second pulse by attacking core. No blind audio attack; pulses visual & sound cues. 
- **Kekalahan dan hadiah:** Bell stops and rings once naturally; name entries restored as physical archive. R06, Mournguard blueprint, echo bell cosmetic. Vesper log reveals Avarn's manipulation and Elin/Alia voices are recordings.
### FB06 — **Cairnback's Last Vigil**
A guardian construct assembled from weathered fragments of the ancient nonhuman shell (actual Cairnback remains a scenic skeleton, does NOT rise/move), four low stone limbs, tall curved shell-panel crown, amber lantern eyes. Created by mourners to protect the giant resting place. Resonance has made it attack visitors who carry the distorted compass seal. Ground ring stomp, slow jaw-like panel clamp (dash outside clamp range), sweeping shell wing after visible turn; cracked crown lights during recovery. Second half uses two alternating shockwave lanes and vulnerable lantern. Defeat releases seal and settles stone guardian. Reward Vigil ornament and fossil resin, story shows the old caretaker preserved names instead of weapons.

## W07 — Aeralis Archipelago

### B07 / D07 — **The Windkeeper**
- **Latar cerita:** Designed by Luma's ancestors to keep the floating gardens balanced; after portion of the Starway anchors failed, Windkeeper follows its mandate too aggressively and pulls all anchor weight to itself. It is a miniature mirror of Caelen/Avarn's centralized strategy.
- **Fisik:** nimble floating cone-shaped wood and white-stone guardian with three long sail fins, bright golden lens, ribbon joints and a counterweight swinging beneath. Wings fold into spear-like shapes, distinct from bulky previous bosses.
- **Arena:** wide fenced circular garden terrace above cloud sea, three anchor symbols at edge, reliable ground and no falling as boss punish. Pre-fight align three counterweights.
- **Phase 1:** Sail Slice (wind-up wings fold, parryable near body), glide sweep (wide arc, marked shadow), narrow wind lance from lens (dash sideways outside lane).
- **Phase 2:** Vortex pulls gently toward center with escape lane, swings counterweight in telegraphed arc, then boss lowers for melee. Activate anchor during recovery or hit exposed weight/core; no extended platform parkour. 
- **Kekalahan dan hadiah:** Windkeeper releases anchors, distributes energy and resumes calm rotation. R07, Windweave blueprint/decor, proof of distributed network.
### FB07 — **Aurora Kite**
Giant living cloudray, ivory manta-like wings with fabric-like pastel edges, star-shaped tips and feathered tail, glows like sunrise. Usually guides boats; disrupted routes make it defensive. Glide after shadow marker, twin wing slaps (parryable on ground), air bolt that travels predictable lane; hover short, lands often. Half HP temporarily folds wings, leaps and lands into a visible safe circle edge, recover. Playable on grounded terrace; no need for flying or ranged-only build. Reward Aurora cloth cosmetic, windglass and travel journal.

## W08 — Tempest Crown

### B08 / D08 — **Tempest Conductor**
- **Latar cerita:** A towering conductor entrusted to protect station against lightning, powered by safety relays; when central authority consumed its capacity it began channeling all charges inward. Memory records warn that Avarn is commandeering relay guardians.
- **Fisik:** tall angular construct from copper and dark slate; forked arms and three orbiting ceramic insulator hoops, glowing blue core and gold thunder line; statue silhouette like broken tuning fork, not humanoid villain.
- **Arena:** circular vault with three conductor pylons, non-flashing symbols and clear grounding areas; no random damage.
- **Phase 1:** Fork Strike (parryable, slow two hits), Thunder Spear line (telegraph), Grounding Slam ring. Core lowers visibly after cast.
- **Phase 2:** Charge three pillars sequentially; each opening occurs after boss misses an attack; deactivate via short press or break pylon with attack; boss continues readable normal attacks. Once any pylon broken, core opens, no endless shield. 
- **Kekalahan dan hadiah:** R08, Stormlink blueprint, signal to W05; record of Avarn ordering the original Vesper route severed. Restored relay stabilizes final battlefield. 
### FB08 — **Stormwake Wyvern**
Ancient flying guardian with swept-back wings shaped like dark glass sails, copper lightning veins, pronounced blunt crown and long tail, storms gathering around wingtips. It protected the station until it mistook the faulty relay for sudden beacon danger. Ground stomp, tail sweep parryable, wing dash telegraph with wide lightning lane, half HP releases localized thunder orb (consistently marked). Frequent grounded windows; no mandatory aerial chase. Reward Stormwake charm, storm silk, weather record; optional.

## W05 — Skyglass Vale

### FB05 — **The Unwritten Marshal**
Optional field boss, legendary subordinate enforcer of Avarn who remains a Starway construct rather than an NPC needed for story. Tall armored humanoid made of pearl stone and folded mirror panels, blank circular visor, segmented silver-lavender halberd, compass plate. Used to enforce forbidden tolls and close passage to those who refused Avarn. Three-hit halberd sequence with readable delay, mirror-step (destination glyph appears), parryable thrust, 180° sweep; phase 2 adds one false afterimage body that emits no damage and a delayed cross cut. Real armor glows before impact, false ghost fades. Reward Marshal sigil cosmetic, elite material, journal testimony proving Avarn controlled access. Optional test before Final D05; cannot lock M14–17.

### B05 / D05 — **AVARN, THE FIRST WARDEN** (Legendary Final Boss)

**Identitas:** Avarn is a legendary warrior and one of the creators of Starway. Legends initially describe a hero who opened the first road between separated cities. His belief slowly twisted into control: no one should be allowed to travel without his consent, because he believed only he could protect the world from chaos. Other wardens resisted, sealed his still-living body beneath Atlas Spire, and erased his authority from the map. He survived the seal, slowly corrupted routes, and worsened the old Vesper rupture. Caelen’s Atlas Engine weakened the last barrier; Avarn promised Caelen a way to recover Alia using false interpretation of recorded echoes. He has no intention of restoring the dead. He wants every Starway, every tower, and the right to decide everybody's path. He remains responsible for Vesper and his corruption; Caelen still bears responsibility for deliberately draining other regions.

**Fisik dan skala:** original tall, imposing humanoid (roughly 1.5–1.8x player avatar, scale to be tested). Dark indigo layered armor over a weathered ivory tunic, asymmetric shoulder shaped like split compass fins, thin crown of interrupted bronze rings floating above his head, long segmented cloak split into two weighted panels; weathered face visible in phase one, hair tied back silver-black. Weapon **Terminus**, a broad angular blade with a hollow spine holding separated compass segments, which he rotates to reorient the edges of his power; not a copy of any existing game weapon. Palette midnight, pearl, deep bronze, core bright cyan turning amber when building power. Silhouette and blade remain readable; do not hide attack animation in VFX.

**Kekuatan:** command of route geometry, energy redirection, precision dueling, delayed echoes of attacks. He cannot kill via cutscene or teleport player into unavoidable danger; stable relay restricts his arena control and enables counters. Player fights directly. Caelen and Soren keep relay operating through radio/dialogue; no mandatory NPC escorts or AI combat party.

**Arena:** chamber atop Atlas Spire — marble circular floor divided into compass quadrants, 3 relay marks around rim, no cliff/fall hazard. Open sight lines to eight distant light rays. Checkpoint before fight. D05's earlier Prism Mote/Sentry encounters and one quick node alignment teach final telegraph language. Atlas Engine is environment apparatus, **not final boss and not a separate HP sponge**.

| Phase | Identity / mechanic | Attack examples & counters | Story beats |
|---|---|---|---|
| I — Legendary Duel (~100–65%) | Avarn uses blade and precision, like a real master swordsman rather than pattern spam | **Fourfold Edge** 3-hit combo, final delayed sweep parryable; **Compass Lunge** marks straight lane then thrust, dash sideways outside lane; **Warden's Reversal** guard stance telegraphs counter, break poise with heavy or punish after guard expires. Clear recovery between combos; Grimoire has a window without physical parry. | "Kau melangkah sejauh ini karena aku membiarkan jalan-jalan itu terbuka." Player proves mastery. |
| II — Sovereign of Roads (~65–30%) | Avarn invokes Starway, geometry power changes attack shapes but same camera/ground | **Road Severance** two parallel lane cuts telegraph; **Gates of Accord** two destination glyphs, real arrival shows solid icon, delay then slash; **Crown Pulse** outward visible rings with safe sectors; **Echo Blade** delayed duplicate of previous sweep, readable separate shimmer. After sequence his crown segments disperse; hit core/armor to stagger, not force puzzle press. Relays remove the unavoidable part as established by story. | "Tidak ada perjalanan tanpa izin. Tidak ada yang tersesat jika semua orang berjalan di jalan yang kupilih." |
| III — The Crown Falls (~30–0%) | Armor splinter effect exposes face, faster duel + single route mechanic, not new controls or excessive damage multiplier | **Last Authority** deliberate three heavy arcs, distinct wind-ups; **Severed Horizon** one major lane cut followed by punish window; **Terminus Descent** overhead strike with long lift and ground shape (dash outside marked area); retains 1 delayed echo after familiar move. Avarn becomes more desperate, attacks broad; reward accurate spacing and parry, but non-parry builds fully viable through dash and positioning. | "Kau tidak paham apa yang hilang ketika manusia dibiarkan memilih." The player's victories and relationships reject his control. |

**Spektakel ultimate boss:** At start phase II, Avarn lifts the crown ring, distant towers dim briefly and cutscene < ~5 seconds optional skip; stable relay switches light back, wide wave across compass floor telegraphs next safe lane. No scripted damage during cinematic. At phase III, he breaks the crown himself to concentrate power inside blade; physical armor change is material/VFX switch, animation reuse, not expensive third full rig.

**Kekalahan:** Avarn falls to one knee, Terminus cracks, his authority seal breaks. He reaches for the junction and fails because player destroyed his combat strength and relay is distributed. He demands "Kau akan kehilangan seseorang lagi. Lalu kau akan mengerti." Player responds; Avarn is permanently sealed again in a transparent, inert core without authority, held by the recovered wards, and vanishes from the active battlefield. No escape sequel hook, no fake-out. The legendary threat is genuinely defeated by the player. Avarn is not redeemed; the emotional payoff comes from Caelen accepting the truth and Rowan receiving Elin's recorded last words in **M17**.

**Hadiah terjamin:** Core Seal (story), **Warden's Remnant blueprint** (entitlement for armor, appearance and materials, not a weapon tier), Wayfarer title after epilog, optional Terminus-inspired original compass adornment cosmetics, boss journal. No pay-to-win, no exclusive power tied to ending dialogue. 
**Pertarungan ulang:** Atlas Trial version uses recovered archive data, clearly non-canon reenactment, no release of villain, guaranteed story reward cannot repeat. Difficulty optional after first clear. 
**Balancing:** Story solo readable and fair; legendary difficulty from rhythm, mastery, sustained consistency, not unfair one-shot or enormous HP. Test 30fps input, parry window/latency, safe gaps, telegraph readability, damage class parity, and boss clear time. Reward perfect parry with stagger + brief cinematic feedback (local only; shared party time not slowed).

## Boss production priority

- P1: Tidebound Sentinel only. Optional FB01 later if enough animation bandwidth; not 16 rigs simultaneously.
- Next chapters main dungeon boss first, optional field boss with re-used kit or skeleton if affordable. Keep distinct silhouettes via modular body, armor, VFX, movement timing, and arena logic; avoid generic recolor.
- Boss dossier and combat patterns are draft concepts; no final weapon/stat sheet or Roblox animation has been created.
- All named attacks original. Number of phases, HP thresholds, windups and windows are playtest targets, not final balance.
