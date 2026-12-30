# Control Map — keyboard & mouse

[Combat index](README.md) · [Combat spec](COMBAT_SPEC.md) · [Control data](../../data/combat/input_bindings.json) · [Player UI](../systems/PLAYER_UI_AND_SAVE.md)

**Default rancangan PC untuk Arcane Vale; belum diimplementasikan atau diuji di Roblox.** Gunakan input action ID dari file JSON sebagai satu sumber konfigurasi default untuk Codex, HUD dan tutorial. Mapping ini memperjelas tabel input lama: **Shift = Dash, C = Dodge**; keduanya aksi berbeda. P0 tetap Sword + Grimoire, satu combat lab. Tombol fitur later hanya reservasi desain.

## 1. Locomotion dan camera

| Action ID | Tombol PC | Cara kerja |
|---|---|---|
| Move | W A S D | Tahan untuk bergerak kontinu relatif terhadap kamera; tanpa tap berulang. Default walk (10 studs/s, tuning awal). |
| CameraLook | Mouse | Third-person; arah kamera/aim mengikuti input mouse. |
| Sprint | Left Ctrl (tahan) + WASD | Sprint di luar combat bila state dan stamina mengizinkan (21 studs/s); kembali ke walk saat dilepas. |
| Jump | Space | Lompat saat grounded/legal; landing cue; tidak memberi i-frame otomatis. |
| Dash | Left Shift | Tap sekali untuk perpindahan cepat; arah WASD, atau maju relatif arah karakter jika netral. Mobilitas, **bukan i-frame**. |
| Dodge | C | Tap dengan arah WASD untuk evade; tanpa arah melakukan backstep. Hanya dodge memakai window i-frame terbatas sesuai combat spec. |
| CombatCameraToggle | V | Toggle kamera shift-lock-like saat eksplorasi; combat otomatis memakai orientasi yang sesuai. |
| LockOn | Q | Toggle target lock untuk target valid; tetap bisa bertarung tanpa lock-on. |

Dash dan dodge punya ActionId, animasi, state, cooldown/cancel gate yang berbeda. Dash tidak menggantikan dodge, dan neither action boleh melewati dinding, ledge, zone gate, atau recovery yang belum legal. Speed/resource/frames masih tuning, jangan menjadikan draft sebagai balance final. Grounded locomotion hanya Walk dan Sprint (plus Idle bila tidak bergerak); tidak ada mode run normal atau modifier Alt. Sprint tetap tidak aktif dalam combat.

## 2. Combat: sama untuk semua weapon

| Action ID | Tombol PC | Cara kerja |
|---|---|---|
| LightAttack | LMB / klik kiri | Basic attack / lanjut combo (tap, satu input per langkah dengan buffer yang sah). |
| HeavyAttack | RMB / klik kanan | Heavy attack; tahan bila moveset secara eksplisit punya charge, lepas untuk commit menurut move definition. |
| Defense | F | Tekan untuk timed parry/deflect jika didukung; tahan untuk guard jika didukung oleh weapon. |
| Skill1 | 1 | Skill slot 1 weapon aktif. |
| Skill2 | 2 | Skill slot 2 weapon aktif. |
| Skill3 | 3 | Skill slot 3 weapon aktif. |
| Ultimate | R | Ultimate bila gauge dan semua aksi/resource requirement terpenuhi. |

- **Perfect parry:** F pada timing valid terhadap serangan parryable. Press membuka window parry tanpa menunggu release; holding beralih ke guard hanya jika weapon mendukung. Satu press tidak berulang otomatis. Perfect parry, stagger target dan follow-up adalah hasil validasi combat, bukan tombol tambahan.
- **Grimoire:** tidak punya physical parry/guard gratis. F tidak memicu Script Ward. Ward hanya muncul di slot spell aktif (default Skill 3) dan tetap memakai Focus/cooldown; dodge merupakan defense universal.
- **Perfect dodge:** C saat ancaman benar-benar meleset dalam window i-frame valid; feedback lokal dan tidak memberi damage/counter gratis.
- Rune tidak mengubah mapping, animasi dasar, atau menambah tombol per elemen. Weapon yang berbeda tetap memakai action slot yang sama, dengan moveset/skill/defense masing-masing.
- P0 membuktikan input, movement, basic combo, defense dan dodge; slot skills/ultimate dapat tampil placeholder terkunci sampai implementasi moveset terkait disetujui. Jangan membuat semua skill/senjata sekaligus.

## 3. Contoh hotbar P0/P1

| Slot | Sword (Wayfarer's Sword) | Grimoire (Atlas Primer) |
|---|---|---|
| 1 | Cross Step | Ink Lance |
| 2 | Rising Edge | Seal Burst |
| 3 | Measured Guard | Script Ward |
| R | Path of Steel | Atlas Unfolded |

Skill yang belum tersedia menampilkan status locked/requirements; HUD membaca binding aktual setelah rebind. Tidak ada hotkey per nama skill atau rune. Ketika semua skill yang diizinkan tersedia, tampilkan ikon, nama, tombol, cooldown dan resource/gauge yang relevan.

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
- Test checklist (belum dijalankan): WASD hold tanpa tap, walk/sprint transition (Alt bukan binding; Ctrl release kembali ke walk), jump/landing, Shift tidak menyalakan shift-lock/dodge, C tidak memicu dash, F tap/hold sesuai weapon, Grimoire F tidak cast Ward, 1–3/R berbeda, Q/V tidak bentrok, UI/text focus tidak memicu attack, input held tidak stuck setelah respawn, FPS dan kontrol responsif, dash/dodge tidak tembus rintangan. Setelah flight disetujui, test ulang Shift/Ctrl/Space hanya melakukan aksi flight saat terbang.
- Semua perubahan binding harus menggunakan data JSON dan memperbarui tabel ini, tutorial serta indikator HUD dari resolved mapping. Playtest dan persetujuan owner sebelum keybinding/timing dianggap final.
