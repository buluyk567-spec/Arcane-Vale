# Arcane Vale — Production Scope v0.1

Baseline usulan untuk produksi kecil Roblox (bukan estimasi tanggal rilis). Tujuan: menghindari scope creep seperti proyek Edenforge. World Atlas memuat visi jangka panjang, sementara dokumen ini menentukan urutan pengerjaan. Semua fitur non-P0/P1 masuk backlog hingga core terasa menyenangkan.

## 1. Milestone

| Milestone | Target playable | Deliverable / batas |
|---|---|---|
| P0 Combat Lab | 1 map arena greybox | R15 avatar, third-person camera draft, light/heavy, dodge, block/parry (Sword & Shield), stagger, 2 senjata (Sword & Shield, Staff), 1 common, 1 mini-boss, health/stamina. Belum ada open world, inventory penuh, story, life skill. |
| P0.5 RPG foundation | Loop loot dan persist di arena | Gear equip, inventory, stat sederhana, mastery minimal, 1 reward drop table, quest data, server validation, save/load test. |
| P1a Luminara greybox | Kota + shore + D01 | Layout/scale, 6 NPC fungsional, collision, safe zone, checkpoint, route, 3 common (Sandscuttler, Brine Wisp, Reefbound Marauder), 1 boss. Elite W01 opsional. Quest M01–M04 end-to-end. |
| P1b Vertical slice | 1 arc lengkap dengan visual | Stylized modular kit W01, fishing S03, forge S02, S01/S04 story opsional, core UI, basic storage/merchant. 1 dungeon 3 ruang, reward personal; satu mini-game fishing, satu spot, dua hasil ikan. J01 hanya jika stabil. |
| P1c Co-op test | Dungeon berfungsi solo dan 2–4 orang | Party minimal, checkpoint/loot personal, scaling diuji, rejoin, persist reward. Jika gagal, tetap pertahankan slice solo hingga diperbaiki. Ini target setelah solo stabil, bukan prerequisite membangun W01. |
| P2 Region W02 | Eldermarch arc | Reuse quest/combat sistem; cooking dan trade NPC; 1 dungeon baru, 4 NPC. |
| P3 Region W03 | Sylvanreach arc | Gathering dan alchemy. Reuse kit vegetation/rune, 1 dungeon, 4 NPC. |
| P4 Region W04 | Ironpeak arc | Mining/upgrade lanjutan, 1 dungeon, 4 NPC. |
| P5 Region W05 | Skyglass Vale arc | Epilogue, 1 dungeon, 4 NPC; final story. |
| P6 Optional expansion | Berdasarkan playtest dan kapasitas | Housing, dekorasi fungsional, mount, auction/trading antarpemain, raid, guild system penuh, festival, daerah baru, senjata tambahan. Tidak ada komitmen semua fitur. |

## 2. Hard scope P1

- **1 regional map:** hub aman, satu adventure zone, dungeon instanced/terpisah sesuai pengujian. Tidak ada lima wilayah aktif sekaligus.
- Enam NPC N01–N06, empat main quest M01–M04, empat side quest S01–S04 (S01 dan S04 boleh ditunda jika belum stabil; konten opsional), **2 senjata inti**. Greatsword/dual blades/bow/spear/scythe backlog; pertimbangkan satu per specialty setelah dua senjata teruji.
- 3 common enemy, satu boss dungeon, tidak perlu field boss/raid. Elite hanya varian reusable setelah baseline stabil.
- Starter gear, inventory, 1–2 recipe forge dasar; basic health/stamina. Jangan buat enam rarity lengkap, rune, durability, enchant, transmog secara bersamaan.
- Fishing satu minigame, copper/wood dari reward quest atau node statis sederhana. Mining mastery, alchemy, cooking, trading antarpemain dan housing tidak wajib P1.
- Target 8–12 pemain hub sebagai asumsi awal uji beban, bukan angka Roblox max. Dungeon solo sampai 4 target P1c. Uji PC target perangkat rendah/mobile dan controller baseline; sesuaikan dengan profiling.
- Model art modular: 1 building kit (dinding, atap, pintu, jendela, balok), 1 pier kit, 1 rock kit, 1 vegetation kit, 1 dungeon stone kit, 1 Waystone kit. 1 lighting preset town, 1 adventure, 1 dungeon. Props dapat ditambah setelah jalur lengkap.

## 3. P1 definition of done

- [ ] Pemain baru bisa spawn, menerima M01, menyelesaikan M04, kembali hub, melihat teaser W02 tanpa dead-end.
- [ ] Kontrol, animasi, timing hit, wind-up, dodge, parry dan feedback dapat dibaca; dua senjata punya identitas berbeda. Staff tidak wajib parry.
- [ ] Boss dapat selesai solo tanpa gear grind; checkpoint berfungsi, puzzle punya hint, guaranteed reward tidak hilang/duplikat saat reconnect.
- [ ] Safe zone tidak mengizinkan damage dari monster/pemain. Player dapat kembali melalui satu shortcut.
- [ ] NPC quest penting dapat ditemukan, state data benar antar server, M04 unlock secara personal.
- [ ] Player dapat memancing, mendapatkan bahan quest, craft starter item, equip, simpan/jual hasil; masing-masing layanan validate server.
- [ ] Uji 2 pemain di kota; tidak saling mengubah flag quest. Uji party sampai empat di P1c.
- [ ] Greybox navigasi dan collision lolos sebelum art pass. Landmark, signage, arah quest, readability UI dan VFX jelas di PC/mobile.
- [ ] Profile performa di target laptop (mis. GTX 1650) serta perangkat mobile riil yang tersedia. Target internal awal 30 fps stabil saat playtest ringan, bukan jaminan. Optimalkan instance, shadow, VFX, streaming dan AI berdasarkan data, bukan spekulasi.
- [ ] Buat checklist bug dan review playtest sebelum membangun W02.

## 4. Backlog rules

| Prioritas | Masuk jika |
|---|---|
| Must | Diperlukan untuk combat loop, save, arc W01, atau navigasi |
| Should | Menghidupkan W01 tanpa sistem tambahan besar (ambience, 2–3 rutinitas, short camera intro, optional secret) |
| Could | Bisa dipakai ulang dan tidak menunda greybox: collectible, job board repeatable, cosmetic lore |
| Later | Konten wilayah lain; full housing/decorating, mount, player economy/auction, raid, seasonal events, extensive cutscene/voiceover |

Jika ide baru memerlukan sistem, art, animasi, UI, persistence, dan balancing sekaligus, jangan mengerjakannya saat P0/P1 kecuali menggantikan fitur dengan biaya setara. Tidak ada target tanggal rilis sampai P0 combat playtest.

## 5. Struktur konten teknis yang disarankan (belum implementasi)

- RegionConfig: regionId, hubId, travelUnlockQuestId, zone markers, encounter sets, resources, dungeonId.
- NPCConfig dan QuestConfig menggunakan ID W01, N01, M01 dst; satu data driven interaction/quest runtime.
- Modul reusable Combat, Weapons, NPCInteraction, Quest, Inventory, Loot, Save, Crafting, Fishing, Dungeon, Travel; Party setelah solo berhasil.
- Dungeon memiliki definisi room, objective, boss encounter, reward table dan return anchor; hindari hardcode perilaku per region jika sama.
- Semua transaksi dilakukan terotorisasi server; client menangani input, UI, kamera dan feedback.

Dokumen sumber: [GDD](GDD.md) · [World Atlas](WORLD_ATLAS.md) · [NPC Directory](NPC_DIRECTORY.md) · [Quest Catalog](QUEST_CATALOG.md)
