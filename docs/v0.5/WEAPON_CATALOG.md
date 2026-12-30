# Weapon Catalog — 12 combat archetypes, 72 item variants

> **Superseded oleh [v0.6 — One Weapon, Many Runes](../v0.6/README.md) untuk weapon/rune dan progression senjata.** Bagian ini adalah arsip desain v0.5; jangan implementasi rarity/tier weapon, rune per tier, Staff atau P1 weapon lama. Wings, armor, accessories, consumables yang tidak konflik tetap berlaku. Data canonical ada di [v0.6/data](../v0.6/data/README.md).

[Return to v0.5](README.md) | [Runes](RUNE_SYSTEM.md)

Design principle: similar to how fighting RPGs and classless action games create different movement identities per weapon, each Arcane Vale weapon family has a unique original stance, spacing, recovery, guard behavior, skill kit and ultimate. Rarity reskins/enhances a weapon without deleting its combat identity. All families can use the same rune framework. **No action choreography or proprietary game item copied.**

## Mechanics shared across families
- Player can learn all weapon families. Equip one main weapon set; paired daggers, shield, gauntlets are a single item/loadout (not two proc slots). A staff or bow remains viable against every main boss. Weapon mastery unlocks alternate combos/skills through normal combat and tutorial trials; no mandatory grind, no basic defense behind mastery.
- Base weapon Power P = rarity reference (100/120/145/175/210/250); a light strike deals e.g. 0.55 × P pre-defense. These are abstract tuning units, *not* production damage. All families use same P by tier; coefficient and cadence create combat differences. Armor/region enemy scaling tested before broad rollout. Actual animation timing in seconds and per-hit server validation decide output. One strike may hit several distinct targets if legal; each target once unless explicitly multi-hit.
- Guard/parry only on listed compatible families; every family can dodge. Ultimate earned via normal combat charge and explicit cooldown; no proc loop from ultimate visual hits. Skills cost stamina or Focus when appropriate, tuned after P0.
- Primary controls: M1/light chain, M2/heavy, Shift dash (match existing controls if mapped), dodge and defense, 3 weapon skills, ultimate; no default input conflict with flight. UI adaptive to keyboard/controller/touch. Codex must confirm actual controls before setting bindings.
- Standard runes socketed after starter instruction; all weapons exactly one active **Element Socket**, independent of weapon's base rarity. Higher rune capped by story unlock, not by weapon type. Effects are not built into every mesh variant and don't change weapon family/range.

## Weapon gameplay comparison
Scores 1–5 describe relative roles, not numeric stats. Reach = melee range in studs or projectile max distance; all placeholder.
| Family | Style | Reach (studs) | Speed / Defense / Impact / Mobility / Reach | Defense |
| --- | --- | --- | --- | --- |
| Sword & Shield | Duelist defensif; guard dan counter | 6 | 4/5/3/4/3 | Full block + parry; stamina guard |
| Greatsword | Heavy burst / posture breaker | 9 | 2/3/5/2/5 | Brace block terbatas; tidak ada parry presisi |
| Dual Daggers | Hit-and-run; speed dan precision | 4.5 | 5/1/2/5/2 | dodge/deflect singkat; tidak block kontinu |
| Longblade | Precision counter / stance rhythm | 7.5 | 4/3/3/4/3 | timed deflect/parry, block pendek berbiaya |
| Spear | Spacing, thrust, lane control | 11 | 3/3/4/3/5 | brace/deflect frontal pendek |
| Warhammer | Stagger / guard break, AOE lambat | 7 | 2/3/5/2/4 | brace frontal, tanpa parry cepat |
| Gauntlets | Martial brawler, short-range pressure | 4 | 5/3/3/5/1 | timed parry tangan; guard sempit |
| Chain Blade | Mid-range flexible arc / spacing | 10 | 3/1/3/3/5 | deflect ringan, dodge utama |
| War Scythe | Wide sweep dan multi-enemy control | 10 | 3/2/4/3/5 | dodge; deflect shaft terbatas |
| Bow | Ranged precision, charge dan kiting | 35 | 3/1/3/4/5 | tidak parry; dodge/mobile re-position |
| Staff | Ranged elemental caster / AOE | 28 | 3/2/3/3/5 | dodge, brief ward skill; tidak parry requirement |
| Sigil Tome | Setup / positional magic control, lebih strategis daripada Staff | 22 | 2/2/3/2/4 | dodge; ward singkat terpisah |

## Detailed movesets
### Sword & Shield (SS)
- **Rig/visual stance:** pedang satu tangan + shield terpisah di lengan kiri.
- **Light chain:** cut miring → shield jab → tebas balik → thrust penutup. Damage coefficients 0.55 / 0.45 / 0.6 / 0.75 × P; full chain duration example 2.4s inclusive recovery.
- **Heavy:** Shield Press; shove pendek lalu thrust; posture tinggi (1.15 × P pre-defense).
- **Defense & signature:** Full block + parry; stamina guard. Resolve: perfect parry memberi 1 charge untuk counter; maksimum 2, habis 6s.
- **Skill 1 — Harbor Riposte:** counter saat guard/parry sukses; tanpa auto-aim.
- **Skill 2 — Breakwater Bash:** shield rush pendek, putus guard.
- **Skill 3 — Circle Guard:** stance pertahanan singkat, hanya frontal.
- **Ultimate — Lantern Vow:** dua tebasan protektif lalu tusukan cahaya; target bisa keluar dari jangkauan.
- **Weakness:** musuh flanking, heavy unblockable; dodge tetap perlu.
- **Production:** one reusable base mesh/rig per archetype, original animation set, configuration and visual variants. P1 only SS & ST. Other movesets are a backlog.

### Greatsword (GS)
- **Rig/visual stance:** bilah lebar dua tangan, IK tangan sekunder.
- **Light chain:** ayun mendatar → angkat bilah dari bawah → overhead cleave. Damage coefficients 0.9 / 1 / 1.25 × P; full chain duration example 3.25s inclusive recovery.
- **Heavy:** Charged Cleave; wind-up panjang; recovery nyata, tidak auto-parry (1.8 × P pre-defense).
- **Defense & signature:** Brace block terbatas; tidak ada parry presisi. Weight: heavy charge meningkatkan posture damage saja sampai batas; gagal charge membuka pemain.
- **Skill 1 — Stonefall:** overhead slam berbentuk garis.
- **Skill 2 — Rising Mantle:** uppercut lebar; launch hanya common ringan.
- **Skill 3 — Horizon Part:** tebas lebar dengan step tetap.
- **Ultimate — Mountain's Answer:** charge tertelegraph lalu satu impact berbentuk kipas, recovery panjang.
- **Weakness:** ranged/kiting; heavy misses costly.
- **Production:** one reusable base mesh/rig per archetype, original animation set, configuration and visual variants. P1 only SS & ST. Other movesets are a backlog.

### Dual Daggers (DB)
- **Rig/visual stance:** dua dagger, attachment tangan terpisah.
- **Light chain:** jab kanan → cut kiri → cross cut → pivot stab → twin withdraw. Damage coefficients 0.34 / 0.34 / 0.4 / 0.44 / 0.62 × P; full chain duration example 2.15s inclusive recovery.
- **Heavy:** Twin Pierce; kedua bilah masuk satu strike registry (0.95 × P pre-defense).
- **Defense & signature:** dodge/deflect singkat; tidak block kontinu. Tempo: setiap 3 strike valid tanpa miss memberi langkah lincah berikutnya, tidak tambah proc rate.
- **Skill 1 — Slipcut:** sidestep lalu cut pada target dalam jangkauan.
- **Skill 2 — Twin Pin:** dua stab cepat, interrupt ringan.
- **Skill 3 — Backdraft:** retreat slash, tanpa teleport lewat tembok.
- **Ultimate — Silver Wake:** empat sapuan cepat dengan arah terkunci tiap bagian, last hit recovery.
- **Weakness:** musuh armor/area besar; stamina cepat habis jika spam.
- **Production:** one reusable base mesh/rig per archetype, original animation set, configuration and visual variants. P1 only SS & ST. Other movesets are a backlog.

### Longblade (LB)
- **Rig/visual stance:** pedang ramping satu atau dua tangan dengan sheath.
- **Light chain:** draw cut → step slash → reverse arc → point thrust. Damage coefficients 0.62 / 0.62 / 0.66 / 0.9 × P; full chain duration example 2.7s inclusive recovery.
- **Heavy:** Measured Draw; hold sejenak, satu arc rapi (1.4 × P pre-defense).
- **Defense & signature:** timed deflect/parry, block pendek berbiaya. Focus: timing chain dalam window memberi 1 stack maksimum 3; dibelanjakan pada heavy, tidak infinite.
- **Skill 1 — Quiet Edge:** draw slash berjarak sedang.
- **Skill 2 — Stillwater Step:** short evade-to-thrust, window ditandai.
- **Skill 3 — Mirror Turn:** deflect posture counter.
- **Ultimate — One Clear Horizon:** tiga cut dengan telegraph jeda, tidak teleport lintas arena.
- **Weakness:** break focus saat terganggu; memerlukan timing.
- **Production:** one reusable base mesh/rig per archetype, original animation set, configuration and visual variants. P1 only SS & ST. Other movesets are a backlog.

### Spear (SP)
- **Rig/visual stance:** tombak panjang dua tangan.
- **Light chain:** jab → thrust panjang → butt-end strike → sweep pendek. Damage coefficients 0.65 / 0.75 / 0.5 / 0.9 × P; full chain duration example 2.85s inclusive recovery.
- **Heavy:** Braced Thrust; satu jalur sempit, bukan hitbox penuh (1.45 × P pre-defense).
- **Defense & signature:** brace/deflect frontal pendek. Tip zone: kena bagian ujung dalam jangkauan ideal memberi posture bonus 15%, bukan damage wajib.
- **Skill 1 — Pinepoint:** thrust tepat dalam lane.
- **Skill 2 — Anchor Sweep:** sweep untuk menciptakan jarak.
- **Skill 3 — Hold the Line:** brace lalu counter hanya jika enemy mendekat.
- **Ultimate — Compass Lance:** tiga thrust berurutan pada garis yang dibaca, terakhir sweep.
- **Weakness:** lawan sangat dekat dari samping, recovery setelah thrust panjang.
- **Production:** one reusable base mesh/rig per archetype, original animation set, configuration and visual variants. P1 only SS & ST. Other movesets are a backlog.

### Warhammer (WH)
- **Rig/visual stance:** palu dua tangan kepala modular.
- **Light chain:** side swing → pummel → overhead smash. Damage coefficients 0.85 / 0.65 / 1.2 × P; full chain duration example 3.05s inclusive recovery.
- **Heavy:** Foundation Crush; marker tanah dan impact singkat (1.75 × P pre-defense).
- **Defense & signature:** brace frontal, tanpa parry cepat. Impact: heavy dan finisher punya posture coefficient tinggi; tidak menambah hard CC tanpa batas.
- **Skill 1 — Anvil Drop:** slam lingkaran kecil.
- **Skill 2 — Rivet Drive:** dorong kepala palu ke guard.
- **Skill 3 — Fault Step:** step pound yang menandai tanah.
- **Ultimate — Resonant Anvil:** dua dentuman terpisah di area, tiap cue jelas.
- **Weakness:** mobilitas minim, musuh bergerak cepat.
- **Production:** one reusable base mesh/rig per archetype, original animation set, configuration and visual variants. P1 only SS & ST. Other movesets are a backlog.

### Gauntlets (GF)
- **Rig/visual stance:** sarung tangan mekanis/arcane kiri-kanan.
- **Light chain:** jab → cross → elbow → palm → step kick. Damage coefficients 0.32 / 0.36 / 0.42 / 0.45 / 0.65 × P; full chain duration example 2s inclusive recovery.
- **Heavy:** Knuckle Drive; palm strike, posture tinggi pada target dekat (1.1 × P pre-defense).
- **Defense & signature:** timed parry tangan; guard sempit. Rhythm: dua chain berbeda membuka skill follow-up; tidak hitstun loop.
- **Skill 1 — Pulse Palm:** dorongan pendek.
- **Skill 2 — Pivot Strike:** putar langkah dan elbow counter.
- **Skill 3 — Ground Pulse:** pukulan tanah kecil, tidak mengangkat boss.
- **Ultimate — Unbound Rhythm:** rangkaian pukulan original dengan finisher palm burst.
- **Weakness:** jangkauan terpendek; musuh keep-away dan hazard.
- **Production:** one reusable base mesh/rig per archetype, original animation set, configuration and visual variants. P1 only SS & ST. Other movesets are a backlog.

### Chain Blade (CH)
- **Rig/visual stance:** bilah sabit pendek dengan rantai energi visual segment; tidak fisika tiap link.
- **Light chain:** lempar arc → tarik bilah → sweep rendah → putar balik. Damage coefficients 0.65 / 0.55 / 0.7 / 0.85 × P; full chain duration example 2.9s inclusive recovery.
- **Heavy:** Extended Sweep; arc luas, recovery setelah tarik (1.35 × P pre-defense).
- **Defense & signature:** deflect ringan, dodge utama. Tension: posisi bilah extended/retracted mengubah move legal; tarik kembali sebelum heavy kedua.
- **Skill 1 — Tether Arc:** lempar bilah dalam arc terukur.
- **Skill 2 — Reel Step:** tarik bilah dan step ke arah aman; tanpa pull boss.
- **Skill 3 — Ring Sweep:** coverage crowd, recovery panjang.
- **Ultimate — Orbit Break:** dua putaran bilah terarah lalu retract; tidak continuous hit.
- **Weakness:** lawan close pressure dan dinding; line-of-sight wajib.
- **Production:** one reusable base mesh/rig per archetype, original animation set, configuration and visual variants. P1 only SS & ST. Other movesets are a backlog.

### War Scythe (SC)
- **Rig/visual stance:** gagang dua tangan dan bilah sabit besar off-axis.
- **Light chain:** wide sweep → reverse hook → vertical reap. Damage coefficients 0.8 / 0.75 / 1.05 × P; full chain duration example 3s inclusive recovery.
- **Heavy:** Crescent Reap; sapuan lebar, wind-up terbaca (1.5 × P pre-defense).
- **Defense & signature:** dodge; deflect shaft terbatas. Arc coverage: jumlah target per swing dibatasi 4; bonus posture bila edge kena, tidak mendobel damage.
- **Skill 1 — Crescent Pull:** hook kecil common di tanah, boss hanya damage ringan.
- **Skill 2 — Gathering Arc:** sapuan setengah lingkaran.
- **Skill 3 — Waning Step:** backstep reap.
- **Ultimate — Full Moon Crossing:** dua crescent saling silang lalu penutup satu hit.
- **Weakness:** recovery lama, target tunggal cepat.
- **Production:** one reusable base mesh/rig per archetype, original animation set, configuration and visual variants. P1 only SS & ST. Other movesets are a backlog.

### Bow (BW)
- **Rig/visual stance:** busur dan quiver kosmetik, projectile visual sendiri.
- **Light chain:** quick shot → aimed shot → draw shot. Damage coefficients 0.6 / 0.7 / 0.95 × P; full chain duration example 2.8s inclusive recovery.
- **Heavy:** Full Draw; charge, projectile server sweeps (1.55 × P pre-defense).
- **Defense & signature:** tidak parry; dodge/mobile re-position. Draw: hold membuka penetrasi posture (bukan melewati tembok); release awal legal tapi damage lebih rendah.
- **Skill 1 — Piercing Line:** charged arrow, max 2 target sejajar jika valid.
- **Skill 2 — Scatter Flight:** fan 3 arrows tetapi hit registry target per cast.
- **Skill 3 — Trail Step:** short evade lalu quick shot.
- **Ultimate — Northstar Volley:** marked volley pada radius kecil; ring telegraph; capped strikes.
- **Weakness:** enemy gap closer, LOS, charge recovery.
- **Production:** one reusable base mesh/rig per archetype, original animation set, configuration and visual variants. P1 only SS & ST. Other movesets are a backlog.

### Staff (ST)
- **Rig/visual stance:** staff satu tangan, focus crystal dan cast hand.
- **Light chain:** arcane bolt → reverse bolt → pulse shot. Damage coefficients 0.6 / 0.65 / 0.95 × P; full chain duration example 2.65s inclusive recovery.
- **Heavy:** Charged Orb; satu orb/area kecil, charge cancellable hanya awal (1.3 × P pre-defense).
- **Defense & signature:** dodge, brief ward skill; tidak parry requirement. Focus meter: skill consumes focus, natural regeneration dan basic hits; tidak rune-locked.
- **Skill 1 — Beacon Bolt:** proyektil terarah dengan hit registry.
- **Skill 2 — Ward Circle:** lingkaran pelindung singkat, tanpa infinite shield.
- **Skill 3 — Arcane Well:** area pulse 2 ticks, satu rune trigger maksimum.
- **Ultimate — Starfall Beacon:** cahaya kompas menandai area lalu serangan energi bertahap capped.
- **Weakness:** pressure jarak dekat, cooldown, LOS.
- **Production:** one reusable base mesh/rig per archetype, original animation set, configuration and visual variants. P1 only SS & ST. Other movesets are a backlog.

### Sigil Tome (TM)
- **Rig/visual stance:** buku terbuka melayang di dekat tangan + sigil focus.
- **Light chain:** glyph bolt → seal flick → glyph detonation. Damage coefficients 0.5 / 0.55 / 1 × P; full chain duration example 2.75s inclusive recovery.
- **Heavy:** Inscribed Burst; detonate satu anchor (1.35 × P pre-defense).
- **Defense & signature:** dodge; ward singkat terpisah. Seal: maksimal 2 marker valid sekaligus, lifetime 6s; trigger tidak auto-melacak/menembus dinding.
- **Skill 1 — Ink Anchor:** letakkan tanda sementara pada tanah valid.
- **Skill 2 — Seal Detonation:** ledakkan marker aktif; belum ada marker tidak membuang skill.
- **Skill 3 — Script Ward:** armor singkat sendiri, tidak mengunci boss.
- **Ultimate — Atlas Unfolded:** satu grid sigil original yang meledak berurutan, area terbaca.
- **Weakness:** setup hilang saat target pindah; low immediate burst.
- **Production:** one reusable base mesh/rig per archetype, original animation set, configuration and visual variants. P1 only SS & ST. Other movesets are a backlog.

## Named weapon variants
Same family uses same motion framework. Variant = distinct name, look, tier, crafting recipe, and power; special passive comes primarily from rune and role. Blueprint family recipes are optional additions to existing boss reward, never required for story.

| ID | Family | Name | Rarity / P | Visual | Region / unlock after |
| --- | --- | --- | --- | --- | --- |
| WP-SS-C | Sword & Shield | Harbor Guard | Common / 100 | pedang besi pendek, perisai kayu bergaris teal | W01 / M01 |
| WP-SS-U | Sword & Shield | Roadkeeper's Oath | Uncommon / 120 | baja bertrim kuningan, shield segi enam | W02 / M07 |
| WP-SS-R | Sword & Shield | Heartbark Aegis | Rare / 145 | urat kayu hidup dan ukiran daun | W03 / M10 |
| WP-SS-E | Sword & Shield | Mournguard Buckler | Epic / 175 | perisai obsidian berbingkai bronze, lentera kecil | W06 / M20 |
| WP-SS-L | Sword & Shield | Sailspire Protector | Legendary / 210 | perisai putih seperti layar dengan inti emas | W07 / M23 |
| WP-SS-M | Sword & Shield | Warden's Remnant — Lantern Oath | Mythic / 250 | pedang prisma putih, shield kompas empat arah pecah | W05 / M16 |
| WP-GS-C | Greatsword | Pier Cleaver | Common / 100 | bilah besi tebal pangkal kayu | W01 / M01 |
| WP-GS-U | Greatsword | Wheatland Colossus | Uncommon / 120 | bilah perunggu bercabang ujung segi | W02 / M07 |
| WP-GS-R | Greatsword | Rootsplitter | Rare / 145 | bilah batu hijau dengan urat akar | W03 / M10 |
| WP-GS-E | Greatsword | Embersteel Bastion | Epic / 175 | logam gelap garis bara | W04 / M13 |
| WP-GS-L | Greatsword | Stormneedle Breaker | Legendary / 210 | bilah kaca badai dan palang tembaga | W08 / M26 |
| WP-GS-M | Greatsword | Warden's Remnant — Fallen Meridian | Mythic / 250 | punggung bilah starglass dengan kompas retak | W05 / M16 |
| WP-DB-C | Dual Daggers | Salt-Twin Knives | Common / 100 | pisau kecil gagang kulit | W01 / M01 |
| WP-DB-U | Dual Daggers | Courier Fangs | Uncommon / 120 | dagger tembaga melengkung | W02 / M07 |
| WP-DB-R | Dual Daggers | Moonfern Twins | Rare / 145 | bilah tipis motif pakis | W03 / M10 |
| WP-DB-E | Dual Daggers | Echo Needle Pair | Epic / 175 | bilah ungu abu dengan lubang resonansi | W06 / M20 |
| WP-DB-L | Dual Daggers | Tempest Talons | Legendary / 210 | dagger kaca biru, kawat emas | W08 / M26 |
| WP-DB-M | Dual Daggers | Warden's Remnant — Silent Wake | Mythic / 250 | dua prisma melengkung seperti garis fajar | W05 / M16 |
| WP-LB-C | Longblade | Dock Longblade | Common / 100 | bilah lurus sempit sheath kain | W01 / M01 |
| WP-LB-U | Longblade | Waymark Sabre | Uncommon / 120 | bilah sedikit melengkung dengan crest kurir | W02 / M07 |
| WP-LB-R | Longblade | Ferncrest Edge | Rare / 145 | bilah hijau pucat, motif akar | W03 / M10 |
| WP-LB-E | Longblade | Cairnfall Blade | Epic / 175 | bilah abu gelap dengan echo ring | W06 / M20 |
| WP-LB-L | Longblade | Aurora Line | Legendary / 210 | bilah putih emas seperti paruh layar | W07 / M23 |
| WP-LB-M | Longblade | Warden's Remnant — Free Passage | Mythic / 250 | bilah kaca panjang dengan garis cahaya terputus | W05 / M16 |
| WP-SP-C | Spear | Tidewatch Pike | Common / 100 | ujung baja segi tiga gagang kayu | W01 / M01 |
| WP-SP-U | Spear | Roadmarker Spear | Uncommon / 120 | ujung tembaga motif rambu | W02 / M07 |
| WP-SP-R | Spear | Thornwake Lance | Rare / 145 | daun duri diujung | W03 / M10 |
| WP-SP-E | Spear | Cinderline Pike | Epic / 175 | kepala tombak logam ember | W04 / M13 |
| WP-SP-L | Spear | Windwake Glaive | Legendary / 210 | bilah putih seperti layar kecil | W07 / M23 |
| WP-SP-M | Spear | Warden's Remnant — Open Meridian | Mythic / 250 | tombak kaca dengan ring kompas dan ferrule emas | W05 / M16 |
| WP-WH-C | Warhammer | Dock Maul | Common / 100 | palu besi persegi | W01 / M01 |
| WP-WH-U | Warhammer | Millstone Hammer | Uncommon / 120 | kepala palu motif batu mill | W02 / M07 |
| WP-WH-R | Warhammer | Briar Anvil | Rare / 145 | batu hijau dikelilingi kayu | W03 / M10 |
| WP-WH-E | Warhammer | Furnace Heart | Epic / 175 | palu dari pelat tungku berinti bara | W04 / M13 |
| WP-WH-L | Warhammer | Stormground Maul | Legendary / 210 | palu tembaga dan isolator putih | W08 / M26 |
| WP-WH-M | Warhammer | Warden's Remnant — Broken Toll | Mythic / 250 | kepala prisma berbentuk kompas terbuka | W05 / M16 |
| WP-GF-C | Gauntlets | Harbor Bracers | Common / 100 | sarung tangan kulit baja buku jari | W01 / M01 |
| WP-GF-U | Gauntlets | Wayfarer Knuckles | Uncommon / 120 | pelindung marun dan gear kecil | W02 / M07 |
| WP-GF-R | Gauntlets | Barkweave Fists | Rare / 145 | cangkang daun berkait kayu | W03 / M10 |
| WP-GF-E | Gauntlets | Ember Piston | Epic / 175 | gauntlet tembaga berlampu bara | W04 / M13 |
| WP-GF-L | Gauntlets | Galeweave Grips | Legendary / 210 | pelat biru putih dengan filamen udara | W07 / M23 |
| WP-GF-M | Gauntlets | Warden's Remnant — Open Hands | Mythic / 250 | cincin cahaya melayang di sekitar buku jari | W05 / M16 |
| WP-CH-C | Chain Blade | Pierline Hook | Common / 100 | bilah kait kecil, rantai pendek | W01 / M01 |
| WP-CH-U | Chain Blade | Courier's Coil | Uncommon / 120 | bilah baja dengan sambungan tembaga | W02 / M07 |
| WP-CH-R | Chain Blade | Bramble Tether | Rare / 145 | mata bilah duri, tether hijau | W03 / M10 |
| WP-CH-E | Chain Blade | Ossuary Chain | Epic / 175 | rantai energi abu ungu dengan ring memorial | W06 / M20 |
| WP-CH-L | Chain Blade | Sailthread Blade | Legendary / 210 | bilah ramping pelat putih, garis angin | W07 / M23 |
| WP-CH-M | Chain Blade | Warden's Remnant — Severed Chain | Mythic / 250 | segmen prisma mengorbit ujung rantai | W05 / M16 |
| WP-SC-C | War Scythe | Reed Reaper | Common / 100 | sabit bulat logam polos | W01 / M01 |
| WP-SC-U | War Scythe | Harvest Crest | Uncommon / 120 | sabit kuningan motif gandum | W02 / M07 |
| WP-SC-R | War Scythe | Rootmoon Scythe | Rare / 145 | bilah hijau seperti daun besar | W03 / M10 |
| WP-SC-E | War Scythe | Mournbone Crescent | Epic / 175 | bilah melengkung gading fosil resin, bukan tulang asli | W06 / M20 |
| WP-SC-L | War Scythe | Aurora Harvester | Legendary / 210 | sabit iridesen pastel | W07 / M23 |
| WP-SC-M | War Scythe | Warden's Remnant — Quiet Moon | Mythic / 250 | sabit kaca gelap dengan bintang kecil di pangkal | W05 / M16 |
| WP-BW-C | Bow | Saltwood Bow | Common / 100 | kayu driftwood tali rami | W01 / M01 |
| WP-BW-U | Bow | Orchard Longbow | Uncommon / 120 | busur gandum dan kuningan | W02 / M07 |
| WP-BW-R | Bow | Canopy Thread | Rare / 145 | busur hidup motif daun | W03 / M10 |
| WP-BW-E | Bow | Frostline Bow | Epic / 175 | busur putih logam frost | W04 / M13 |
| WP-BW-L | Bow | Stormsilk Arc | Legendary / 210 | busur kaca biru dengan string cahaya | W08 / M26 |
| WP-BW-M | Bow | Warden's Remnant — Homeward Arrow | Mythic / 250 | busur prisma ring dan panah cahaya orisinal | W05 / M16 |
| WP-ST-C | Staff | Harbor Focus | Common / 100 | staf kayu driftwood kristal teal | W01 / M01 |
| WP-ST-U | Staff | Waymark Staff | Uncommon / 120 | staf kuningan ring rambu | W02 / M07 |
| WP-ST-R | Staff | Heartroot Spire | Rare / 145 | akar melilit kristal hijau | W03 / M10 |
| WP-ST-E | Staff | Embersteel Scepter | Epic / 175 | staf metal bara dan obsidian | W04 / M13 |
| WP-ST-L | Staff | Windglass Beacon | Legendary / 210 | inti windglass putih dengan pita biru | W07 / M23 |
| WP-ST-M | Staff | Warden's Remnant — Returning Star | Mythic / 250 | staf putih prisma, empat ring bintang | W05 / M16 |
| WP-TM-C | Sigil Tome | Harbor Ledger | Common / 100 | buku kain biru, glyph tembaga | W01 / M01 |
| WP-TM-U | Sigil Tome | Courier Codex | Uncommon / 120 | folio marun dan peta abstrak | W02 / M07 |
| WP-TM-R | Sigil Tome | Moonfern Grimoire | Rare / 145 | daun kertas berlapis emas | W03 / M10 |
| WP-TM-E | Sigil Tome | Vesper Archive | Epic / 175 | buku obsidian dengan pita amber | W06 / M20 |
| WP-TM-L | Sigil Tome | Stormsignal Folio | Legendary / 210 | folio putih dengan cincin cuaca | W08 / M26 |
| WP-TM-M | Sigil Tome | Warden's Remnant — Unwritten Pages | Mythic / 250 | buku prisma terbuka dan halaman cahaya geometris | W05 / M16 |


## Obtaining and upgrading
- Sword & Shield / Staff starter via Guild/merchant baseline; preserve optional S02 choosing starter blueprint and free bundle. Other weapon families available as W01 common when that family is implemented (not P1).
- Each tier unlocked by route progress. Regional blueprint first clear grants selection of available weapon family (and other recipes unlock by archive/merchant); no need to farm one boss repeatedly. If B05, preserve Warden's Remnant blueprint, SS and Staff variants, add other families only with roster. Mythic weapon available post-B05, not required to defeat him.
- Item recipes in [data/weapons.json](data/weapons.json): material costs indicative, 2+i / 2+i / 1+i region materials for tier index i=0…5, plus Remnant Core for Mythic. Story quests supply sufficient choice of starter and regional gear path, merchant alternatives for ordinary materials; no requirement to kill a field boss. A weapon can be kept via **recast/transmog**: unlock skin and apply over same family; stats/rune remain from equipped item. No paid advantage.
- All six variants per family share one core animation set. Higher-rarity models differ silhouette details, emissive trim and rune attachment style, not collision size or advantage by visual size.
