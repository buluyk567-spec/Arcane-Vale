# Runes — 24 afinitas, 4 rarity tetap
[Kembali](README.md) | [Arsitektur](MODULAR_INTEGRATION.md) | [JSON](../../data/items/runes.json)

Setiap affinity adalah satu item unik, bukan Rare Fire hingga Mythic Fire. **Rare** adalah rarity terendah rune (Common/Uncommon masih untuk gear lain). Rune naik kelangkaan karena motif, cerita, ketersediaan dan jenis efek, tidak diberi multiplier power. Rare Fire harus layak dipakai hingga Avarn; Mythic bukan auto-win. Tidak ada rune fusion/upgrade, tidak membuat 24 model senjata per keluarga.

## Catalog
Durasi, nilai dan cooldown adalah rancangan awal. P=100 power bersama; angka % P merupakan pre-defense, bukan % HP musuh. HP% = max HP pemilik; posture% = meter max target. Satu proc per attack/cast yang sah, satu target utama kecuali efek menyatakan bounded secondary. Semua rarity punya motif idle, attack, proc melalui asset shared.

| ID | Rarity / Rune | Efek | Cooldown | Region / unlock | VFX (idle → trail → proc) |
|---|---|---|---:|---|---|
| RUN-FL | Rare / Fire | Burn: tickPct=9, ticks=3, intervalSec=1 | 11s | W01 / M02 | orange ember filaments → burning edge trail → ring of embers |
| RUN-WA | Rare / Water | Tidal Flow: restorePct=10, slowPct=10, durationSec=2 | 12s | W01 / M02 | floating teal droplets → fluid ribbon → small water ripple |
| RUN-NA | Rare / Nature | Renewal: healPct=5, durationSec=3 | 16s | W03 / M07 | leaf filaments at surface → green motes → brief seed bloom |
| RUN-WI | Rare / Wind | Tailwind: speedPct=10, durationSec=3 | 12s | W02 / M04 | thin flowing ribbons → curved air trail → wind pulse |
| RUN-EA | Rare / Earth | Stone Ward: barrierPct=8, durationSec=3 | 16s | W02 / M04 | ochre motes → dust arc → thin stone plates |
| RUN-PO | Rare / Poison | Venom: tickPct=6, ticks=5, intervalSec=1 | 13s | W03 / M07 | green violet droplets → venom mist trail → toxic mark |
| RUN-SA | Rare / Sand | Abrasion: posturePct=4 | 12s | W02 / M04 | fine tan grains → sand crescent → grit burst |
| RUN-LI | Rare / Lightning | Chain Shock: primaryPct=15, secondaryPct=10, maxSecondary=2, radius=8 | 12s | W02 / M04 | small yellow-blue forks → electric stroke → two bounded arcs |
| RUN-IC | Epic / Ice | Freeze: freezeSec=1, bossPosturePct=5 | 14s | W04 / M10 | frost flecks orbit → icy ribbon → brief crystal shell |
| RUN-BL | Epic / Blood | Blood Bond: healPct=5, requiresHPMissing=true | 15s | W06 / M13 | abstract crimson droplets, no gore → red ribbon → red pulse on owner |
| RUN-CR | Epic / Crystal | Facet Break: damagePct=23 | 12s | W04 / M10 | shimmering transparent facets → prism cut → crystal fragments |
| RUN-SO | Epic / Sound | Resonant Impact: damagePct=13, maxTargets=3, radius=7 | 12s | W06 / M13 | thin concentric ripples → wave trail → visible sound rings |
| RUN-MI | Epic / Mist | Veil: damageReductionPct=12, durationSec=3 | 16s | W06 / M13 | small pale fog threads → vanishing ribbon → mist outline on owner |
| RUN-SP | Epic / Spirit | Spirit Echo: damagePct=24, delaySec=0.8 | 12s | W06 / M13 | tiny pale soul lights → translucent stroke → echo flash |
| RUN-HO | Legendary / Holy | Radiant Mark: bonusPct=28, expiresSec=5 | 13s | W07 / M20 | white-gold orbiting halo glyphs → bright featherlike arc → short sun seal |
| RUN-DA | Legendary / Dark | Umbral Rend: damagePct=28, delaySec=1 | 13s | W06 / M20 | violet-black orbiting threads → shadow slash → delayed fold |
| RUN-AR | Legendary / Arcane | Resonance: bonusPct=32, expiresSec=6 | 13s | W07 / M20 | small orbiting lilac sigils → rune arc → brief geometric spell seal |
| RUN-GR | Legendary / Gravity | Gravity Knot: damagePct=12, maxTargets=3, radius=7, pullStuds=2, bossPosturePct=3 | 17s | W08 / M23 | distorted rings → bending particles → bounded inward pulse |
| RUN-TI | Legendary / Time | Afterbeat: damagePct=26, delaySec=1.2 | 13s | W08 / M23 | clocklike silver glyphs → afterimage trail → short timed echo; no time scale change |
| RUN-DR | Legendary / Dream | Dream Ward: barrierPct=7, durationSec=4 | 16s | W08 / M23 | soft floating motes → pastel trail → brief dream canopy on owner |
| RUN-VO | Mythic / Void | Null Fracture: damagePct=30 | 13s | W05 / M16 | floating dark star fragments → thin singularity arc → small black-violet rupture |
| RUN-CO | Mythic / Cosmos | Astral Cascade: damagePct=14, maxTargets=3, radius=8 | 14s | W05 / M16 | small star map halo → constellation line → three star motes fall in bounded area |
| RUN-CH | Mythic / Chaos | Rift Sequence: damagePct=10, hits=3, intervalSec=0.4 | 13s | W05 / M16 | shifting crimson geometric rings → angular multicolor line → three controlled fracture pulses |
| RUN-PR | Mythic / Prism | Spectrum Guard: barrierPct=8, durationSec=3 | 16s | W05 / M16 | chromatic faceted ring → narrow spectral ribbon → prismatic protective facets |

### Penjelasan efek dan fairness
- Burn/Poison: Fire 9%P ×3 tick, Poison 6%P ×5; tidak stack/perpanjang bebas. Crystal/Void: burst satu target, tidak menghapus pertahanan. Spirit/Dark/Time: delayed damage fixed interval, target valid/range verified pada trigger & execution; Time membentuk echo, **tidak mengubah waktu server, animation speed, cooldown atau i-frame**. Chaos 3 pulse deterministik, bukan RNG power; semua pulse satu proc.
- Water mengembalikan 10% resource maksimum yang aktif (stamina untuk fisik, Focus untuk Grimoire jika cast berbayar; satu pool saja, Revolver stamina not charged shots/reload); 10% slow common 2s. Wind ground speed 10%, bukan dash speed/i-frame; Earth/Dream/Prism barrier tidak ditumpuk, hanya durasi/persen relatif berbeda. Blood/Nature heal hanya pemilik, tanpa gore/lifesteal loop. Mist damage reduction tidak memberi invisibility atau invulnerability.
- Sand posture +4% hanya saat hit legally counts; Ice freeze 1s terhadap common yang tidak immune, target punya shared hard-CC immunity min 8s setelah end; boss tidak berhenti/beku/slow/tertarik, konversi Ice 5% posture hanya recovery window legal. Gravity pull maksimum 2 studs ke titik valid dengan clamp geometry, bukan menarik melewati hazard; boss convert 3% posture dan damage tetap sah. Rune posture tidak bypass boss phase gate. 
- Lightning chain original target + maksimum 2 lain dalam 8 studs dan line of sight; Sound/Cosmos AoE max3 total; jangan memicu proc dari secondary. Holy applies mark for next direct hit; Arcane mark only next direct damage skill; one stored charge, window expiry, cannot self-consume triggering strike, ultimate excluded. Mark consume non-proc, no recursion.
- All effects bounded: DoT delayed strikes no crit, no new rune event, no lifesteal; same affinitas per target strongest valid source only for persistent DoT/marks (separate player cooldowns), owner benefit nonstacking same category: shield replace stronger only, healing category/caps with armor/food, speed cap from gear, maxHP cost unaffected. No forced debuff immunity change on boss; no global boss lock. Defensive rune support does not trigger from ward/heal itself: must land direct verified hit.
- Direct hit valid when damage>0 on target, not misses, fully blocked/immune, damage tick, projectile reflection, environment, pet, ultimate cinematic or previous rune. cooldown starts only when proc applied; one owner+affinity per cooldown, global minimum 1s any rune; swap/death/teleport/reconnect cannot reset. Carry server timestamp or conservatively block rejoin; clear active status leaving area/invalid target/death and reset encounter; keep cooldown.

## Rarity & visual budget
| Rarity | Distinction | Budget per owner (draft) |
|---|---|---|
| Rare | natural elements, light edge particles + color trail | 1 ambient emitter + 1 attack trail |
| Epic | more elaborate exotic effects with distinctive shapes | 2 ambient emitters + 1 attack trail + small proc decal |
| Legendary | more layered glyph motif and activation accent | 2 ambient emitters + 1 trail + 1 short auxiliary accent |
| Mythic | complex but compact distinctive signature | same low-spec budget; high mode one extra brief effect, no screen-wide overlay |
Visual quality/complexity is not a combat advantage. Palette based on affinity not rarity; rarity UI border from rarity table. Reduced VFX and other-player culling; no per-frame spawned particle parts; pool, distance LOD; telegraph always visible. Rune particles attach via WeaponVisualAdapter rig, not alter model, collider or physical mass.

## Obtaining and swapping
- One socket per equipped weapon set. Preview/use free unsocket and swap at SAFE Rune Workbench out of combat, no consuming rune for swapping. Player owns rune ID (one copy sufficient for all builds, active on exactly one set at a time); simple inventory record, no tier ladder. SAFE idle preview only, no procs.
- M02 choose Fire or Water freely via Bram workshop intro; other available via deterministic materials from W01. Later recipe after chapter flags; optional elite/cache alternate drops (not mandatory). Every recipe uses 2 local materials + Trace Dust; Mythic optionally requires Remnant Core from first B05 or deterministic repeat exchange. For rare/elite/fieldboss materials provide workshop substitute ordinary-material exchange; guaranteed recipe once story flags and ordinary material bundle; no mandatory repeated farm. Rarity never gates weapon usage; only rune recipe availability. All story bosses beatable neutral.
- Old Fire Essence and 11 old essences (MAT-062–073) retired; data exact ingredients in runes.json. Existing previous-tier RUN-*-C/U/R/E/L/M not active; do not import old ladder.
