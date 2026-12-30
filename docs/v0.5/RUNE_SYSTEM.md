# Arcane Runes — 12 elements × six rarity levels

> **Superseded oleh [v0.6 — One Weapon, Many Runes](../v0.6/README.md) untuk weapon/rune dan progression senjata.** Bagian ini adalah arsip desain v0.5; jangan implementasi rarity/tier weapon, rune per tier, Staff atau P1 weapon lama. Wings, armor, accessories, consumables yang tidak konflik tetap berlaku. Data canonical ada di [v0.6/data](../v0.6/data/README.md).

[Return to v0.5](README.md) | [Weapon catalog](WEAPON_CATALOG.md)

Rune is a replaceable elemental modification for any weapon. The Rune Workbench is a service inside existing safe-zone forge/guild network, no new named NPC required. Bram can teach it in Luminara Harbor after M02; P1 implementation optional after weapon baseline stable. Quest remains playable without runes.

## Player-facing system
1. Inventory → pick weapon → view one Element Socket. Choose rune at forge out of combat in SAFE zone; preview appearance (idle, swing/projectile, proc), effect, cooldown and boss conversion.
2. One active rune per weapon set, no stacking duplicate elements on dual weapons. Runes and wings are independent. Free unsocket/swap returns intact rune; upgrading requires it unequipped, consumes one previous tier and listed materials. No irreversible RNG. The user's favorite weapon may use any unlocked rarity of rune.
3. Base rune recipe unlocks by discovered element; upgrade tiers gated by chapter. Use local essence conversion (1 of each two materials yields 2 essence). Craft base Common=2 essence +1 Trace Dust, each next tier adds 1 essence and Dust, consumes previous tier; Mythic also 1 Remnant Core. Sources alternative gathering/craft/cache, no field boss mandatory. All tiers named and represented separately in data.
4. Rarity increases duration, magnitude and/or effect utility; cooldown decreases or remains equal. VFX more luxurious but does not modify collision or add extra damage instances. Element colors signify effect, rarity UI border signifies rank.

## Timing and fair control
- Eligible trigger = validated direct damaging strike (not miss, pure block, damage tick, environment, summoned/proc damage, reflected damage or fully immune). Rune triggers once per eligible attack/cast, once per owner element cooldown. Either light, heavy or supported direct skill; ultimate cinematic excluded initially. Trigger chooses the first valid primary target by deterministic order; secondary hits do not each invoke a rune. No recursion. Arcane and Light consume their stored charges only on eligible later hits.
- Cooldown in server seconds starts on successful proc, shared among weapons carrying same element; a shared 1s minimum between *any* rune triggers per owner. Cannot reset by swapping, unequipping, dying, or respawning; retain authoritative timestamps during session, and carry on region travel or use conservative cooldown on reconnect. Status is bounded per source-target-element and no free refresh; simultaneous same DoT on target use strongest active contribution, weaker instances suppressed (no multi-owner burn explosion). Beneficial effects limited to owner unless explicitly stated.
- **Freeze:** common only hard-stop while interruptible, elite 50% duration; boss never frozen, pulled, knocked down or slowed in its core action timings. Convert Ice proc on boss to a capped posture addition during legal vulnerable/recovery; if immune or unavailable, cosmetic chill only, no delayed surprise trigger. Boss has resistance multiplier for DoT/direct proc (initial 70% of normal damage), tune per phase; no stun-lock, no boss phase skip.
- No rune PvP by default. SAFE zones: preview/idle decoration only, no damage or proc actions. Procs/DoT/status cleared on encounter reset, target invalid, entering SAFE or leaving place; server authoritative; cooldown persists. No pushing over hazard boundaries; clamp Void pull within legal grounded nav and safe collision.
- Normalization: P is base weapon power of equipped tier **snapshot at strike**, not total final hit damage or the rune's rarity. Effects %P pre-defense; %HP refers owner's max HP; posture % refers meter max. Damage proc cannot trigger crit/lifesteal/rune or scale recursively. Healing/barrier cap and shared hard-control immunity apply. Damage and armor formulas in Equipment doc.
- User UI: icon + text (not color alone), countdown ring, condition, tier/element color, boss description, reason if cooldown/invalid. VFX on client using server-confirmed event, low-effect option.

## Element identities and visuals
### Fire (FL) — Burn
- **Use:** damage berkala; trigger: direct landed hit.
- **Effect rule:** Tick tiap 1s, damage % P per tick; tidak menumpuk/refresh bebas, max 5 ticks. Boss tetap kena burn dengan resistance.
- **Obtain:** W01 (Bram rune starter); W04 cinder dust/forge setelah terbuka. Essence recipe: copper trace + shell chip (1 each → 2 essence); first unlocked tier indicated in data.
- **Palette:** merah bara / amber. Idle: serat bara di bilah atau focus, titik api kecil. Swing/cast: trail lidah api tipis mengikuti kontak. Proc: lingkar bara pada target, ikon burn, bara bertahan selama tick. Mythic treatment: sigil matahari retak dan pusaran bara singkat, bukan layar merah.

### Ice (IC) — Freeze
- **Use:** hard control pendek; trigger: direct landed hit.
- **Effect rule:** Common non-immune freeze berhenti bergerak/aksi yang interuptible; elite 50% durasi; boss tidak freeze: chill kosmetik + % meter posture di recovery yang legal. Shared CC immunity 4s setelah thaw.
- **Obtain:** W01 starter craft lewat tideglass dust; W04 frost scale. Essence recipe: tideglass dust + brine mote (1 each → 2 essence); first unlocked tier indicated in data.
- **Palette:** cyan pucat / putih. Idle: embun beku dan serpihan es kecil. Swing/cast: trail es seperti kaca buram. Proc: kristal cetak berbingkai di kaki/armor target; tidak menutup cue. Mythic treatment: mahkota frost geometris pecah saat thaw, salju halus.

### Lightning (LT) — Chain Shock
- **Use:** crowd damage; trigger: direct landed hit.
- **Effect rule:** Primary damage % P, sampai extra target sah dalam 8 studs, tiap lompatan 60% damage primary, target unik dan LOS. Jika hanya satu target, hanya primary. Tidak stun atau blind.
- **Obtain:** W02 dustglass/waystation; W08 static dust dan copper coil. Essence recipe: dustglass + iron scrap (1 each → 2 essence); first unlocked tier indicated in data.
- **Palette:** biru elektrik / emas tembaga. Idle: filamen petir kecil di grip/core. Swing/cast: garis bercabang pendek mengikuti tebas. Proc: arc terarah dari hit ke target valid, tidak flash layar. Mythic treatment: sigil petir tembaga dan jala listrik singkat.

### Water (WA) — Tidal Flow
- **Use:** resource recovery + slow; trigger: direct landed hit.
- **Effect rule:** Stamina recovery langsung % maksimum pemilik (cap max); common slow, elite setengah, boss tidak slow gerak atau timing. Tidak mengurangi cooldown skill.
- **Obtain:** W01 Brine Wisp brine mote. Essence recipe: brine mote + tideglass dust (1 each → 2 essence); first unlocked tier indicated in data.
- **Palette:** teal / biru laut. Idle: tetes air mengorbit core kecil. Swing/cast: sapuan gelombang translucent. Proc: ripple lokal di target dan aliran kecil ke pemilik. Mythic treatment: dua pita air membentuk kompas lingkar lalu hilang.

### Wind (WN) — Tailwind
- **Use:** mobility / disengage; trigger: direct landed hit while grounded.
- **Effect rule:** Buff ke ground run speed pemilik saat tidak sedang action-locked; tidak mempercepat animasi, dash/i-frame, flight speed atau memperpanjang lunge. Cape/sayap cosmetic tidak memberi flight tambahan.
- **Obtain:** W02 thistle fiber; W07 windglass. Essence recipe: thistle fiber + dustglass (1 each → 2 essence); first unlocked tier indicated in data.
- **Palette:** mint / putih gading. Idle: pita angin tipis di ujung senjata. Swing/cast: trail bulu dan stream udara. Proc: pita udara sekitar kaki pemilik. Mythic treatment: halo layar kain transparan singkat pada pemilik.

### Earth (ER) — Stone Ward
- **Use:** mitigasi burst; trigger: direct landed hit.
- **Effect rule:** Barrier pribadi menyerap maksimal % HP maksimum pemilik, satu barrier rune saja; durasi berakhir/pecah. Tidak memberi super armor, kebal mekanik atau immortal.
- **Obtain:** W02 iron scrap; W04 slate scale. Essence recipe: iron scrap + thistle fiber (1 each → 2 essence); first unlocked tier indicated in data.
- **Palette:** cokelat batu / emas. Idle: pecahan mineral kecil di gagang. Swing/cast: jejak serpihan debu berbentuk busur. Proc: tiga pelat batu orbit singkat sebagai cue barrier. Mythic treatment: perisai kristal berbentuk pilar benua, transparan dan kecil.

### Nature (NT) — Renewal
- **Use:** self-sustain; trigger: direct landed hit while HP below max.
- **Effect rule:** Healing total % HP max pemilik selama duration; tick 1s, cap HP max; tidak proc saat full HP. Tidak resurrect/heal allies/summon. Tidak refresh.
- **Obtain:** W03 moss fiber / heartbark. Essence recipe: moss fiber + thorn bristle (1 each → 2 essence); first unlocked tier indicated in data.
- **Palette:** hijau daun / emas lembut. Idle: glyph daun yang tumbuh pada core. Swing/cast: pita daun mengikuti tebasan. Proc: daun berputar mengelilingi pemilik dan indikator heal. Mythic treatment: mekar bunga bintang kecil di kaki, memudar menjadi benih.

### Poison (PS) — Venom
- **Use:** damage berkala lama; trigger: direct landed hit.
- **Effect rule:** Tick tiap 1s % P. Berbeda dari Fire: lebih lambat, durasi panjang, tanpa AoE/slow. Tidak menumpuk, boss resistance.
- **Obtain:** W03 spore pearl. Essence recipe: spore pearl + moss fiber (1 each → 2 essence); first unlocked tier indicated in data.
- **Palette:** hijau lumut / ungu. Idle: embun spora gelap di bilah. Swing/cast: jejak butir spora, bukan awan pekat. Proc: ikon botol/spora dan partikel di sasaran. Mythic treatment: pola kelopak seperti racun fantasi, tidak gore.

### Light (LI) — Radiant Mark
- **Use:** follow-up precision; trigger: direct landed hit.
- **Effect rule:** Tanda pribadi target, bonus % P pada sejumlah hit direct berikutnya dari pemilik (bukan hit pemicu); hilang jika habis/expired. Party tidak mewarisi bonus dan tidak stack lintas pemain.
- **Obtain:** W02 quest cache setelah M07; W05 prism shard. Essence recipe: dustglass + wheat (1 each → 2 essence); first unlocked tier indicated in data.
- **Palette:** putih krem / emas. Idle: ukiran bintang dan halo lembut. Swing/cast: trail cahaya tipis berbentuk kelopak. Proc: mark kompas kecil atas target, pop tiap charge. Mythic treatment: mandala kompas satu lapis singkat; tidak flash layar.

### Shadow (SH) — Echo Strike
- **Use:** delayed single-target burst; trigger: direct landed hit.
- **Effect rule:** Delay kemudian satu damage % P pada target yang masih valid, tanpa teleport/stealth atau hit tambahan lain; batal saat reset, defeated atau keluar encounter.
- **Obtain:** W06 echo dust / fossil resin. Essence recipe: echo dust + fossil resin (1 each → 2 essence); first unlocked tier indicated in data.
- **Palette:** ungu gelap / biru malam. Idle: asap gelap tipis hanya di edge. Swing/cast: trail bayangan yang cepat lenyap. Proc: siluet arc tertunda pada target, cue fade sebelum impact. Mythic treatment: echo kompas retak, satu bayangan geometris singkat.

### Arcane (AR) — Resonance
- **Use:** skill empowerment; trigger: direct landed hit when no pending resonance.
- **Effect rule:** Mengisi satu charge untuk hit direct berikutnya dari skill normal aktif dalam window; bonus % P sekali per cast, ultimate dikecualikan. No automatic cooldown reset; staff/tome bukan satu-satunya yang bisa menggunakannya.
- **Obtain:** W03 spore pearl; W05 skyglass shard. Essence recipe: spore pearl + leaf silk (1 each → 2 essence); first unlocked tier indicated in data.
- **Palette:** magenta / cyan. Idle: glyph geometris melayang kecil. Swing/cast: lintasan sigil dan garis tipis. Proc: ring pada grip saat pendar, burst saat dikonsumsi. Mythic treatment: dua ring kompas prismatik singkat di tangan dan target.

### Void (VD) — Gravity Fold
- **Use:** crowd position + burst; trigger: direct landed hit.
- **Effect rule:** % P per valid target within radius around original target (maxTargets termasuk primary), safe ground pull max studs untuk common ringan saja. Boss/elite tidak pindah; no pull/off-map/through-wall, cue area; tidak menjadi CC chain.
- **Obtain:** W06 Cairn shard; W05 Atlas cog. Essence recipe: Cairn shard + echo quartz (1 each → 2 essence); first unlocked tier indicated in data.
- **Palette:** indigo / tepi putih. Idle: cincin kecil ruang gelap pada core. Swing/cast: trail indigo tipis dengan bintang negatif. Proc: ring gravitasi localized dengan inward motes. Mythic treatment: miniature folded horizon (bukan lubang hitam layar penuh).

## All 72 rune variants and exact draft effects
Format inside effect column is compact configuration, e.g. tickPct=8, secs=3 means 8% of P per second for 3 seconds. For Ice bossPosture=3 means 3% of posture meter, only legal recovery. Use element rule above to interpret each field. No percentage of boss max HP damage.
| ID | Name | Rarity | Element | Cooldown (seconds) | Effect tuning |
| --- | --- | --- | --- | --- | --- |
| RUN-FL-C | Cinder Spark | Common | FL | 11 | tickPct=8; secs=3 |
| RUN-FL-U | Ember Rune | Uncommon | FL | 11 | tickPct=9; secs=3 |
| RUN-FL-R | Flame Sigil | Rare | FL | 10 | tickPct=10; secs=4 |
| RUN-FL-E | Crimson Brand | Epic | FL | 10 | tickPct=11; secs=4 |
| RUN-FL-L | Solar Ember | Legendary | FL | 9 | tickPct=12; secs=5 |
| RUN-FL-M | Ashen Sun | Mythic | FL | 8 | tickPct=14; secs=5 |
| RUN-IC-C | Frost Fleck | Common | IC | 16 | freezeSec=0.6; bossPosture=3 |
| RUN-IC-U | Rime Rune | Uncommon | IC | 15 | freezeSec=0.75; bossPosture=4 |
| RUN-IC-R | Glacier Sigil | Rare | IC | 14 | freezeSec=0.9; bossPosture=5 |
| RUN-IC-E | Winter Crown | Epic | IC | 13 | freezeSec=1.05; bossPosture=6 |
| RUN-IC-L | Polar Heart | Legendary | IC | 12 | freezeSec=1.2; bossPosture=7 |
| RUN-IC-M | Stillwinter | Mythic | IC | 11 | freezeSec=1.35; bossPosture=8 |
| RUN-LT-C | Static Spark | Common | LT | 12 | primaryPct=25; extra=1 |
| RUN-LT-U | Arc Rune | Uncommon | LT | 12 | primaryPct=28; extra=1 |
| RUN-LT-R | Thunder Sigil | Rare | LT | 11 | primaryPct=32; extra=2 |
| RUN-LT-E | Stormbrand | Epic | LT | 10 | primaryPct=36; extra=2 |
| RUN-LT-L | Stormheart | Legendary | LT | 9 | primaryPct=40; extra=3 |
| RUN-LT-M | Skybreak | Mythic | LT | 8 | primaryPct=45; extra=3 |
| RUN-WA-C | Brine Drop | Common | WA | 13 | staminaPct=5; slowPct=10; secs=2 |
| RUN-WA-U | Tide Rune | Uncommon | WA | 13 | staminaPct=6; slowPct=12; secs=2 |
| RUN-WA-R | Current Sigil | Rare | WA | 12 | staminaPct=7; slowPct=14; secs=2.5 |
| RUN-WA-E | Deepwater Crest | Epic | WA | 11 | staminaPct=8; slowPct=16; secs=2.5 |
| RUN-WA-L | Oceanheart | Legendary | WA | 10 | staminaPct=9; slowPct=18; secs=3 |
| RUN-WA-M | Endless Tide | Mythic | WA | 9 | staminaPct=10; slowPct=20; secs=3 |
| RUN-WN-C | Breeze Seed | Common | WN | 15 | speedPct=6; secs=2 |
| RUN-WN-U | Gust Rune | Uncommon | WN | 14 | speedPct=8; secs=2 |
| RUN-WN-R | Zephyr Sigil | Rare | WN | 14 | speedPct=10; secs=2.5 |
| RUN-WN-E | Gale Crest | Epic | WN | 13 | speedPct=12; secs=3 |
| RUN-WN-L | Skyward Breath | Legendary | WN | 12 | speedPct=14; secs=3 |
| RUN-WN-M | Roaming Horizon | Mythic | WN | 11 | speedPct=16; secs=3.5 |
| RUN-ER-C | Grainstone | Common | ER | 18 | shieldPct=4; secs=4 |
| RUN-ER-U | Terra Rune | Uncommon | ER | 17 | shieldPct=5; secs=4 |
| RUN-ER-R | Basalt Sigil | Rare | ER | 16 | shieldPct=6; secs=4.5 |
| RUN-ER-E | Ironroot Crest | Epic | ER | 15 | shieldPct=7; secs=5 |
| RUN-ER-L | Mountain Core | Legendary | ER | 14 | shieldPct=8; secs=5 |
| RUN-ER-M | Worldstone | Mythic | ER | 13 | shieldPct=9; secs=5.5 |
| RUN-NT-C | Seed Rune | Common | NT | 20 | totalHealPct=3; secs=3 |
| RUN-NT-U | Briar Rune | Uncommon | NT | 19 | totalHealPct=4; secs=4 |
| RUN-NT-R | Verdure Sigil | Rare | NT | 18 | totalHealPct=5; secs=5 |
| RUN-NT-E | Heartroot Bloom | Epic | NT | 17 | totalHealPct=6; secs=6 |
| RUN-NT-L | Ancient Seed | Legendary | NT | 16 | totalHealPct=7; secs=7 |
| RUN-NT-M | Evergreen Heart | Mythic | NT | 15 | totalHealPct=8; secs=8 |
| RUN-PS-C | Spore Dust | Common | PS | 16 | tickPct=5; secs=6 |
| RUN-PS-U | Venom Rune | Uncommon | PS | 15 | tickPct=6; secs=6 |
| RUN-PS-R | Nightcap Sigil | Rare | PS | 14 | tickPct=7; secs=7 |
| RUN-PS-E | Bitterbloom | Epic | PS | 13 | tickPct=8; secs=7 |
| RUN-PS-L | Duskfang | Legendary | PS | 12 | tickPct=8; secs=8 |
| RUN-PS-M | Last Spore | Mythic | PS | 11 | tickPct=9; secs=8 |
| RUN-LI-C | Lantern Gleam | Common | LI | 15 | bonusPct=8; charges=2; secs=4 |
| RUN-LI-U | Dawn Rune | Uncommon | LI | 14 | bonusPct=9; charges=2; secs=4 |
| RUN-LI-R | Radiant Sigil | Rare | LI | 13 | bonusPct=10; charges=3; secs=5 |
| RUN-LI-E | Suncrest | Epic | LI | 12 | bonusPct=11; charges=3; secs=5 |
| RUN-LI-L | Auric Star | Legendary | LI | 11 | bonusPct=12; charges=3; secs=6 |
| RUN-LI-M | First Light | Mythic | LI | 10 | bonusPct=14; charges=3; secs=6 |
| RUN-SH-C | Dusk Fleck | Common | SH | 13 | damagePct=26; delaySec=0.9 |
| RUN-SH-U | Shade Rune | Uncommon | SH | 12 | damagePct=30; delaySec=0.9 |
| RUN-SH-R | Moonless Sigil | Rare | SH | 12 | damagePct=35; delaySec=0.85 |
| RUN-SH-E | Echo Brand | Epic | SH | 11 | damagePct=40; delaySec=0.8 |
| RUN-SH-L | Night Meridian | Legendary | SH | 10 | damagePct=45; delaySec=0.75 |
| RUN-SH-M | Last Dusk | Mythic | SH | 9 | damagePct=50; delaySec=0.7 |
| RUN-AR-C | Glyph Seed | Common | AR | 15 | damagePct=20; windowSec=4 |
| RUN-AR-U | Mana Rune | Uncommon | AR | 14 | damagePct=24; windowSec=4 |
| RUN-AR-R | Resonant Sigil | Rare | AR | 13 | damagePct=28; windowSec=5 |
| RUN-AR-E | Prism Script | Epic | AR | 12 | damagePct=32; windowSec=5 |
| RUN-AR-L | Arcane Nexus | Legendary | AR | 11 | damagePct=36; windowSec=6 |
| RUN-AR-M | True Compass | Mythic | AR | 10 | damagePct=42; windowSec=6 |
| RUN-VD-C | Null Grain | Common | VD | 18 | damagePct=20; radius=4; pull=1; maxTargets=2 |
| RUN-VD-U | Gravity Rune | Uncommon | VD | 17 | damagePct=23; radius=4; pull=1.25; maxTargets=2 |
| RUN-VD-R | Void Sigil | Rare | VD | 16 | damagePct=26; radius=4.5; pull=1.5; maxTargets=3 |
| RUN-VD-E | Hollow Fold | Epic | VD | 15 | damagePct=29; radius=5; pull=1.75; maxTargets=3 |
| RUN-VD-L | Eventide Core | Legendary | VD | 14 | damagePct=32; radius=5.5; pull=2; maxTargets=4 |
| RUN-VD-M | Beyond Horizon | Mythic | VD | 13 | damagePct=36; radius=6; pull=2.25; maxTargets=4 |

## VFX rarity ladder
| Rarity | UI color | Visual treatment |
| --- | --- | --- |
| Common | #B9C1C7 | gores glyph tipis; satu trail pendek; proc satu burst |
| Uncommon | #68C58A | glyph utuh; trail berlapis ringan; proc dua aksen |
| Rare | #5CAAF4 | core berdenyut; trail jelas; proc cincin kecil |
| Epic | #AD76DC | filamen mengorbit; bentuk tebasan tambahan; proc bentuk elemen |
| Legendary | #F5C45C | ukiran animated; aura berlapis; proc sigil singkat |
| Mythic | #E981BD | core prism hidup; trail khas; proc motif puncak singkat tanpa menutup telegraph |

Rune VFX uses element template × rarity layers × weapon adapter. Budget target (not verified device limit): C/U 1 trail/emitter + one proc burst; R/E up to 2 active trails and 1 brief sigil; L/M up to 2 trails + 1 aura + short localized proc, one optional cosmetic accent only if frame time permits. Mythic luxurious by shape, gradients, timing, layered detail instead of huge particles.

| Weapon media | Adapter |
|---|---|
| Blade/axe-like families, spear, scythe | edge attachment trail; heavy arc at contact |
| Shield | edge glow on equipped sword, shield rim accent on block; no duplicated proc |
| Daggers/gauntlets | two mirrored visuals under one rune instance/cooldown |
| Chain blade | trace along scripted tether, not true physics links |
| Warhammer | impact burst at validated contact, not extra hitbox |
| Bow | rune cue on string/tip, projectile trail and hit burst |
| Staff/Tome | crystal/page glyph, colored bolt/sigil; same rules |

**Example:** Fire Common weapon glows ember with short orange slash trail; Mythic Ashen Sun uses layered sun glyph, living ember filaments and distinctive localized impact. Both show Burn indicator. Ice Mythic never hides a boss silhouette under ice; boss chill is cosmetic and capped posture effect.

## Build examples
- Greatsword + Earth (barrier lets recover, not infinite armor); Dual Daggers + Ice (short freeze, shared cooldown means no multi-hit lock); Bow + Lightning (chain for groups, no multi-proc per volley); Staff + Light (precision follow-up); Gauntlets + Water (stamina); Longblade + Shadow (delayed hit); Sigil Tome + Void (controlled common spacing). No rune is required to clear D01 or final boss.
- Example **P=100 Common weapon + Fire C** = 8 damage units/tick × 3 pre-resistance, cooldown 11s, target's defense and immunity determine actual damage. Mythic Fire on P=250 = 35 pre-resistance/tick × 5, cooldown 8s; boss 70% multiplier then defense. Values are draft, test real DPS and timing.
- Rune upgrade gate: C once element unlocked, U after M04, R after M07, E after M10, L after M20, M after M16. Family availability may be later, e.g. Shadow and Void after M13/W06 entry.

Data: [runes.json](data/runes.json), [rarities.json](data/rarities.json), [equipment.json](data/equipment.json). 
