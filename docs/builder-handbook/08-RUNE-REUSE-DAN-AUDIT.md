# 08 — Rune modular: cara memahami dan mengaudit hasil Codex
[Kembali ke Builder Handbook](README.md) | [Spesifikasi modular v0.6](../v0.6/MODULAR_INTEGRATION.md)

Panduan pribadi Indra. Tujuan bukan belajar coding mendalam, tetapi tahu apakah Codex membangun sistem sekali dan memasangkannya ke semua senjata, atau membuat sistem baru setiap kali. Desain ini belum ada implementasi atau playtest.

## 1. Analogi yang harus dipahami
Anggap Fire Rune seperti lampu yang punya kabel universal. Sword, Fist, Bow, Revolver, Grimoire, Warhammer dan lainnya punya soket standar. Satu lampu bisa dipasang di soket berbeda. Lampu bukan model senjata baru. Bentuk dan gerakan senjata tetap; lampu mengetahui di bagian mana harus menyala. Untuk combat, satu aturan Fire menentukan Burn dan cooldown, terlepas dari jenis weapon.

- **Data-driven:** aturan disimpan sebagai data (ID, element, effectKind, cooldown, damage, preset). Code yang membaca data tidak diganti untuk setiap kombinasi.
- **Single source of truth:** hanya satu konfigurasi aktif yang memutuskan nilai Fire. Kalau Fire cooldown diubah di situ, semua senjata mengikuti.
- **DRY / modular:** satu fungsi atau ModuleScript dibagi pemakaiannya. Roblox ModuleScript dapat dipanggil dengan require(), bukan menyalin isi file (client dan server punya environment/memory sendiri — authoritative damage dan cooldown selalu server).
- **Composition:** simpan WP-FI + RUN-FL sebagai dua ID, bukan weapon baru FireFist. 13 weapon ×24 rune =312 kombinasi, 325 dengan neutral. Bukan 312 aset.
- **Adapter / attachment:** hanya menjawab lokasi efek, ukuran dan tipe serangan (swing/projectile/punch/kick etc). Tidak menentukan burn damage/cooldown. Fist mentransfer effect ke active limb; Revolver ke muzzle/tracer, bukan membuat FireRevolverResolver.
- **Prefab/template:** aset VFX sumber yang dipakai berulang. Instance salinan runtime dapat dibuat/pool untuk pemain berbeda dan kemudian dihapus; itu normal. Yang dilarang adalah mendesain ulang atau menyimpan 312 prefab permanent dan 312 script effect.
- **Resolver:** menerima hit yang sah dari semua weapon, membaca satu RuneCatalog dan mengaktifkan effect. Burn tidak tahu Sword vs Revolver; hanya butuh owner/target/valid action id/P/affinity.
- **Regression test:** bukti satu perbaikan tidak merusak fungsi lain.

## 2. Struktur yang seharusnya tampak (contoh nama, inspeksi proyek dahulu)
```
ReplicatedStorage
  Shared
    WeaponCatalog             -- konfigurasi moveset, model, attack
    RuneCatalog               -- satu sumber tuning; baca saja di client
    WeaponVisualAdapter       -- role / anchor map, NO damage
  Assets
    Weapons                   -- 13 model netral
      Sword, Fist, Revolver, Bow, Grimoire ...
    RuneVFX                   -- preset Fire, Ice, Water ... 24
      Fire (Idle, Trail, Proc, context variants)
ServerScriptService
  CombatActionService         -- validate attack, damage dasar
  RuneResolver                -- SATU jalur proc
  StatusService               -- handler umum Dot, Freeze, Heal ...
  RuneCooldownService         -- authoritative player/affinity cooldown
  EquipmentService            -- ownership + one equipped socket
StarterPlayerScripts
  RuneVisualController        -- baca visual event, attach template/pool
```
Struktur dan nama file ilustratif, bukan perintah untuk membuat hierarki baru jika repo sudah punya yang setara. RuneCatalog JSON bisa diubah menjadi typed Luau data saat build. Jangan memelihara dua config editable independen runtime vs JSON; tentukan source of truth dan generator atau import deterministic. Shared client config boleh untuk tooltip/preview, bukan percaya input dari client.

## 3. Alur satu serangan
1. Player equip WP-SW dan RUN-FL secara sah; server simpan references. Fist/Revolver sama bentuk datanya.
2. Player melakukan swing / punch / kick / shot / cast. WeaponSystem menentukan animasi, timing, hitbox, resource; server validasi aksi dan hit.
3. Setelah base damage >0 dan eligible, CombatActionService memanggil **RuneResolver yang sama**. Kirim ownerId, actionId, primaryTarget, resolved runeId, power snapshot P=100 dan context. Jangan percaya client mengirim damage atau rune ID hasil override.
4. RuneResolver membaca server RuneCatalog RUN-FL satu kali, cek cooldown owner+affinity, global proc lock, dedup actionId. StatusService apply Burn 9%P ×3 ticks, cooldown 11s; efek DoT tidak trigger rune lagi. All direct types use same validation.
5. Server kirim event VFX kecil setelah proc (atau eligible cosmetic signal untuk trail); RuneVisualController ambil sumber preset Fire yang sama, pasang di anchor yang sesuai; cleanup pada unequip/death/range. Base attack tetap.
6. Perbedaan Sword/Warhammer/Fist/Revolver berada di model, animasi, anchor, timing, hitbox, aim/reload. Bukan 4 FireRune scripts. Revolver charge dan reload tetap sama; Water tidak refills ammo.

| Weapon | Contoh role adapter | Template |
|---|---|---|
| Sword/Katana | bladeStart, bladeEnd | Fire.Trail |
| Warhammer | headStart, headEnd | Fire.Trail |
| Fist | wrist idle, RightHand/LeftHand/RightFoot/LeftFoot saat strike | Fire.Idle + Fire.Trail |
| Revolver | muzzle, shot/tracer, hit target | Fire.Projectile + Fire.Proc (context preset dalam satu Fire family) |
| Bow | arrow origin/tracer | Fire.Projectile |
| Grimoire | book glyph/cast origin/ground-area | Fire.Cast + Fire.Proc |
Context preset boleh beda visual (trail tipis vs projectile streak) karena geometri berbeda, tetap satu source affinity dengan komponen/palette/pool shared, bukan model/logic baru setiap weapon. Jangan memaksa semua VFX persis sama jika clipping; visual adapter standard per family. Semua gameplay values sama.

## 4. Langkah praktis agar Codex jangan membuat ulang
Sprint pertama (after neutral combat approved):
- Satu Fire definition + shared burn handler, satu VFX library original. Sword test; Fire off/on bandingkan base animation, model, hitbox, damage dan proc.
- Tambah 1 atau 2 test adapter netral (misal placeholder Warhammer dan Fist/foot, Revolver shot rig), bukan besarkan scope P1. Hanya ganti weaponId, attachment/adapter config. Fire resolver/preset yang sama.
- Tambah Water sebagai satu definition + handler jika belum ada; apply ke semua adapter tanpa perubahan weapon config. Uji Ice saat dedicated test environment, tidak mengubah story gate.
- Implement weapon baru nanti cukup menambah model, family attack data, motion, legitimate hit route, role anchor mapping dan testing. Jangan menyuruh agent "buat Fire Sword lalu Fire Revolver" satu per satu. Minta "integrasikan WP-RV ke shared RuneResolver dan generic WeaponVisualAdapter, tanpa effect-specific code".
- 24 affinity butuh desain preset dan fungsi effect baru bila memang effectKind belum ada. Bukan berarti semua tinggal recolor: freeze, chain, ward, delayed hit berbeda mekanik. Tulis tiap fungsi effect umum sekali, bisa dipakai seluruh weapon. Integrasi weapon tambahan masih perlu animasi/model dan uji posisi VFX, bukan zero work.

## 5. Audit kode: yang harus diminta owner
**Bukti statis:**
- Codex tunjukkan nama file/module RuneCatalog, server Resolver, StatusService, visual controller, directory template, dan pemanggilan/import dari combat service, bukan hanya screenshot struktur.
- Cari apakah cooldown/damage Fire ditulis berkali-kali di weapon scripts; jangan search angka 11 saja (bisa unrelated). Periksa RUN-FL/Burn identifiers, handler calls, require paths dan config resolver. Dokumentasi/data generated/read-only bukan logic duplikat. Pastikan tidak ada FireSword, FireWarhammer, FireFist, FireRevolver script/preset/mesh variants. Satu preset source dengan context variants diijinkan.
- Minta diff sebelum/sesudah ketika tambah weapon. Perubahan yang diharapkan: model + animation/weapon config + anchor mapping dan hookup generic hit service saja jika diperlukan. Tidak perlu ubah Fire definition, handler, per-weapon effect atau duplicate VFX. Kalau adapter API memang perlu generic extension (muzzle/active limb), jelaskan extension dan regression (bukan membuat resolver baru).
- Satu ModuleScript saja bukan bukti cukup: bisa saja isinya switch weaponId untuk menghitung Burn ulang. Cari special-case weapon×rune; log resolver call/definition/template ID. Code lint/test atau scan dengan laporan exact paths, bukan klaim "DRY" kosong.

**Bukti runtime terkuat: test ubah sekali, seluruh senjata ikut.** Pakai test place/test fixture, tidak mengubah runtime production atau save. Neutral base data tidak diubah.
1. Equip RUN-FL di Sword, Warhammer (placeholder), Fist (punch dan kick), Revolver, Bow, Grimoire (projectile/area) dalam sesi terisolasi. Each test starts fresh owner/cooldown (atau wait legal cooldown), successful hit once; log elapsed, base damage, P, rune ID, source config version/fingerprint, template source ID + context, chosen anchor, action ID, target, status ticks and proc CD nextAllowedAt. Pastikan Fire CD 11s dan 9%P ×3 ticks di setiap valid hit (fixture dummy defense 0). Kedua kontak Fist skill atau multi-shot Revolver skill max 1 proc per action.
2. Di **satu-satunya source Fire test fixture** ubah cooldown 11s →17s (dan optional ubah warna template test nonproduction sekali). Jangan ubah satu pun weapon code/definition. Rebuild/sync generated config hanya jika memang pipeline deterministic. Restart test session agar data baru konsisten.
3. Jalankan test suite sama. Semua valid first hit 17s, hit pada 12s tidak proc, hit pada ≥17s dapat proc (server delta + tolerance). Semua memakai source resolver/template same ID (context boleh beda untuk trail/projectile). VFX warna baru terlihat pada semua context yang berbagi palette. Base damage timing, model dan animasi tidak berubah. CD aktif tetap saat swap Sword→Fist/Revolver. Perhatikan global lock dan boss immunity. Test karakter beda untuk isolasi. 
4. Kembalikan fixture ke 11s dan palette asli. Jalankan regression lagi; diff test-only reverted; tidak menyimpan perubahan balance.
5. Laporkan actual test result per weapon (pass/fail, expected/observed), code paths, config diff, log capture/video jika tersedia. Test yang belum dilakukan diberi **NOT RUN**. Kalau Studio tidak tersedia, hanya klaim static validation, jangan klaim playtest.
6. Uji tambahan: Fire proc satu kali pada valid direct hit; miss, wall, block/immune, DoT, ultimate tidak proc; no per-limb duplicate; shared cooldown saat swap/death/rejoin dan cleanup; all FX idle/trail/proc on different contexts; reduced VFX, SAFE no proc, reload only server. Full supported combinations 13×24 +13 neutral data validation; playtest per family and representative every effect kind, not necessarily all permutations initially. Do not claim 325 visual states tested merely from data count.

Contoh format bukti yang diminta, **bukan hasil aktual**:
| Setup | Expected CD fixture A / B | Actual | Source |
|---|---|---|---|
| Sword + Fire | 11s / 17s | NOT RUN | resolver/path, Fire config ID |
| Fist + Fire hand/foot | 11s / 17s | NOT RUN | same resolver; hand/foot anchor |
| Revolver + Fire | 11s / 17s | NOT RUN | same resolver; shot anchor |
| Warhammer + Fire | 11s / 17s | NOT RUN | same resolver; head anchor |
| Bow & Grimoire + Fire | 11s / 17s | NOT RUN | same resolver; projectile/cast |

## 6. Prompt yang bisa langsung kamu kasih Codex
```text
Baca AGENTS.md, docs/v0.6/MODULAR_INTEGRATION.md dan docs/builder-handbook/08-RUNE-REUSE-DAN-AUDIT.md. Inspeksi repo/Studio terlebih dahulu. Buat/pertahankan satu authoritative RuneCatalog dan RuneResolver, shared status handler, cooldown per owner+affinity dan visual preset factory. Weapon hanya menyediakan config neutral, direct-hit event sah, visual attachment role. DILARANG membuat Rune script/mesh/prefab per kombinasi. Implementasi Fire dahulu pada Sword; integrasikan Fist (hand dan foot) dan Revolver (shot context) via adapter placeholder/neutral, bukan full combat production jika di luar scope. Jangan ubah original model, animasi, timing, hitbox atau base power oleh rune. 
Buktikan reuse: tunjukkan module/preset source path, call graph, git diff dan hasil static scan special case. Lakukan change-once test Fire cooldown 11→17s hanya di isolated fixture, uji setiap adapter aktual dengan log timing, restore dan regression. Cek duplicate hit/multi-hit, swap cooldown, cast/projectile, cleanup dan no client authority. Jika akses Studio/asset belum tersedia tandai NOT RUN dan jelaskan langkah verifikasi manual. Jangan mengklaim model/playtest/publish yang belum terjadi. Jangan perluas scope P0/P1. 
```

## Referensi resmi Roblox
- [ModuleScript](https://create.roblox.com/docs/reference/engine/classes/ModuleScript) — reuse via require, separate server/client environments.
- [Attachment](https://create.roblox.com/docs/reference/engine/classes/Attachment) — titik dan orientasi lokal.
- [Trails](https://create.roblox.com/docs/effects/trails) — dua Attachment untuk efek pergerakan.
- [ParticleEmitter](https://create.roblox.com/docs/reference/engine/classes/ParticleEmitter) — template emit particles pada part/attachment.

Batas: ini rancangan dan kriteria audit. Belum ada code Luau, prefab, asset atau run Studio yang dibangun melalui revisi dokumentasi ini.
