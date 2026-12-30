# Weapon Catalog — 13 identitas, tanpa rarity
[Kembali](README.md) | [Rune](RUNE_SYSTEM.md) | [Grimoire](GRIMOIRE.md)

Semua weapon set sama-sama P=100; tidak ada Common Sword, Mythic Sword, weapon tier, levelling upgrade, atau model elemen. Pemain bisa memilih tipe berdasar cara bermain. Setiap weapon tetap satu model neutral + attachment, satu rig gerak (idle/walk/sprint/jump/dodge/parry bila cocok, wield/stow, chain, heavy, skill, finisher), satu konfigurasi attack timing dan satu socket. Sword & Shield dan dual/paired weapons adalah satu set, bukan dua socket. Bow tetap ranged fisik, Grimoire satu-satunya magic. Semua bisa pakai rune atau tanpa rune; no mandatory rune/class check boss.

## Perbandingan
| ID | Senjata / nama dasar | Kelebihan & kelemahan | Reach (studs) | Raw chain P/s* |
|---|---|---|---:|---:|
| WP-SW | Sword — Wayfarer's Sword | serbaguna, cepat belajar; bagus duel jarak dekat; tidak paling unggul pada aspek tunggal | 6 | 99.6 |
| WP-SS | Sword & Shield — Harbor Guard | guard stabil, counter dan keselamatan; lebih lambat dari Sword, pendek, flanking/serangan unblockable | 6 | 97.9 |
| WP-GS | Greatsword — Waybreaker | burst dan posture besar; startup/recovery panjang, miss berisiko | 9 | 96.9 |
| WP-DB | Dual Daggers — Twin Needles | hit and run, gerak cepat; pendek, posture rendah, tiap strike kecil | 4.5 | 99.5 |
| WP-KT | Katana — Stillwater | timing presisi, parry dan draw; kesalahan timing memberi celah | 7.5 | 103.7 |
| WP-SP | Spear — Roadwatch Spear | jangkauan dan kontrol garis; lemah jika musuh sangat dekat atau menyamping | 11 | 98.2 |
| WP-WH | Warhammer — Stonebell | stagger dan guard break; lambat, lock recovery panjang | 7 | 91.8 |
| WP-FI | Fist — Waywind Gloves | full-body martial arts, footwork lincah, jab/kick; sangat pendek dan rentan crowd/heavy armor | 4.5 | 99.5 |
| WP-CH | Chain Blade — Tetherfang | kontrol jarak menengah, sapuan fleksibel; butuh retract dan posisi | 10 | 94.8 |
| WP-SC | War Scythe — Harvest Arc | area sweep dan crowd; lambat dan sebagian damage tersebar antar target | 10 | 91.7 |
| WP-BW | Bow — Trailbow | ranged fisik dan precision charge; perlu aim, line of sight, lemah saat dijepit | 35 | 91.1 |
| WP-RV | Revolver — Copper Meridian | tembakan presisi jarak menengah, strafing, tempo reload; rentan saat reload, crowd dan target jauh | 24 | 93.3* |
| WP-TM | Grimoire (Tome) — Atlas Primer | fleksibel (serang, kontrol, proteksi); cast interruption, Focus, jangkauan dan slot terbatas | 22 | 96.2 |

*Raw chain adalah total coefficient ×100 dibagi durasi nominal chain bila semua hit mengenai dummy tanpa armor. Rentang awal 91.1–103.7 P/s (bow/ranged dan crowd coverage mendapatkan kompensasi reach/target; Fist membutuhkan uptime jarak dekat; angka Revolver termasuk reload setelah dua rangkaian: 5.6P ×100 / 6 detik = 93.3 P/s, bukan 133.3 burst sebelum reload). **Bukan DPS nyata atau bukti seimbang**. Measure startup/recovery, hit confirm, stamina, miss rate, tangible punish, projectile travel, boss moving, guard/posture, skill burst, AoE serta effective uptime. Target single-target mixed rotation 90–110% median dalam kondisi uji seragam, setiap keluarga punya paling sedikit satu kekuatan dan kelemahan nyata. Uji boss fast, slow armor, mobile/ranged, swarm, 3 menit resource/skills, pemain berbeda, keyboard/mobile. Tidak ada senjata wajib atau kategori superior. Adjust coefficient/lag/resource dulu, bukan menambah rarity. Jika ada scaling level karakter global nanti, apply P yang sama ke semua weapons dan rune snapshot; saat ini P tetap 100.

## Moveset tiap senjata
### Sword (SW) — Wayfarer's Sword
- Model/stance: bilah baja sederhana, pegangan kulit; tangan bebas; pedang satu tangan, tangan bebas.
- Role: serbaguna, cepat belajar; bagus duel jarak dekat; tidak paling unggul pada aspek tunggal.
- Light combo: diagonal cut (0.55P) → return cut (0.55P) → short thrust (0.64P) → horizontal finisher (0.75P). Durasi total 2.5s.
- Heavy: Forward Cleave; charge ringan, tebas satu arah (1.25P); guard/defense: weapon parry dan block lemah; dodge.
- Signature: Flow: satu langkah directional setelah finisher yang sukses; tidak menambah i-frame atau free attack.
- Skill 1/2/3: Cross Step — lunge pendek dan cut; Rising Edge — tebas naik dengan posture sedang; Measured Guard — stance pendek mempersiapkan counter jika valid block/parry.
- Ultimate: Path of Steel — rangkaian tebas cepat berakhir thrust; telegraph/recovery.
- Counter: tidak punya shield stability, burst/range tidak sebesar heavy/ranged.
- Blueprint: W01 setelah M01; M01 free Guild choice; other starter unlock free via workshop.

### Sword & Shield (SS) — Harbor Guard
- Model/stance: bilah baja + shield kayu teal; pedang satu tangan + shield terpisah di lengan kiri.
- Role: guard stabil, counter dan keselamatan; lebih lambat dari Sword, pendek, flanking/serangan unblockable.
- Light combo: cut miring (0.55P) → shield jab (0.45P) → tebas balik (0.6P) → thrust penutup (0.75P). Durasi total 2.4s.
- Heavy: Shield Press; shove pendek lalu thrust; posture tinggi (1.15P); guard/defense: Full block + parry; stamina guard.
- Signature: Resolve: perfect parry memberi 1 charge untuk counter; maksimum 2, habis 6s.
- Skill 1/2/3: Harbor Riposte — counter saat guard/parry sukses; tanpa auto-aim; Breakwater Bash — shield rush pendek, putus guard; Circle Guard — stance pertahanan singkat, hanya frontal.
- Ultimate: Lantern Vow — dua tebasan protektif lalu tusukan cahaya; target bisa keluar dari jangkauan.
- Counter: musuh flanking, heavy unblockable; dodge tetap perlu.
- Blueprint: W02 setelah M04; training blueprint via guild after region gate; no loot rarity; free first trial then craft.

### Greatsword (GS) — Waybreaker
- Model/stance: greatsword lebar dua tangan, baja matte; bilah lebar dua tangan, IK tangan sekunder.
- Role: burst dan posture besar; startup/recovery panjang, miss berisiko.
- Light combo: ayun mendatar (0.9P) → angkat bilah dari bawah (1P) → overhead cleave (1.25P). Durasi total 3.25s.
- Heavy: Charged Cleave; wind-up panjang; recovery nyata, tidak auto-parry (1.8P); guard/defense: Brace block terbatas; tidak ada parry presisi.
- Signature: Weight: heavy charge meningkatkan posture damage saja sampai batas; gagal charge membuka pemain.
- Skill 1/2/3: Stonefall — overhead slam berbentuk garis; Rising Mantle — uppercut lebar; launch hanya common ringan; Horizon Part — tebas lebar dengan step tetap.
- Ultimate: Mountain's Answer — charge tertelegraph lalu satu impact berbentuk kipas, recovery panjang.
- Counter: ranged/kiting; heavy misses costly.
- Blueprint: W03 setelah M07; training blueprint via guild after region gate; no loot rarity; free first trial then craft.

### Dual Daggers (DB) — Twin Needles
- Model/stance: dua dagger ramping sepasang; dua dagger, attachment tangan terpisah.
- Role: hit and run, gerak cepat; pendek, posture rendah, tiap strike kecil.
- Light combo: jab kanan (0.34P) → cut kiri (0.34P) → cross cut (0.4P) → pivot stab (0.44P) → twin withdraw (0.62P). Durasi total 2.15s.
- Heavy: Twin Pierce; kedua bilah masuk satu strike registry (0.95P); guard/defense: dodge/deflect singkat; tidak block kontinu.
- Signature: Tempo: setiap 3 strike valid tanpa miss memberi langkah lincah berikutnya, tidak tambah proc rate.
- Skill 1/2/3: Slipcut — sidestep lalu cut pada target dalam jangkauan; Twin Pin — dua stab cepat, interrupt ringan; Backdraft — retreat slash, tanpa teleport lewat tembok.
- Ultimate: Silver Wake — empat sapuan cepat dengan arah terkunci tiap bagian, last hit recovery.
- Counter: musuh armor/area besar; stamina cepat habis jika spam.
- Blueprint: W02 setelah M04; training blueprint via guild after region gate; no loot rarity; free first trial then craft.

### Katana (KT) — Stillwater
- Model/stance: bilah lengkung satu sisi, sarung gelap; katana satu tangan dengan sarung di pinggang; tangan kedua saat tebasan berat.
- Role: timing presisi, parry dan draw; kesalahan timing memberi celah.
- Light combo: quick draw cut (0.62P) → diagonal return (0.62P) → step slash (0.66P) → two-hand finishing cut (0.9P). Durasi total 2.7s.
- Heavy: Stillwater Draw; telegraph stance singkat lalu satu tebasan fokus (1.4P); guard/defense: timed parry; low guard stability.
- Signature: Focus: timing chain atau perfect parry memberi 1 stack, max 3; heavy menghabiskan stack untuk posture, bukan proc.
- Skill 1/2/3: Sheath Step — langkah pendek menghindari arah depan, tidak auto-i-frame; Silent Arc — tebas silang presisi; satu direct strike; Return Stroke — counter setelah perfect parry; time window terbatas.
- Ultimate: Silver Horizon — dua tebasan terarah dengan recovery jelas.
- Counter: miss pada draw membuat recovery; lemah melawan kelompok dari belakang.
- Blueprint: W03 setelah M07; training blueprint via guild after region gate; no loot rarity; free first trial then craft.

### Spear (SP) — Roadwatch Spear
- Model/stance: tangkai panjang, mata tombak ganda kecil; tombak panjang dua tangan.
- Role: jangkauan dan kontrol garis; lemah jika musuh sangat dekat atau menyamping.
- Light combo: jab (0.65P) → thrust panjang (0.75P) → butt-end strike (0.5P) → sweep pendek (0.9P). Durasi total 2.85s.
- Heavy: Braced Thrust; satu jalur sempit, bukan hitbox penuh (1.45P); guard/defense: brace/deflect frontal pendek.
- Signature: Tip zone: kena bagian ujung dalam jangkauan ideal memberi posture bonus 15%, bukan damage wajib.
- Skill 1/2/3: Pinepoint — thrust tepat dalam lane; Anchor Sweep — sweep untuk menciptakan jarak; Hold the Line — brace lalu counter hanya jika enemy mendekat.
- Ultimate: Compass Lance — tiga thrust berurutan pada garis yang dibaca, terakhir sweep.
- Counter: lawan sangat dekat dari samping, recovery setelah thrust panjang.
- Blueprint: W02 setelah M04; training blueprint via guild after region gate; no loot rarity; free first trial then craft.

### Warhammer (WH) — Stonebell
- Model/stance: kepala palu batu-baja, grip dua tangan; palu dua tangan kepala modular.
- Role: stagger dan guard break; lambat, lock recovery panjang.
- Light combo: side swing (0.9P) → pummel (0.7P) → overhead smash (1.2P). Durasi total 3.05s.
- Heavy: Foundation Crush; marker tanah dan impact singkat (1.75P); guard/defense: brace frontal, tanpa parry cepat.
- Signature: Impact: heavy dan finisher punya posture coefficient tinggi; tidak menambah hard CC tanpa batas.
- Skill 1/2/3: Anvil Drop — slam lingkaran kecil; Rivet Drive — dorong kepala palu ke guard; Fault Step — step pound yang menandai tanah.
- Ultimate: Resonant Anvil — dua dentuman terpisah di area, tiap cue jelas.
- Counter: mobilitas minim, musuh bergerak cepat.
- Blueprint: W04 setelah M10; training blueprint via guild after region gate; no loot rarity; free first trial then craft.

### Fist (Light Gloves) (FI) — Waywind Gloves
- Model/stance: sarung tangan ringan fingerless kain arang, balut pergelangan krem dan jahitan kompas teal; tangan kosong jika cosmetic hide dijalankan, hitbox tetap sama; sepasang glove kain/kulit fingerless, simbol rune netral di pergelangan; optional hide mesh tetap equip WP-FI; hands/feet visual anchors.
- Role: Agile hand-to-hand duelist; punches, kicks, footwork, hit-and-run.
- Light combo: quick lead punch (0.32P) → return punch (0.35P) → stepping kick (0.44P) → turning palm strike (0.43P) → sweeping kick finisher (0.65P). Durasi total 2.2s.
- Heavy: Crescent Heel; wind-up terlihat lalu tendangan berat; recovery tidak bisa dihapus (1.12P); guard/defense: timed forearm deflect/parry jika window sah; weak block, global dodge; no permanent i-frames.
- Signature: Footwork: perfect dodge atau chain finisher valid memberi 1 Flow token max 1 selama 4s. Gunakan untuk directional recovery step pendek setelah langkah yang diizinkan, tidak memberi i-frame/damage/cancel active strike, cooldown 6s; no teleport/no stacking.
- Skill 1/2/3: Swift Crossing — langkah menyamping legal dengan pukulan tunggal; tetap punya startup/recovery; Crescent Rush — dua contact asli (palm dan kick), satu rune proc maksimal per cast; Quiet Reversal — setelah perfect parry valid, satu tendangan counter ke target yang masih dalam reach; miss/expiry tidak auto-hit.
- Ultimate: Four Winds Form — rangkaian singkat hand-foot original dengan finisher spinning kick dan impact ring lokal; target boleh keluar, bukan grab/cutscene lock; no rune proc.
- Counter: range pendek, armor berat dan crowd flanking; tidak bisa mengunci lawan dengan hitstun; gunakan spacing, dodge, punish.
- Blueprint: W02 setelah M04; training blueprint via guild after region gate; no loot rarity; free first trial then craft.
- Rarity: tidak ada; base P=100, 1 rune socket.

**Motion / rune:** locomotion gesit dengan stance tangan terbuka, sidestep, light punches, stepping kick, sweep, recoil dan reset ke stance. VFX idle dari wrist anchors; saat serang, gunakan role contact aktual (RightHand/LeftHand/RightFoot/LeftFoot). Semua bagian tubuh adalah 1 weapon set, 1 direct hit per strike per target, 1 rune proc per aksi/cast. Glove boleh disembunyikan untuk tampilan tangan kosong, tapi slot dan timing tetap WP-FI. Unequip semua weapon tidak memberikan moveset gratis. Jangan membuat model glove per rune, jangan membuat Fist + Gauntlets sebagai jenis terpisah. **WP-GF retired**, map ke WP-FI jika ada test save.

### Chain Blade (CH) — Tetherfang
- Model/stance: bilah kecil dan rantai artikulasi terkontrol; bilah sabit pendek dengan rantai energi visual segment; tidak fisika tiap link.
- Role: kontrol jarak menengah, sapuan fleksibel; butuh retract dan posisi.
- Light combo: lempar arc (0.65P) → tarik bilah (0.55P) → sweep rendah (0.7P) → putar balik (0.85P). Durasi total 2.9s.
- Heavy: Extended Sweep; arc luas, recovery setelah tarik (1.35P); guard/defense: deflect ringan, dodge utama.
- Signature: Tension: posisi bilah extended/retracted mengubah move legal; tarik kembali sebelum heavy kedua.
- Skill 1/2/3: Tether Arc — lempar bilah dalam arc terukur; Reel Step — tarik bilah dan step ke arah aman; tanpa pull boss; Ring Sweep — coverage crowd, recovery panjang.
- Ultimate: Orbit Break — dua putaran bilah terarah lalu retract; tidak continuous hit.
- Counter: lawan close pressure dan dinding; line-of-sight wajib.
- Blueprint: W06 setelah M13; training blueprint via guild after region gate; no loot rarity; free first trial then craft.

### War Scythe (SC) — Harvest Arc
- Model/stance: sabit perang, tangkai kayu-baja; gagang dua tangan dan bilah sabit besar off-axis.
- Role: area sweep dan crowd; lambat dan sebagian damage tersebar antar target.
- Light combo: wide sweep (0.85P) → reverse hook (0.8P) → vertical reap (1.1P). Durasi total 3s.
- Heavy: Crescent Reap; sapuan lebar, wind-up terbaca (1.5P); guard/defense: dodge; deflect shaft terbatas.
- Signature: Arc coverage: jumlah target per swing dibatasi 4; bonus posture bila edge kena, tidak mendobel damage.
- Skill 1/2/3: Crescent Pull — hook kecil common di tanah, boss hanya damage ringan; Gathering Arc — sapuan setengah lingkaran; Waning Step — backstep reap.
- Ultimate: Full Moon Crossing — dua crescent saling silang lalu penutup satu hit.
- Counter: recovery lama, target tunggal cepat.
- Blueprint: W06 setelah M13; training blueprint via guild after region gate; no loot rarity; free first trial then craft.

### Bow (BW) — Trailbow
- Model/stance: busur lengkung kayu, quiver; busur dan quiver kosmetik, projectile visual sendiri.
- Role: ranged fisik dan precision charge; perlu aim, line of sight, lemah saat dijepit.
- Light combo: quick shot (0.7P) → aimed shot (0.75P) → draw shot (1.1P). Durasi total 2.8s.
- Heavy: Full Draw; charge, projectile server sweeps (1.55P); guard/defense: tidak parry; dodge/mobile re-position.
- Signature: Draw: hold membuka penetrasi posture (bukan melewati tembok); release awal legal tapi damage lebih rendah.
- Skill 1/2/3: Piercing Line — charged arrow, max 2 target sejajar jika valid; Scatter Flight — fan 3 arrows tetapi hit registry target per cast; Trail Step — short evade lalu quick shot.
- Ultimate: Northstar Volley — marked volley pada radius kecil; ring telegraph; capped strikes.
- Counter: enemy gap closer, LOS, charge recovery.
- Blueprint: W03 setelah M07; training blueprint via guild after region gate; no loot rarity; free first trial then craft.

### Revolver (RV) — Copper Meridian
- Model/stance: pistol revolver fantasi, profil kompak kuningan matte dengan garis kompas, grip kayu gelap; mekanisme fiksi dan rune neutral; satu pistol revolver fantasi mekanis original, kuningan matte, pegangan gelap dan ornamen kompas Ironpeak; fictional charge cells, bukan replika firearm nyata.
- Role: Physical mid-range skirmisher; shoot, strafe, reload and precise punish.
- Light combo: quick shot (0.85P) → paced shot (0.85P) → focused finisher shot (1.1P). Durasi total 2.1s.
- Heavy: Measured Shot; charge satu tembakan ber-posture sedang dan recovery jelas (1.35P); guard/defense: dodge dan spacing; no block/parry requirement, no automatic ranged parry.
- Signature: Six charged shots max (fictional gameplay resource). Setiap direct basic/heavy menghabiskan 1. Manual reload 1.8s, tidak auto refill saat swap; commit setelah recovery. Reload interrupted by valid dodge/hit keeps previous ammo, no partial duplicate. No real-world ammo crafting or paid ammo. 2 chains × 2.1s + reload 1.8s = 6s total..
- Skill 1/2/3: Copper Step — satu charged shot setelah langkah pendek legal, tetap bisa miss; cost 1; Split Chime — dua direct shot berurutan dengan recovery, cost 2, max 1 rune proc seluruh cast; Anchor Shot — satu focused shot untuk posture pada recovery lawan; cost 1, no boss stun guarantee.
- Ultimate: Last Meridian — two bounded cinematic shots with telegraph and recovery, cost 2 charges + normal ultimate gauge, no rune proc and no dodge-lock on target.
- Counter: reload openings, shorter range than Bow, direct hit line-of-sight, no wall penetration, short target pressure and crowd.
- Blueprint: W04 setelah M10; Ironpeak guild training blueprint after region gate; no loot rarity; free trial then craft.
- Rarity: tidak ada; base P=100, 1 rune socket.

**Distinction from Bow:** Bow = longer reach (35 studs), charge/aim precision, no reload magazine; Revolver = 24 studs, rapid punctuated shots, deliberate reload gap. Shared stamina for movement; Charge is separate, Water rune restores eligible stamina only, never ammo. Three skills use 1/2/1 charge, ultimate 2 charges + gauge; no free shot on empty, rejected action not consume extra charge. Server-authoritative charge count, aim angle/range/LOS/collision, no shooting through walls, no ranged auto-parry, no point-blank free stagger; no real-world ammunition mechanics. Reload only when legal, cannot refill with swap/re-equip, no ammo item grind. Firing VFX muzzle and projectile/tracer, same common rune hit resolver.

### Grimoire (Tome) (TM) — Atlas Primer
- Model/stance: buku bersampul teal terbuka, halaman parchment; grimoire terbuka melayang dekat tangan kiri; tangan kanan menggambar sigil; halaman, tanpa staff.
- Role: fleksibel (serang, kontrol, proteksi); cast interruption, Focus, jangkauan dan slot terbatas.
- Light combo: short glyph bolt (0.65P) → wide glyph flick (0.7P) → concentrated glyph bolt (1.15P). Durasi total 2.6s.
- Heavy: Focused Inscription; charge bolt tunggal, interruption risk (1.35P); guard/defense: dodge + selected ward; no physical parry; boss punish windows remain reachable.
- Signature: Ink/Focus 100 shared; 3 slotted spells + 1 ultimate; regen 10/s setelah 1.2s tanpa cast berbayar; max 2 active marks, no stacked library or extra rune proc.
- Skill 1/2/3: Ink Lance — direct precision bolt; Seal Burst — target-ground AoE telegraph; Script Ward — short personal barrier, no invulnerability.
- Ultimate: Atlas Unfolded — bounded sequence of ground sigils, same timing with all runes.
- Counter: close pressure, interrupted cast, line of sight, resource exhaustion; no auto aim through geometry.
- Blueprint: W01 setelah M01; M01 free Guild choice; other starter unlock free via workshop.


## Progression dan equipment
- M01 player memilih Sword/Grimoire; kedua starter tersedia gratis lewat Guild untuk mencoba. Keluarga lain via tutorial blueprint ketika region terbuka; satu recipe dasar dapat memakai material W01 murah, tidak bergantung pada boss RNG. Unlock bukan lebih kuat, hanya konten baru/moveset.
- Armor, accessories, skill practice, rune discovery dan story memberi progression; peningkatan mastery bukan damage tier. Skill 1/2/3 dan pertahanan utama tidak digembok oleh grind; alternatif Tome spell unlock lewat latihan/story.
- Weapon skin/model tambahan bukan scope aktif. Hadiah blueprint boss lama tetap bernama sama, dialihkan ke title/motif kosmetik non-weapon, material atau akses crafting/training, bukan weapon asset baru. Tidak perlu membuat pedang Legendary/Mythic. Weapon definition ID tidak berubah berdasarkan rune atau region.
- Basic combat, skills, ultimate damage/collision/timing sama untuk WP-SW tanpa rune dan WP-SW dengan Fire, Ice, Holy dan sebagainya. Hanya efek rune setelah direct hit sah yang berbeda; aura visual mengikuti anchor weapon. Tidak ada varian skill per element (Grimoire spell library dipilih independen).

Kontrol awal M1 light, heavy, dodge, dash, parry/guard, 3 skill dan ultimate; binding aktual mengikuti controller proyek. Same UI across families; mobile/touch fallback. Animasi dibuat original; prinsip fighting-game spacing/momentum dari Shadow Fight dan diferensiasi weapon class Monster Hunter.

## Referensi penambahan Fist dan Revolver (original, bukan salinan)
- [Elden Ring: Shadow of the Erdtree hands-on — PlayStation Blog](https://blog.playstation.com/2024/06/04/elden-ring-shadow-of-the-erdtree-hands-on-report/): hand-to-hand sebagai weapon class dengan pukulan dan tendangan.
- [Nioh 2: Darkness in the Capital — Team Ninja/PlayStation Blog](https://blog.playstation.com/?p=342281): Fists sebagai gameplay berbeda dalam action RPG.
- [Sifu — Steam](https://store.steampowered.com/app/2138710/Sifu/): kelincahan, defense timing, spacing dan combo.
- [Bloodborne combat details — PlayStation Blog](https://blog.playstation.com/?p=137340) dan [Remnant II — Steam](https://store.steampowered.com/app/1282100/REMNANT_II/): konsep ranged firearms di dunia action RPG fantasi dan melee/ranged punya trade-off. Copper Meridian bukan salinan pistol atau sistem firearm game tersebut.
