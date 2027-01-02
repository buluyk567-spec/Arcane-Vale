# Arcane Vale — Game Design Document

[Beranda](../README.md) · [Roadmap](production/ROADMAP.md) · [Audit](production/DESIGN_AUDIT.md)

## 1. Identitas
- Genre: RPG aksi third-person, classless, adventure/exploration, story-driven, solo-friendly dan co-op opsional. Visual 3D low-poly dengan siluet kuat, warna lokal dan pencahayaan atmosferik.
- Fantasi pemain: petualang biasa yang tumbuh melalui latihan, pilihan senjata, perjalanan dan hubungan dengan penduduk. Tidak harus menjadi chosen one; pemain sendiri yang mengalahkan ancaman.
- Tema: perjalanan pulang, kehilangan, kebebasan memilih, harapan tanpa menolak kenyataan. Judul kerja Beyond the Horizon.
- Loop: persiapkan di kota → jelajahi → bertarung → clue/puzzle pendek → boss → hadiah dan perkembangan cerita → kota berikutnya. Optional detour, random rescue, life skill, koleksi.
- Target sesi adventure/dungeon: contoh 60% combat, 20% eksplorasi, 12% puzzle/investigasi, 8% narasi, bukan pembagian waktu kaku. Kota dan kegiatan opsional dihitung terpisah.

## 2. World dan progression
[Atlas lengkap](world/README.md) adalah acuan geografis, dengan desain lingkungan dan peta anotasi. Tiap wilayah memiliki kota SAFE, tiga area ADVENTURE, dungeon CHALLENGE, landmark menara, 4 common, 1 elite, 1 field boss opsional dan 1 dungeon boss. Kota memberikan jasa dan alasan untuk kembali: merchant, guild, forge, storage, inn, profesi lokal dan NPC. No damage/PvP di SAFE, no flight di SAFE/CHALLENGE/combat. Mount dan sayap opsional, tidak melompati gate. Jalur darat dan transport scripted tetap tersedia.

| Chapter | Region | SAFE hub | Penanda kemajuan |
|---|---|---|---|
| I | W01 Luminara Coast | Luminara Harbor | M01–04, F01 |
| II | W02 Eldermarch | Crossroads Market | M05–07, F02 |
| III | W03 Sylvanreach | Heartroot Village | M08–10, F03 |
| IV | W04 Ironpeak | Hammerhold | M11–13, F04 |
| V | W06 Mournbone Reach | Hollowrest | M18–20, R06 |
| VI | W07 Aeralis Archipelago | Windwake Haven | M21–23, R07 |
| VII | W08 Tempest Crown | Galeshield Station | M24–26, R08 |
| VIII | W05 Skyglass Vale | Astral Refuge | M14–17, ending |

ID historis tidak sesuai urutan angka; **gunakan story order**, jangan perbandingan numerik. W05 adalah region final. Peta lokal terpisah secara desain; pemilihan Roblox place/instance aktual setelah uji. Pulau langit dikunjungi melalui jembatan, lift dan kapal udara; horor Mournbone memakai kerangka Cairnback, kabut, lentera dan kesunyian tanpa gore.

## 3. Cerita (spoiler)
Baca [screenplay perjalanan](story/NARRATIVE_CAMPAIGN.md) untuk narasi lengkap yang benar-benar tampil di game, [quest mechanics](story/STORY_WALKTHROUGH.md) untuk objective, dan [dialog NPC](story/NPC_DIALOGUES.md) untuk choice/response. Pemain memperbaiki Starway, mengungkap bencana Vesper Quay yang memisahkan keluarga, dan menyadari Caelen sedang dimanfaatkan Avarn. Legendary villain Avarn, the First Warden adalah pendekar yang ingin menguasai kebebasan perjalanan, bukan mesin atau puzzle akhir. Duel tiga fase di Atlas Spire mengakhiri ancamannya. Caelen mempertanggungjawabkan tindakannya; Rowan memperoleh pesan terakhir Elin dan menerima kehilangannya, tanpa kebangkitan palsu. Pilihan dialog memberi nada dan callback berbeda, tetapi tidak menghukum pemain yang mengabaikan aktivitas opsional. Pemain dapat kembali ke kota, rematch non-canon, dan menjelajah semua region yang terbuka.

## 4. Combat
[Combat design](combat/README.md) mengatur state, attack commitment, hit confirm, light combo, heavy, dash, parry/ward, stamina, posture, skill, ultimate dan game feel. Setiap musuh punya tanda serangan (telegraph) yang dapat dibaca, startup/active/recovery, kelemahan dan counter. Boss dapat merespons perilaku pemain melalui state dan reaksi tertunda, bukan input reading sempurna; phase transition sekali, recovery nyata, parry tidak wajib bagi semua build. Server berotoritas atas hit/damage/progression; client menangani input, animasi, kamera, efek dan feedback. Narrative dan cinematic tidak memberi damage otomatis. [Boss combat system](combat/BOSS_COMBAT_SYSTEM.md) dan move sheet per boss menetapkan identitas, skill, AI, bentuk bahaya, defense/counterplay, cue animasi/VFX/SFX dan timing draft untuk semua 16 boss; implementasi tetap bertahap.
- P0 aktif memakai [Silverfang R6](combat/SILVERFANG.md) dengan lima hit, dua skill dan ultimate dalam evaluasi. Grimoire tetap rancangan starter. Setelah Sword, uji skala W01 sebelum produksi senjata lain. Semua weapon dasar P=100 tanpa rarity/level item; keseimbangan diperoleh dari reach, mobilitas, resource, timing, burst dan posture, bukan angka mentah identik setiap serangan.
- Fist menggunakan sarung tangan ringan dan martial arts termasuk kaki; Revolver adalah mekanis fantasi ranged. Grimoire satu-satunya magic weapon dengan 8 spell, 3 aktif + ultimate.
- Satu socket rune universal, 24 afinitas fixed rarity (Rare/Epic/Legendary/Mythic). Satu sumber logic dan template VFX per rune, satu adapter attachment per weapon. Rune tidak mengganti model atau moveset. Kelangkaan dan spektakel meningkat melalui afinitas unik, bukan ladder afinitas yang sama. Rare tetap viable. Lihat [equipment rules](items/README.md).

## 5. Player progression, ekonomi, NPC
[RPG Systems](systems/RPG_SYSTEMS.md) memisahkan unlock story, mastery, gear, quest/reputation, inventory dan currency. Gold, item drops, crafting deterministik dan optional life skills mendukung combat tanpa grind wajib atau pay-to-win. Housing, dekorasi, mount, koleksi, perdagangan antarpemain, guild dan event besar adalah roadmap. [Player Experience](systems/PLAYER_UI_AND_SAVE.md) memuat HUD, journal, settings, player save, co-op, death/retry dan accessibility.

## 6. Visual/audio
Referensi visual orisinal di [world maps](world/README.md). Gunakan modular kit dengan low-poly silhouette, lighting lokal, material terbatas dan collision sederhana. VFX readable, warna/bentuk/audio telegraph jelas; audio cue parry, dash, hit, break, boss phase; soundtrack dan ambience original/berlisensi sesuai sumber. Referensi gerak hanya prinsip, bukan menyalin animasi game. [Blender & animation guide](builder-handbook/05-BLENDER-ANIMASI-VISUAL.md); [art pipeline](world/ART_AND_ASSET_PIPELINE.md).

## 7. Batas produksi dan definisi sukses
P0 → Combat Lab → P1 Luminara slice → region berikut satu demi satu. Scope penuh bukan janji rilis. Test asli di Studio dan perangkat target (30 FPS baseline goal, bukan jaminan). Tidak membangun konten roadmapped tanpa persetujuan Indra. [Roadmap dan acceptance](production/ROADMAP.md), [audit](production/DESIGN_AUDIT.md), [AGENTS.md](../AGENTS.md) adalah rujukan prosedur.
