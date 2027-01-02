# Control Map — keyboard & mouse

[Combat index](README.md) · [Combat spec](COMBAT_SPEC.md) · [Control data](../../data/combat/input_bindings.json) · [Player UI](../systems/PLAYER_UI_AND_SAVE.md)

[Silverfang R6](SILVERFANG.md) menjadi acuan lokal. JSON memisahkan aksi prototipe dan rencana. F untuk parry, Q untuk lock-on dan R untuk ultimate masih rancangan. Jangan menyalakan otomatis tombol yang belum didukung.

## 1. Locomotion dan camera

| Action ID | Tombol PC | Cara kerja |
|---|---|---|
| Move | W A S D | Tahan untuk bergerak kontinu relatif terhadap kamera; tanpa tap berulang. Default walk (12 studs/s). |
| CameraLook | Mouse | Third-person; arah kamera/aim mengikuti input mouse. |
| Sprint | Left Ctrl (tahan) + WASD | Sprint saat diizinkan pengendali (27 studs/s); kembali ke walk saat dilepas. |
| Jump | Space | Lompat saat grounded/legal; landing cue; tidak memberi i-frame otomatis. |
| Dash | Left Shift | Tap sekali untuk perpindahan cepat; arah WASD, atau maju relatif arah karakter jika netral. Mobilitas, **bukan i-frame**. |
| CombatCameraToggle | V | Toggle SmoothShiftLock. Pertahankan orientasi gameplay saat kamera skill aktif. |
| LockOn | Q | Toggle target lock untuk target valid; tetap bisa bertarung tanpa lock-on. |

Dash punya ActionId, animasi, state, cooldown/cancel gate sendiri; gunakan untuk keluar dari hitbox melalui perpindahan posisi, bukan kebal damage. Dash tidak boleh melewati dinding, ledge, zone gate, atau recovery yang belum legal. Tidak ada aksi roll/evade terpisah. Speed/resource/frames masih tuning, jangan menjadikan draft sebagai balance final. Grounded locomotion hanya Walk dan Sprint (plus Idle bila tidak bergerak); tidak ada mode run normal atau modifier Alt. Periksa pembatas sprint di build yang dibuka. Jangan mengunci gerak sepanjang M1.

## 2. Aksi sesuai profil senjata

| Action ID | Tombol PC | Cara kerja |
|---|---|---|
| EquipToggle | X | Cabut atau simpan Silverfang tanpa hit. |
| LightAttack | LMB / klik kiri | Basic attack / lanjut combo (tap, satu input per langkah dengan buffer yang sah). |
| HeavyAttack | RMB / klik kanan | Heavy attack; tahan bila moveset secara eksplisit punya charge, lepas untuk commit menurut move definition. |
| Defense | F | Tekan untuk timed parry/deflect jika didukung; tahan untuk guard jika didukung oleh weapon. |
| Skill1 | 1 | Skill slot 1 weapon aktif. |
| Skill2 | 2 | Skill slot 2 weapon aktif. |
| Skill3 | 3 | Hanya profil yang mendukung. Silverfang tidak memiliki slot ini. |
| Ultimate | R | Ultimate bila gauge dan semua aksi/resource requirement terpenuhi. |

- **Perfect parry:** F pada timing valid terhadap serangan parryable. Press membuka window parry tanpa menunggu release; holding beralih ke guard hanya jika weapon mendukung. Satu press tidak berulang otomatis. Perfect parry, stagger target dan follow-up adalah hasil validasi combat, bukan tombol tambahan.
- **Grimoire:** tidak punya physical parry/guard gratis. F tidak memicu Script Ward. Ward hanya muncul di slot spell aktif (default Skill 3) dan tetap memakai Focus/cooldown; dash dan spacing merupakan alternatif universal.
- Rune tidak mengubah mapping, animasi dasar, atau menambah tombol per elemen. Weapon yang berbeda tetap memakai action slot yang sama, dengan moveset/skill/defense masing-masing.
- Pada Silverfang tampilkan M1, X, 1 dan 2. Aktifkan ultimate hanya setelah memeriksa build dan binding.

## 3. Contoh hotbar P0/P1

| Slot | Silverfang | Grimoire (Atlas Primer) |
|---|---|---|
| 1 | Vacuum Severance V2 | Ink Lance |
| 2 | Tempest Rush V1 | Seal Burst |
| 3 | Tidak ada | Script Ward |
| R | Fallen Sovereign (rencana) | Atlas Unfolded |

Sembunyikan slot yang tidak ada. Skill yang memiliki syarat progres dapat ditampilkan terkunci; HUD membaca binding aktual setelah rebind. Tidak ada hotkey per nama skill atau rune. Ketika semua skill yang diizinkan tersedia, tampilkan ikon, nama, tombol, cooldown dan resource/gauge yang relevan.

## 4. Interaksi/UI dan future controls

| Action ID | Tombol PC | Scope / fungsi |
|---|---|---|
| Interact | E | P1: gunakan prompt valid (NPC, loot, pintu, transport, puzzle). |
| Inventory | I | P0.5: toggle inventory bila konteks memungkinkan. |
| Journal | J | P1: quest journal. |
| Map | M | P1: buka tab peta yang sudah ditemukan dari journal. |
| Reload | T | Later: reload Revolver saja (saat weapon/state mendukung); R tetap ultimate. |
| WingToggle | G | Later, setelah M04: deploy/retract wings pada zone yang sah. |
| FlightMove | WASD | Later: terbang relatif kamera. |
| FlightAscend | Space (tahan) | Later: naik. |
| FlightDescend | Left Ctrl (tahan) | Later: turun. |
| FlightBoost | Left Shift (tahan) | Later: boost, bukan ground dash. |
| Glide | Kontrol UI flight | Later: toggle glide, sesuai spesifikasi wings. |

Esc tetap untuk menu sistem Roblox; input chat/text tidak menjalankan skill. Mount/airship belum mempunyai hotkey implementasi dan baru dibuat setelah approval. Wield/stow mengikuti equip/state weapon; tidak ada tombol ekstra wajib pada P0.

## 5. Implementasi dan uji P0

- Gunakan action map (ID → default binding → mode yang berlaku), rebind dengan conflict check pada konteks yang overlap. Satu input fisik tidak boleh memicu dua gameplay action dalam mode yang sama. Gunakan adapter keyboard/touch/controller; untuk touch/gamepad tampilkan aksi logis yang sama, bukan huruf PC, tanpa memaksa final mapping sebelum uji.
- Gunakan satu resolver mode/action state. Priority: death/respawn > cinematic/dialogue/text/menu > flight > ground combat/explore. Saat mode flight, Shift/Ctrl/Space tidak boleh diteruskan ke dash/sprint/jump; serangan dan skill diblokir. Input yang ditangkap UI tidak boleh bocor ke gameplay.
- Matikan kompetisi native Shift-lock/custom dash di proyek gameplay. Pastikan mode kamera/input tidak mengambil RMB saat HeavyAttack legal; pisahkan UI pointer dan mouse look. Pastikan hotbar bawaan tidak merebut 1–3. Jangan mengorbankan menu/chat native.
- Input client memicu request ActionId; server validasi state, timing, resource, cooldown, hit/collision, izin zona. Hapus held keys/combo queue saat death, respawn, cutscene, travel atau mode switch; jangan menyalakan kembali aksi yang sudah tidak legal. Jangan percaya input client sebagai damage/hit result.
- Checklist regresi lengkap (sebagian sudah diuji lokal): WASD hold tanpa tap, walk/sprint transition (Alt bukan binding; Ctrl release kembali ke walk), jump/landing, Shift tidak menyalakan shift-lock, C tidak memicu aksi movement/combat, F tap/hold sesuai weapon, Grimoire F tidak cast Ward, 1–3/R berbeda, Q/V tidak bentrok, UI/text focus tidak memicu attack, input held tidak stuck setelah respawn, FPS dan kontrol responsif, dash tidak tembus rintangan dan tidak memberi invulnerability otomatis. Setelah flight disetujui, test ulang Shift/Ctrl/Space hanya melakukan aksi flight saat terbang.
- Semua perubahan binding harus menggunakan data JSON dan memperbarui tabel ini, tutorial serta indikator HUD dari resolved mapping. Playtest dan persetujuan owner sebelum keybinding/timing dianggap final.
