# Arcane Vale — Quest Catalog v0.1

**SPOILER DESIGN DOCUMENT.** Ini katalog konsep, bukan quest yang telah di-script. IDs merujuk [World Atlas](WORLD_ATLAS.md) dan [NPC Directory](NPC_DIRECTORY.md). Semua reward dan durasi merupakan draft. Main quest tidak memerlukan fishing/mining/crafting grind atau party; side quest memberi keunggulan kecil, kosmetik atau cerita tambahan.

## 1. Struktur cerita

- **Arc 1 — Signals in the Salt**: Gangguan mercusuar dan arsip kuno; pemain belajar menjadi petualang dan memulihkan simpul pertama.
- **Arc 2 — Roads Without End**: Kurir dan pasar terdampak; bukti menunjukkan jalur diputus secara terencana.
- **Arc 3 — The Roots Remember**: Jaringan Starway memiliki fondasi hidup yang terkuras; pemain menemukan penyebab teknis-arcane.
- **Arc 4 — Fire Beneath the Snow**: Kontrak kristal membeberkan sumber gangguan, observatorium di dataran tinggi.
- **Arc 5 — Beyond the Horizon**: Caelen memiliki motif yang dapat dipahami tetapi metodenya membahayakan wilayah lain. Hentikan Atlas Engine, stabilkan Starway, buat keputusan akhir lokal.

**Lore inti:** Starway dibuat dengan lima simpul yang saling menjaga keseimbangan. Pernah terjadi keruntuhan lokal yang menghilangkan permukiman asal Caelen. Ia menyalahkan jaringan lama, lalu menggunakan Atlas Engine untuk berkonsentrasi pada satu jangkar, menyedot daya simpul lain. Empat Route Fragments berasal dari mekanisme penyeimbang lokal, bukan sekadar benda koleksi; bersama-sama fragmen memberi akses untuk menyelaraskan mesin. Bukti meningkat dari pola detak, rambu loop, akar terkuras, dan ledger tambang sampai pengakuan Caelen. Pemain bukan chosen one; ia adalah petualang yang mengumpulkan bukti dan memperoleh kepercayaan.

## 2. Main quests (17; M01–M04 vertical slice)

| ID / quest | Pemberi → penyelesaian | Prasyarat | Objective / alur | Reward dan state |
|---|---|---|---|---|
| M01 **A New Horizon** | N01 → N01 | New player | Tiba di Arrival Pier, bicara Mira, registrasi guild, pilih starter weapon, kunjungi Training Yard. | Badge guild, starter gear; M02 terbuka |
| M02 **The First Step** | N02 → N02 | M01 | Latihan light combo dan heavy, hindari 1 telegraph, block/parry dengan senjata pendukung; kalahkan 2 Sandscuttler dan periksa Broken Pier. | EXP, koin dasar, note detak mercusuar; M03 |
| M03 **The Lighthouse That Forgot** | N03 → N03 | M02 | Periksa lampu Lanternspire, ambil jejak resonansi di 2 marker Saltwind Shore, aktifkan rune sesuai pola lampu 3 simbol. | Akses D01, clue C01: pulsa terencana; M04 |
| M04 **Echoes Under the Tide** | N03 → N01 (Ilyas ikut debrief) | M03 | Masuk D01; temukan panel arsip, selesaikan puzzle katup/rune, lawan Tidebound Sentinel; stabilkan Waystone dan lapor Mira. | Fragment F01, blueprint Tideforged, Starway W02 unlock (di slice: teaser), completion marker |
| M05 **Crossroads Closed** | N07 → N07 | M04 + W02 shipped | Bicara Selene, periksa 2 cargo tags dan catatan kurir, temui Tobin di Roadmarker Camp. | EXP dan peta route marker; M06 |
| M06 **A Road That Repeats** | N08 → N08 | M05 | Tandai 3 rambu yang tidak konsisten; cocokkan cap log kurir; buka akses Broken Waystation. | C02: catatan gangguan disengaja, akses D02; M07 |
| M07 **Break the Toll** | N07 → N07 | M06 | D02: susun 3 rambu, lawan Hollow Tollkeeper, pulihkan Waystone; bandingkan catatan dengan simbol lingkaran observatorium. | F02, blueprint Roadwarden, W03; market services normal |
| M08 **A Heart in Silence** | N11 → N11 | M07 + W03 shipped | Temui Yara, lihat akar Heartroot, periksa 2 titik aliran dan baca tablet roh. | C03: energi mengalir keluar; M09 |
| M09 **Wisps at the Stones** | N12 → N12 | M08 | Temui Fenrick, bersihkan jalur 2 encounter, ikuti petunjuk nada/warna Singing Stones; tandai 3 rune akar. | D03 unlock; M10 |
| M10 **Rootbound Promise** | N11 → N11 | M09 | D03: aktifkan rune akar sesuai petunjuk; lawan Verdant Colossus dan stabilkan simpul. | F03, blueprint Heartroot, W04; perubahan dialog roh |
| M11 **The Cold Forge** | N15 → N15 | M10 + W04 shipped | Periksa pesanan kristal, tanya Korr/Isolde, temukan 2 label angkutan di Cinderstep Pass. | C04: surat kontrak observatorium; M12 |
| M12 **The Last Tram** | N16 → N16 | M11 | Aktifkan 2 breaker jalur kereta, pasang kembali fuse di lift, jelajahi pintu tambang. | D04 unlock; M13 |
| M13 **Furnace of Echoes** | N15 → N15 | M12 | D04: pulihkan pendingin, lawan Furnace Warden; catat tujuan pengiriman, minta Isolde konfirmasi; pulihkan Waystone. | F04, blueprint Embersteel, W05; C05: nama Caelen |
| M14 **Above the Cloudline** | N19 → N19 | M13 + W05 shipped | Masuk Astral Refuge, dengarkan kesaksian, periksa memorial, konsultasi Soren. | Petunjuk Atlas Engine, M15 |
| M15 **Four Points of Light** | N20 → N20 | M14 | Selaraskan 3 lensa dengan empat fragmen sebagai kode akses (fragmen tetap milik pemain), pulihkan Echo Bridge. | Akses D05, M16 |
| M16 **The Mapmaker's Error** | N19 → N19 | M15 | Telusuri D05, baca tiga log Caelen, dengarkan konfrontasi; hentikan Atlas Engine dalam dua fase. | Core Seal, kosmetik kompas akhir, unlock M17 |
| M17 **Beyond the Horizon** | N19 → N19 | M16 | Aktifkan junction dan stabilkan lima simpul, pilih opsi penanganan Caelen (pengawasan penelitian atau sidang guild), lihat debrief semua wilayah melalui laporan. | Epilogue flag, gelar Wayfarer, satu kosmetik sesuai pilihan, jalur kembali aktif |

### Slice: contoh quest detail M04

**Availability:** M03 complete, D01 available. Pemain dapat memilih solo; party hanya ketika alur solo sudah lolos playtest.
1. Masuki Sunken Archive dan mengalahkan encounter pembuka (3 common).
2. Interaksi panel berbentuk kompas untuk membaca pola katup: putar hingga tiga indikator cocok; petunjuk bentuk + warna. Tidak perlu timing sempit.
3. Pintu arena Sentinel terbuka. Serangan terbaca: sweep dengan wind-up, gelombang air dengan garis aman, pilar fase dua. Jika mati, kembali di checkpoint sebelum arena.
4. Setelah boss kalah, klaim personal loot/fragment satu kali di reward chest. Blueprint versi quest dijamin, drop tambahannya opsional.
5. Di luar dungeon, aktifkan Waystone; checkpoint menyimpan objective masing-masing. Lapor Mira. Cutscene opsional singkat: kamera mercusuar, simpul menyala, peta memperlihatkan Eldermarch.
6. **Jika W02 belum rilis:** tampilkan gerbang menyala tetapi travel unavailable dengan status 'Wilayah berikutnya belum tersedia'; arc tetap selesai, tidak ada quest dead-end.

### Pilihan desain

- M17 punya dua variasi dialog, reputasi dan kosmetik setara. Tidak ada kekuatan gameplay eksklusif untuk salah satu moral choice.
- S06 dapat menjelaskan motif ekonomi lebih dini tetapi bukti main quest tetap cukup tanpa menyelesaikannya.
- Puzzle memiliki hint setelah percobaan gagal; tidak mengunci pemain karena color vision atau party size.
- Tidak ada RNG untuk F01–F04 maupun item quest wajib. Quest item tidak bisa dijual atau ditukar.

## 3. Side quests (14; S01–S04 target slice, lihat scope)

| ID / quest | NPC dan prasyarat | Objective konkret | Reward / dampak |
|---|---|---|---|
| S01 **The Captain's Promise** | N02, M02 selesai | Cari satu tag kapal di Broken Pier, kembalikan ke Rowan; boleh minta Ilyas baca tulisan. | Story Rowan, training token dan EXP; dialog baru |
| S02 **A Blade Worth Keeping** | N04, M02 | Bram menyediakan copper/wood bundle sekali gratis; pilih blueprint starter, craft 1 gear; equip atau simpan. | Starter blueprint, basic forge access; tidak membutuhkan mining yang belum dibuat |
| S03 **A Fish on the Line** | N05, M01 | Pinjam/dapatkan rod dan umpan awal; berhasil menangkap 2 ikan lewat minigame; jual satu ke Nessa. | Rod dasar, bait, koin, fishing unlock; J01 |
| S04 **Letter Without a Port** | N06, M02 | Cari surat di wreck camp; bawa ke Liora, pilih membacakannya atau menyerahkan tanpa membaca. | Koin, lantern décor collectible (inventory dulu); dialog Liora |
| S05 **Harvest Table** | N09, M05 | Kumpulkan 2 tanaman ladang dan satu ikan NPC-supplied bila fishing belum ada, masak satu stew. | Resep makanan buff dasar, cooking unlock |
| S06 **The Honest Ledger** | N10, M05 | Bandingkan daftar 3 cargo label, tunjukkan kesalahan tagih; pilih kompensasi pelanggan atau suplai untuk guild. | Koin/merchant voucher setara, bukti tambahan, dialog N07 |
| S07 **Lost Among Leaves** | N12, M08 | Temukan ranger supply di Moonfern Wood lewat 3 marker jejak, bawa pulang. | Map hint, EXP, bahan herbal |
| S08 **Moonfern Medicine** | N13, M08 | Kumpulkan 2 moonfern dengan node yang cukup; alchemy satu potion. | Resep healing potion, alat gathering sederhana |
| S09 **A Lantern for Oru** | N14, M09 | Temukan tiga simbol pada batu, susun lentera sesuai petunjuk, bicara Oru. | Spirit Lantern cosmetic; clearing rahasia |
| S10 **The Smith's Signature** | N15, M11 | Pilih satu blueprint basic, tempa satu contoh dari material quest, ujikan ke dummy. | Forge blueprint upgrade yang setara antar weapon |
| S11 **Warmth for the Crew** | N17 → N18, M11 | Kumpulkan 2 ore bundle (disediakan di camp), antarkan suplai hangat ke Isolde. | Mining tool unlock, koin, dialog crew |
| S12 **A Lens for the Sky** | N20, M14 | Cari dua skyglass shard statis dan pasang lensa; tidak perlu drop RNG. | Prisma kosmetik/pajangan, lore Soren |
| S13 **Names That Remain** | N21, M14 | Cocokkan 3 memo pengungsi, tulis nama pada memorial melalui interaction. | Journal collection, reputasi Astral Refuge |
| S14 **The First Route Home** | N21, M17 | Pilih satu hub pulih untuk dikunjungi; serahkan tanda terima Edda ke guild setempat, kembali. | Post-story badge, surat epilogue |

## 4. Guild jobs opsional / repeatable

Bukan kewajiban harian; maksimal satu job aktif dari masing-masing board, repeatable cooldown pendek dapat diuji. Tidak ada reward unik yang memaksa grind.

| ID | Hub / NPC | Tugas | Reward tipe | Availability |
|---|---|---|---|---|
| J01 | Luminara / N05, board N01 | Tangkap 3 ikan umum atau jual 3 setelah S03 | Koin, fishing mastery | P1 opsional setelah loop stabil |
| J02 | Eldermarch / N07 | Antar satu paket ke 2 POI yang sudah dibuka | Koin, reputation | W02 |
| J03 | Sylvanreach / N12 | Kalahkan 3 Thornback atau kumpulkan 3 herb (pilih satu preset) | Koin, material umum | W03 |
| J04 | Ironpeak / N17 | Tambang 3 node iron ore aman | Koin, crafting material | W04 |
| J05 | Skyglass / N19 | Periksa 2 marker junction, kembali ke Refuge | Koin, Journal XP opsional | W05 |

## 5. Catatan implementasi dan balancing

- Satu standard quest module: `Talk, Reach, Inspect, DefeatTagged, CollectQuestItem, InteractPuzzle, Craft, Fish, Deliver, CompleteDungeon, Choice`. Jangan membuat script unik per side quest kecuali puzzle berbeda.
- Quest state per pemain: available, accepted, objectives, ready_to_turn_in, completed. Simpan quest_id, objective counters, flags, reward claimed. Validasi server untuk event combat, interaksi, crafting, fishing, loot, dan reward.
- Progress party: objektif combat pada encounter sah dan jarak wajar; item/puzzle completion personal dengan rule yang jelas; setiap pemain harus menerima quest dan punya prasyarat. Loot personal. Reward tidak boleh diberikan dua kali karena rejoin.
- Objective text memuat tindakan, lokasi, kemajuan (misal 1/2 marker), dan arah opsional menuju POI. Hint setelah gagal; quest journal bisa dibuka kembali.
- Main quest M01–M04 ditargetkan selesai tanpa grind dalam kira-kira 25–45 menit waktu permainan pertama (perlu playtest). S01–S04 opsional masing-masing sekitar 3–8 menit; angka hanya asumsi desain.
- Tidak ada cutscene panjang atau full voice acting sebagai requirement P1. Dialog box, kamera establishing singkat, ambience, dan animasi reusable cukup untuk cerita awal.
