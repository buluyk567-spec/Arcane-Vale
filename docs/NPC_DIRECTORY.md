# Arcane Vale — NPC Directory v0.1

22 NPC bernama untuk baseline lima wilayah; hanya enam di W01 yang termasuk target vertical slice. Tokoh dekoratif tanpa dialog dapat ditambahkan setelah performa diuji. Semua ID unik dan stabil; detail narasi masih dapat diubah. Lihat [World Atlas](WORLD_ATLAS.md) dan [Quest Catalog](QUEST_CATALOG.md).

## Standar NPC

- Tiap NPC punya fungsi gameplay atau naratif; hindari sekadar memberi quest kill acak. Minimal idle, greet, dan satu gestur kerja yang dapat dipakai ulang (menulis, menempa, memancing, menyapu).
- Dialog: greeting sebelum quest, instruksi singkat, pengingat objective, completion, dan dialog setelah arc. Interaksi tidak mengunci pemain lain; perubahan hubungan/quest per-player.
- Jadwal murah: 2 titik aktivitas (siang/sore) dan idle. NPC kritis selalu dapat ditemukan di lokasi layanan atau lewat marker; jangan sampai aktivitas jadwal menghalangi quest.
- Outfit modular, tidak membutuhkan 22 rig atau model tubuh khusus; rambut/topi/aksesori, palet, siluet, dan prop membedakan profesi.
- Flag quest/prasyarat mengatur layanan dan dialog, bukan memerlukan voice acting. Contoh kalimat di bawah menjadi tone guide.

## W01 — Luminara Harbor (P1: enam NPC)

| ID / nama | Profesi dan visual | Lokasi & rutinitas | Tugas, layanan, quest |
|---|---|---|---|
| N01 **Mira Tidewell** | Guild receptionist, 27; rompi teal, pin kompas, clipboard. Antusias dan tegas. | Guild Plaza, meja pendaftaran / papan kontrak. | M01, M04; registrasi, tutorial, laporan quest, job board. Tujuan: memastikan pendatang selamat, bukan sekadar mengejar prestasi. |
| N02 **Captain Rowan Ashford** | Veteran pelaut dan mentor combat; long coat krem, sarung tangan kulit, bekas jahitan di lengan. Humor kering. | Training Yard / dermaga. | M02, S01; mengajarkan light/heavy, dodge, block/parry, memberi pilihan starter weapon. Diam-diam merasa bersalah atas kapal yang tidak kembali. |
| N03 **Ilyas Quill** | Cartographer muda; syal amber, tabung peta, kacamata bulat. Penasaran, canggung. | Meja peta guild / Lanternspire Lighthouse. | M03 dan M04; memeriksa Waystone, memandu puzzle arsip dan mengompilasi Route Fragments. Mengendus pola disengaja pada jalur hilang. |
| N04 **Bram Copperhook** | Blacksmith; apron kulit, lengan tergulung, goggles di kepala, palu kecil. | Forge di Market Row / tumpukan bahan. | S02; forge dan basic upgrade, weapon/armor merchant dasar. Ingin melatih generasi pengrajin, enggan menjual barang rapuh. |
| N05 **Nessa Saltfin** | Fisher dan fishmonger; topi lebar, sweater mint, keranjang ikan. Ramah, suka berkompetisi. | Fishing Cove / stall Fish Market. | S03; rod, bait, sell fish, petunjuk spot, job J01. Menjaga stok ikan untuk tavern. |
| N06 **Liora Bell** | Innkeeper; mantel aprikot, pita rambut, notebook pesanan. | Lantern Inn / meja makan. | S04; layanan storage/merchant umum sederhana; cerita warga, rumor, kelak cooking intro. Menunggu kabar seorang kurir lama. |

**Relasi dan dialog:** Mira mempercayai Rowan, namun berdebat tentang keamanan newbie. Nessa membawakan ikan untuk Liora; Bram memperbaiki kail. Ilyas mencari catatan lama Rowan. Mira: “Bukan pedang terbesar yang membuat petualang hebat. Yang kembali dengan laporan lengkap biasanya menang.” Rowan: “Kalau kau tidak bisa membaca bahu lawan, pedangmu cuma pemberat.”

Perubahan akhir arc: Mira memasang kontrak perjalanan baru, Rowan memuji kemampuan pemain, Ilyas menunjukkan jalur ke Eldermarch, Liora menerima satu surat lama. Layanan inti tetap tersedia.

## W02 — Eldermarch / Crossroads Market

| ID / nama | Profesi dan visual | Lokasi & rutinitas | Tugas, layanan, quest |
|---|---|---|---|
| N07 **Selene Voss** | Guild coordinator dan mediator; coat burgundy, bros gandum, pena bulu. | Courier Post / guild desk. | M05, M07; job J02, investigasi gangguan rute dan kontrak pedagang. Ingin pasar adil walau tekanan pedagang besar. |
| N08 **Tobin Reed** | Kurir cepat; vest zaitun, satchel, scarf. | Roadmarker Camp / Crossroads Bridge. | M06; petunjuk rambu dan demonstrasi jalan yang berulang. Ingin menemukan paket yang tidak sampai, bukan uang. |
| N09 **Pippa Hearth** | Chef dan pemilik pantry; apron krem, bandana kuning. | Triplewind Pantry / stall ladang. | S05; resep, cooking station, menjual buff makanan. Meminta bahan lokal agar petani tetap mendapat penghasilan. |
| N10 **Varek Fen** | Pedagang transport; mantel slate dengan koin di ikat pinggang, sarung dokumen. | Market Office / gerobak dagang. | S06; harga NPC, permintaan pengiriman, membocorkan ledger yang menyinggung pembelian kristal jika dibantu. Mengutamakan untung tetapi menolak sabotase rute. |

Relasi: Selene dan Varek bertentangan tentang harga barang langka; Tobin memasok surat; Pippa mendengar keluhan banyak orang. Selene: “Jalan boleh menghilang. Kejujuran di pasar tidak boleh ikut hilang.” Pasca M07, kurir kembali bekerja; Varek menurunkan dialog harga darurat, tidak perlu simulasi harga global.

## W03 — Sylvanreach / Heartroot Village

| ID / nama | Profesi dan visual | Lokasi & rutinitas | Tugas, layanan, quest |
|---|---|---|---|
| N11 **Elder Yara Mossveil** | Spirit keeper; jubah hijau lumut, tongkat dengan lonceng biji. | Heartroot Tree / shrine. | M08, M10; lore Waystone alami, menengahi perdebatan akar tua. Menjaga harmoni desa dan roh. |
| N12 **Fenrick Thorne** | Ranger; cape cokelat, shoulder pad daun, kukri aksesori. | Forest Gate / Moonfern Falls. | M09, S07; jelajah aman, petunjuk track, bounty J03. Khawatir warga tersesat. |
| N13 **Meli Sapspring** | Alchemist; tas botol, mantel ungu pucat, sarung tangan. | Alchemy Cottage / kebun. | S08; gathering, resep healing potion, potion shop. Ingin memulihkan habitat tanpa panen berlebihan. |
| N14 **Oru** | Roh hutan kecil orisinal (silhouette biji bercangkang, dua daun besar, cahaya kuning), bukan manusia. | Singing Stones / Heartroot Shrine. | S09; puzzle lentera, koleksi rahasia. Menunjukkan perubahan akar dengan gestur dan bunyi; rig sederhana prop/idle, bukan companion AI. |

Relasi: Yara melihat Oru sebagai penjaga akar; Fenrick skeptis tetapi menghormati Yara; Meli mencatat perilaku tumbuhan. Yara: “Pohon itu bukan dinding yang memisahkan kami. Ia jalan yang kami pinjam.” Pasca M10, cahaya akar kembali dan dialog penduduk berubah.

## W04 — Ironpeak / Hammerhold

| ID / nama | Profesi dan visual | Lokasi & rutinitas | Tugas, layanan, quest |
|---|---|---|---|
| N15 **Master Garran Flint** | Master smith; apron abu, pauldrons tembaga, jenggot pendek. | Grand Forge / supply hall. | M11, M13, S10; blueprint dan forge lanjutan, mengecek urutan pengiriman kristal. Bangga pada hasil kerja, tidak suka kualitas palsu. |
| N16 **Ada Gearling** | Engineer rel dan mekanik; coverall slate, goggles amber, wrench. | Tram Station / lift. | M12; aktivasi pendingin, puzzle tambang, memperbaiki lift akses. Ingin membuktikan mesin bisa aman tanpa mengabaikan pekerja. |
| N17 **Korr Slatehand** | Mandor penambang; jaket bulu, lampu helmet, kapak kecil. | Ore Shelf Camp / supply hall. | S11, job J04; mining tutorial, material merchant. Melindungi pekerja dari mesin rusak dan tuntutan kontrak. |
| N18 **Isolde Frost** | Tabib dan registrar pekerja; mantel putih biru, scarf, tas medis. | Warm Hearth Clinic / supply hall. | S11 sebagai penerima suplai, M13 sebagai saksi bukti; potion NPC dasar, perawatan naratif. Mengetahui pekerja yang dipindah diam-diam. |

Relasi: Garran dan Korr menuntut tambang ditutup sementara, Ada ingin memperbaiki instalasi, Isolde fokus keselamatan. Garran: “Sebuah bilah bisa ditempa ulang. Orang tidak.” Pasca M13, mesin tambang tenang dan kontrak ke Skyglass terbuka.

## W05 — Skyglass Vale / Astral Refuge

| ID / nama | Profesi dan visual | Lokasi & rutinitas | Tugas, layanan, quest |
|---|---|---|---|
| N19 **Arielle Starward** | Warden Astral Refuge; coat midnight dengan trim emas, pin lensa. | Refuge Gate / memorial. | M14, M17, J05; koordinasi evakuasi, akses observatorium, menerima keputusan akhir. Memprioritaskan keselamatan semua wilayah. |
| N20 **Soren Prismwright** | Mekanik lensa; rompi lavender, tool belt kaca, monocle. | Lens Station / Echo Terraces. | M15, S12; menyelaraskan prisma, membuka jembatan, opsi koleksi kristal. Tidak mau pengetahuannya dipakai untuk menyakiti. |
| N21 **Edda Vale** | Arsiparis pengungsi; mantel krem, buku catatan biru. | Archive Shelter / memorial. | S13, S14; catatan warga terdampak, lore, penghargaan akhir perjalanan. Berusaha melestarikan nama wilayah yang pernah hilang. |
| N22 **Archivist Caelen** | Antagonis, ilmuwan Starway; coat panjang biru pudar, trim graphite, pin kompas retak. | Skyglass Observatory; hadir lewat surat lebih awal. | M16–M17; mencoba mempertahankan simpul asal yang lenyap dengan menarik energi Starway ke Atlas Engine. Terungkap lewat bukti, bisa dihentikan bukan harus dibunuh. |

Relasi: Arielle menjaga pengungsi Edda; Soren pernah bekerja untuk Caelen dan membantu pemain memperbaiki kerusakan. Caelen percaya satu jangkar kuat dapat menyelamatkan dunia tetapi menyembunyikan dampak buruk. Caelen: “Aku melihat sebuah kota hilang dari peta. Aku tidak sanggup melihat itu terjadi lagi.” Setelah ending, Caelen ditahan untuk pemeriksaan atau bekerja di bawah pengawasan, dengan respons lokal dialog/cosmetic; tidak ada perubahan map bercabang.

## Implementasi data yang diusulkan

Contoh skema rencana (tidak ada kode gameplay di repo saat ini):

- npc_id, region_id, name, title, spawn_anchor, routine_anchors
- interaction_type (dialogue, merchant, crafting, quest, storage)
- service_ids, starts_quests, receives_quests, dialogue_states
- appearance_key, animation_set, required_flags, fallback_anchor

Satu NPC boleh memegang beberapa layanan sehingga hub awal tidak perlu banyak rig. Gunakan ID ini saat implementasi quest/data, bukan nama display sebagai primary key.
