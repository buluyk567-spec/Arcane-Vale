# Arcane Vale

**Story-driven fantasy action RPG di Roblox** — jelajahi dunia yang mulai kehilangan jalur perjalanan kunonya, pulihkan Starway bersama Adventurer's Guild, dan jalani kehidupan seorang petualang sesuai pilihanmu.

> Status: konsep / pre-production v0.6 (review) · 30 Desember 2026. Belum ada implementasi gameplay di repo ini.
> Fondasi: dokumen konsep Aetheria dari pemilik proyek, dikembangkan menjadi Arcane Vale. Seluruh nama, detail cerita, angka, dan scope adalah usulan yang dapat diubah.

## Dokumen desain — baseline v0.1 (historis)

| Dokumen | Isi |
|---|---|
| [Game Design Document](docs/GDD.md) | Fondasi genre, combat, progression, life skills, kota, dungeon, multiplayer, dan ekonomi |
| [World Atlas](docs/WORLD_ATLAS.md) | Lima wilayah, peta konektivitas, visual, landmark, budaya, resource, musuh, dungeon dan misteri |
| [NPC Directory](docs/NPC_DIRECTORY.md) | Tokoh, pekerjaan, desain visual, hubungan, rutinitas, fasilitas, tugas |
| [Quest Catalog](docs/QUEST_CATALOG.md) | Rangkaian main quest, side quest, job board, objective, reward, dependency dan hasil |
| [Production Scope](docs/PRODUCTION_SCOPE.md) | Vertical slice, batas scope, prioritas, penerimaan dan ekspansi |

## Identitas

- Adventure fantasy yang hangat dan misterius, bukan dunia dark fantasy sepanjang waktu.
- Kota aman, wilderness berbahaya, dungeon terstruktur; dunia terbuka per wilayah.
- Combat responsif, weapon-based dan classless; solo-friendly, kooperatif jika siap.
- Ekonomi dan life skill opsional: fishing, mining, gathering, crafting, cooking, alchemy.
- Cerita: *The Vanishing Routes*. Petualang memperbaiki jalur Starway sembari mengungkap siapa yang memutusnya dan mengapa.

## Urutan wilayah (baseline draft)

1. **Luminara Coast** — pelabuhan, mercusuar dan arsip terendam.
2. **Eldermarch** — lembah perdagangan, ladang, dan jalan raya yang hilang.
3. **Sylvanreach** — hutan ajaib, kampung di akar pohon dan sumber kehidupan.
4. **Ironpeak** — pegunungan pengrajin, rel angkut dan tambang berapi.
5. **Skyglass Vale** — lembah di atas awan, observatorium dan klimaks Starway.

**Yang dibangun terlebih dahulu:** prototipe combat kecil, kemudian satu kota (Luminara Harbor), satu zona luar, Sunken Archive, satu arc selesai, 2 senjata baseline, fishing dasar, inventory/gear, forge sederhana. Detail versi penuh adalah backlog, bukan syarat MVP.

Setiap perubahan desain sebaiknya memperbarui ID wilayah/NPC/quest terkait dan status scope. Tidak perlu membangun semua konten sebelum menguji apakah loop inti menyenangkan.

## Draft terbaru: v0.6 — One Weapon, Many Runes

[Buka konsep v0.6](docs/v0.6/README.md): 13 weapon dasar tanpa rarity (termasuk Fist dan Revolver), 24 afinitas rune unik (Rare–Mythic, masing-masing satu rarity), 312 kombinasi tanpa varian mesh baru, Grimoire satu-satunya senjata magic dengan library spell modular. Sword dan Grimoire untuk P0/P1. W01–W08, ending, boss dan wing design tetap; item selain weapon/rune tetap dengan perubahan minimum. [v0.5](docs/v0.5/README.md) disimpan sebagai histori weapon/rune; jangan impor katalog lamanya.

## v0.4 — Story Inside the Game

[Baca screenplay naratif dan sistem encounter v0.4](docs/v0.4/README.md): 26 main mission, cerita 16 boss yang muncul dalam gameplay, 20 side quest narrative scenes, 24 random encounter opsional. Mekanik combat v0.3 tetap canonical; v0.4 menambah delivery cerita.

## v0.3 — Combat & Exploration (fondasi mekanik)

[Baca desain terbaru Arcane Vale v0.3](docs/v0.3/README.md), dengan fokus eksplorasi/combat, 56 encounter design profiles, dan Avarn sebagai legendary final boss. Versi v0.2 tetap sebagai histori; jangan gunakan versi sebelumnya jika berbeda dengan v0.3.

## Narrative expansion draft v0.2 (arsip)

[Baca draft perluasan dunia, 8 wilayah, alur lengkap, ending dan dialog NPC](docs/v0.2/README.md). Versi v0.2 adalah proposal review di branch tersendiri; dokumen v0.1 di atas tetap sebagai baseline dan belum diganti.

## Panduan pribadi builder — Indra

[Buka Builder Handbook](docs/builder-handbook/README.md): kamus istilah, panduan belajar Roblox/Blender, cara mendesain combat dan boss AI, world building, cinematic, serta template prompt dan test untuk mengarahkan Codex. Ini bahan belajar, bukan perubahan desain atau checklist implementasi wajib.

## Panduan teknis khusus Codex

[Buka Codex Development Guide](docs/codex-development/README.md) — katalog referensi Roblox resmi, bacaan desain/AI lintas engine, langkah implementasi per fitur, toolchain, dan pengujian. [AGENTS.md](AGENTS.md) mengarahkan coding agent ke konteks dan aturan proyek. Referensi ini tidak mengubah scope vertical slice v0.3–v0.6 dan belum mengimplementasikan gameplay.
