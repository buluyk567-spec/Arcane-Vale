# Builder Handbook — Arcane Vale
**Panduan pribadi Indra untuk mengarahkan Codex, Roblox Studio dan Blender.** | 30 Desember 2026

Ini bukan cerita game, bukan spesifikasi fitur wajib, dan bukan instruksi otomatis untuk membuat semua fitur. Ini buku pegangan agar kamu bisa menjelaskan ide, memahami cara fitur bekerja, menilai hasil Codex, dan meminta revisi yang tepat. Kamu tidak harus menjadi programmer untuk menggunakan istilah-istilah di sini.

## Cara pakai
1. Tentukan fitur dan pengalaman yang ingin dirasakan pemain.
2. Buka bab yang relevan. Pelajari bagian dasar dulu, lalu istilah lanjutan jika diperlukan.
3. Jelaskan perilaku normal, batasan, kondisi gagal, dan hasil yang bisa diuji. Jangan hanya menyebut keyword.
4. Minta Codex membuat versi kecil di test place. Uji sendiri, catat bug, baru perluas.
5. Gunakan angka di buku ini sebagai contoh tuning, bukan angka final.

## Daftar isi
| Bab | Yang akan kamu pahami |
|---|---|
| [01 — Dasar membangun game](01-DASAR-DAN-ARSITEKTUR.md) | Struktur proyek, client/server, framework, state, data, Git, cara minta perubahan |
| [02 — Combat & game feel](02-COMBAT-DAN-GAME-FEEL.md) | Combo, hitbox, parry, dash, dodge, skill, timing, VFX/SFX |
| [03 — Monster dan boss AI](03-MONSTER-DAN-BOSS-AI.md) | FSM, Utility AI, moveset, respons, combo bercabang, fase, kelemahan, arena dan balancing |
| [04 — World building & transportasi](04-WORLD-DAN-TRANSPORTASI.md) | Biome, zona, level design, landmark, safe hub, dungeon, streaming, mount, kapal udara |
| [05 — Blender, animasi dan visual](05-BLENDER-ANIMASI-VISUAL.md) | Mesh, rig, skinning, weight, keyframe, export, pencahayaan, efek |
| [06 — NPC, quest, cinematic dan RPG](06-NARASI-DAN-PROGRES.md) | Dialogue tree, quest states, cutscene, encounter, progression, loot, save |
| [07 — Prompt, testing dan debugging](07-CARA-MENGARAHKAN-CODEX.md) | Template prompt, contoh prompt siap modifikasi, checklist, playtest, diagnosis dan urutan kerja |

| [08 — Rune modular dan cara audit Codex](08-RUNE-REUSE-DAN-AUDIT.md) | Analogi, sistem RuneCatalog/Resolver, cara cek file dan uji satu perubahan untuk semua weapon |

## Peta cepat istilah
- “Serangan pedang terasa lewat musuh tanpa efek”: **hitbox, hurtbox, active window, hit reaction, hitstop, SFX** (bab 02).
- “Boss terlalu sering menyerang tanpa celah”: **recovery, attack commitment, cooldown, action budget, punish window** (bab 03).
- “Boss tidak bisa mengejar melewati batu”: **pathfinding, line of sight, waypoint, stuck detection** (bab 03).
- “Dunia terasa datar/kosong”: **silhouette, landmark, sightline, composition, environmental storytelling, encounter pacing** (bab 04).
- “Kaki meluncur saat berlari”: **foot sliding, locomotion, stride, root motion, animation speed** (bab 05).
- “NPC mengulang dialog setelah quest selesai”: **quest state, progression flag, dialogue condition** (bab 06).
- “Codex bilang sudah selesai, tapi masih bug”: **acceptance criteria, reproduction steps, regression, playtest, log** (bab 07).

## Konteks Arcane Vale
Rujukan desain mekanik: [Readme](../combat/README.md). Rujukan narasi terbaru: [Readme](../story/README.md). Handbook hanya menjelaskan metode, tidak menimpa kedua desain tersebut. Fokus awal tetap test arena dan W01 Luminara: 2 senjata, E101–103, D01 B01, M01–M04. Event RE01/RE02 baru sesudah vertical slice stabil. Fitur lanjutan merupakan bahan belajar, bukan pekerjaan yang wajib langsung dikerjakan atau bukti implementasi sudah ada.

## Referensi belajar resmi
- [Roblox Creator Hub](https://create.roblox.com/docs)
- [Luau](https://luau.org/)
- [Blender Manual](https://docs.blender.org/manual/en/latest/)
- [GitHub Docs](https://docs.github.com/)

Contoh prompt dalam handbook meminta Codex memeriksa struktur repo dan API yang tersedia sebelum implementasi. Gunakan referensi game/video untuk prinsip gerak, timing, keterbacaan dan suasana; buat aset, desain dan koreografi original.
