# Weapon Catalog — 12 identitas, tanpa rarity
[Kembali](README.md) | [Rune](RUNE_SYSTEM.md) | [Grimoire](GRIMOIRE.md)

Semua weapon set sama-sama P=100; tidak ada Common Sword, Mythic Sword, weapon tier, levelling upgrade, atau model elemen. Pemain bisa memilih tipe berdasar cara bermain. Setiap weapon tetap satu model neutral + attachment, satu rig gerak (idle/walk/run/jump/dodge/parry bila cocok, wield/stow, chain, heavy, skill, finisher), satu konfigurasi attack timing dan satu socket. Sword & Shield dan dual/paired weapons adalah satu set, bukan dua socket. Bow tetap ranged fisik, Grimoire satu-satunya magic. Semua bisa pakai rune atau tanpa rune; no mandatory rune/class check boss.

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
| WP-GF | Gauntlets — Iron Rhythm | pressure jarak sangat dekat; sulit mengejar target jauh, posture per hit kecil | 4 | 104.0 |
| WP-CH | Chain Blade — Tetherfang | kontrol jarak menengah, sapuan fleksibel; butuh retract dan posisi | 10 | 94.8 |
| WP-SC | War Scythe — Harvest Arc | area sweep dan crowd; lambat dan sebagian damage tersebar antar target | 10 | 91.7 |
| WP-BW | Bow — Trailbow | ranged fisik dan precision charge; perlu aim, line of sight, lemah saat dijepit | 35 | 91.1 |
| WP-TM | Grimoire (Tome) — Atlas Primer | fleksibel (serang, kontrol, proteksi); cast interruption, Focus, jangkauan dan slot terbatas | 22 | 96.2 |

*Raw chain adalah total coefficient ×100 dibagi durasi nominal chain bila semua hit mengenai dummy tanpa armor. Rentang awal 91.1–104.0 P/s (bow/ranged dan crowd coverage mendapatkan kompensasi reach/target; gauntlet membutuhkan uptime jarak dekat). **Bukan DPS nyata atau bukti seimbang**. Measure startup/recovery, hit confirm, stamina, miss rate, tangible punish, projectile travel, boss moving, guard/posture, skill burst, AoE serta effective uptime. Target single-target mixed rotation 90–110% median dalam kondisi uji seragam, setiap keluarga punya paling sedikit satu kekuatan dan kelemahan nyata. Uji boss fast, slow armor, mobile/ranged, swarm, 3 menit resource/skills, pemain berbeda, keyboard/mobile. Tidak ada senjata wajib atau kategori superior. Adjust coefficient/lag/resource dulu, bukan menambah rarity. Jika ada scaling level karakter global nanti, apply P yang sama ke semua weapons dan rune snapshot; saat ini P tetap 100.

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

### Gauntlets (GF) — Iron Rhythm
- Model/stance: sepasang gauntlet baja dengan pelindung jari; sarung tangan mekanis/arcane kiri-kanan.
- Role: pressure jarak sangat dekat; sulit mengejar target jauh, posture per hit kecil.
- Light combo: jab (0.32P) → cross (0.35P) → elbow (0.38P) → palm (0.43P) → step kick (0.6P). Durasi total 2s.
- Heavy: Knuckle Drive; palm strike, posture tinggi pada target dekat (1.1P); guard/defense: timed parry tangan; guard sempit.
- Signature: Rhythm: dua chain berbeda membuka skill follow-up; tidak hitstun loop.
- Skill 1/2/3: Pulse Palm — dorongan pendek; Pivot Strike — putar langkah dan elbow counter; Ground Pulse — pukulan tanah kecil, tidak mengangkat boss.
- Ultimate: Unbound Rhythm — rangkaian pukulan original dengan finisher palm burst.
- Counter: jangkauan terpendek; musuh keep-away dan hazard.
- Blueprint: W04 setelah M10; training blueprint via guild after region gate; no loot rarity; free first trial then craft.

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
- Weapon skin/model tambahan bukan scope v0.6. Hadiah blueprint boss lama tetap bernama sama, dialihkan ke title/motif kosmetik non-weapon, material atau akses crafting/training, bukan weapon asset baru. Tidak perlu membuat pedang Legendary/Mythic. Weapon definition ID tidak berubah berdasarkan rune atau region.
- Basic combat, skills, ultimate damage/collision/timing sama untuk WP-SW tanpa rune dan WP-SW dengan Fire, Ice, Holy dan sebagainya. Hanya efek rune setelah direct hit sah yang berbeda; aura visual mengikuti anchor weapon. Tidak ada varian skill per element (Grimoire spell library dipilih independen).

Kontrol awal M1 light, heavy, dodge, dash, parry/guard, 3 skill dan ultimate; binding aktual mengikuti controller proyek. Same UI across families; mobile/touch fallback. Animasi dibuat original; prinsip fighting-game spacing/momentum dari Shadow Fight dan diferensiasi weapon class Monster Hunter.
