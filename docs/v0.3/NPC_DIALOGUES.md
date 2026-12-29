# Arcane Vale — NPC Directory & Dialogue Script v0.3

**35 karakter bernama** (34 tokoh v0.2 + N35 villain legendaris; bukan 35 NPC layanan), ID N01–N22 diwarisi v0.1, N23–N34 regional tambahan dan N35 Avarn, final boss non-service. Urutan disusun mengikuti perjalanan (W05 terakhir). Elin dan Alia hanya muncul sebagai rekaman non-interaktif M17, bukan NPC layanan baru. Seluruh perkataan mereka ada di Story Walkthrough.

## Cara baca / implementasi percakapan

Setiap tokoh mendapat: profesi/visual/tempat, quest/layanan, greeting, **tiga pilihan dialog** yang masing-masing memiliki jawaban berbeda, pending hint, completion, dan ucapan setelah ending. Semua teks di bawah adalah script orisinal yang akan disesuaikan saat playtest. Dialog quest khusus juga ada di [STORY_WALKTHROUGH](STORY_WALKTHROUGH.md) dan [SIDE_QUESTS](SIDE_QUESTS.md). Gunakan gaya sehari-hari sopan, "aku/kau", bukan pidato panjang. 

Pilihan A biasanya **quest/service** (membuka menu atau menawarkan quest jika available, bukan auto-complete). Pilihan B/C dapat memberikan informasi, rumor, pilihan toko, lore atau menutup percakapan; ketiganya tidak mengunci main quest. Setiap jawaban punya isi berbeda. Tampilkan pilihan yang masih relevan sesuai state (mis. sesudah menyelesaikan quest, ganti "Ajari aku" dengan "Bisa berlatih lagi?"). Tombol kembali/akhiri percakapan berlaku umum: NPC dapat disapa kembali. Pilihan spesifik main/side di dokumen quest mengatur flags. Jika layanan opsional belum diimplementasikan, pilihan tersebut disembunyikan; greeting, lore, serta main quest tetap tersedia.

Dialogue state precedence: boss endgame/quest event script → active quest pending → ready-to-turn-in completion → first greeting / menu → regional-complete → postgame greeting. Jika satu NPC punya beberapa quest, tampilkan daftar kontrak relevan; completion hanya milik quest yang benar. Teks postgame adalah greeting lanjutan, tetap dapat membuka layanan. NPC bukan companion berkendali AI; tidak perlu full voice acting. Oru nonverbal dengan text journal dan gesture.

## W01

### N01 — Mira Tidewell

**Peran / visual / jadwal:** Guild receptionist; meja Guild Plaza / board. Rompi teal dan clipboard; tegas, ramah.  
**Quest dan layanan:** M01, M04, J01

**Greeting:** "Selamat datang! Kau baru sampai, ya? Aku Mira. Jangan khawatir, semua orang mulai dari suatu tempat."

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku ingin menjadi petualang. | Baik. Isi pendaftaran ini, pilih senjata yang nyaman, lalu temui Rowan. |
| Apa tugas guild? | Kami menjaga jalur perjalanan, menangani ancaman, dan membantu warga. Kau bisa memilih kontrak yang sesuai. |
| Aku hanya ingin melihat-lihat. | Silakan. Meja ini selalu terbuka kalau nanti kau ingin mendaftar. |

- **Quest aktif/pengingat:** "Sudah bertemu Rowan? Kalau belum, dia biasanya di halaman latihan."
- **Quest selesai / awal regional completion:** "Kau berhasil menyalakan rute pertama. Aku bangga melihat laporanmu."
- **Setelah M17:** "Selamat datang kembali. Kau sudah membawa lebih dari sekadar peta pulang."

### N02 — Captain Rowan Ashford

**Peran / visual / jadwal:** Mentor tempur dan veteran navigator; Yard / dermaga. Mantel krem; gurauan kering, melindungi murid.  
**Quest dan layanan:** M02, S01, M17

**Greeting:** "Ah, pendatang baru. Pegang senjatamu dengan santai. Kalau kau terlalu tegang, lawan sudah menang setengahnya."

| Pilihan pemain | Balasan NPC |
|---|---|
| Ajari aku bertarung. | Tentu. Mulai dengan satu serangan ringan, lalu mundur ketika lawan bersiap. |
| Kenapa kau selalu melihat laut? | Dulu keluargaku sering berlayar. Sekarang aku masih menunggu kabar dari satu kapal. |
| Aku akan belajar sendiri dulu. | Tidak masalah. Tapi datang kemari kalau kau mulai kehilangan terlalu banyak tenaga. |

- **Quest aktif/pengingat:** "Coba baca gerakan dummy itu, bukan sekadar menekan serangan."
- **Quest selesai / awal regional completion:** "Sekarang kau mulai terlihat seperti petualang. Ingat, selalu sisakan tenaga untuk pulang."
- **Setelah M17:** "Aku sudah tidak perlu menyalakan lentera pribadiku malam ini. Besok, kita latihan lagi jika kau mau."

### N03 — Ilyas Quill

**Peran / visual / jadwal:** Cartographer; meja guild / Lanternspire. Syal amber, kacamata, tabung peta. Penasaran dan sedikit gugup.  
**Quest dan layanan:** M03, M04, M17

**Greeting:** "Oh, halo! Maaf, aku sedang mencoba memahami pola yang aneh ini. Kau punya waktu sebentar?"

| Pilihan pemain | Balasan NPC |
|---|---|
| Tunjukkan petanya. | Lihat dua garis ini. Keduanya menuju tempat yang sama, padahal seharusnya tidak. |
| Apa kau takut pergi ke luar? | Sedikit. Itu sebabnya aku butuh orang yang bisa memeriksa jalurnya secara langsung. |
| Aku akan kembali nanti. | Baik! Aku akan mencoba membuat catatan yang lebih rapi sebelum itu. |

- **Quest aktif/pengingat:** "Periksa dua penanda di pantai, ya. Catat bentuknya, bukan hanya warnanya."
- **Quest selesai / awal regional completion:** "Fakta baru ini mengubah peta kita. Terima kasih sudah membantu menemukannya."
- **Setelah M17:** "Aku menulis ulang nama Vesper Quay. Kali ini, bukan sebagai tujuan perjalanan, tetapi sebagai tempat yang kita ingat."

### N04 — Bram Copperhook

**Peran / visual / jadwal:** Blacksmith; forge / tumpukan bahan. Apron kulit dan goggles. Praktis, hangat.  
**Quest dan layanan:** S02, forge

**Greeting:** "Selamat datang di bengkel. Kau mau memperbaiki gear atau membuat sesuatu milikmu sendiri?"

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku mau belajar menempa. | Ini bahan latihan. Kita buat satu item sederhana, supaya tak ada materialmu yang terbuang. |
| Ada senjata yang bisa kubeli? | Ada beberapa. Periksa statistik dan coba bayangkan bagaimana kau akan memakainya. |
| Aku hanya melihat hasil karyamu. | Lihatlah sesukamu. Jangan menyentuh yang masih panas, ya. |

- **Quest aktif/pengingat:** "Bahan awal sudah tersedia. Pilih resep di forge, lalu tunjukkan hasilnya."
- **Quest selesai / awal regional completion:** "Cukup bagus untuk hasil pertama. Kau bahkan tidak menghabiskan semua bahannya."
- **Setelah M17:** "Bahan dari wilayah lain akhirnya datang lagi. Tapi kualitas pengerjaan tetap lebih penting daripada kelangkaan."

### N05 — Nessa Saltfin

**Peran / visual / jadwal:** Fisher dan fishmonger; Fishing Cove / stall. Topi lebar, keranjang ikan; ceria kompetitif.  
**Quest dan layanan:** S03, J01, fish shop

**Greeting:** "Hei! Kau terlihat seperti orang yang belum pernah menunggu ikan menggigit umpan. Mau mencoba?"

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku ingin belajar memancing. | Ambil pancing ini. Tunggu tanda pada pelampung, lalu ikuti ritmenya. |
| Ikan apa yang biasa dijual? | Ikan pesisir cukup mudah didapat. Kami jual ke penginapan, atau kau bisa membelinya untuk masak nanti. |
| Aku lebih suka bertualang. | Tidak masalah. Kalau kantongmu mulai kosong, kau tahu harus ke mana. |

- **Quest aktif/pengingat:** "Dua ikan saja dulu. Tidak perlu mengejar yang langka."
- **Quest selesai / awal regional completion:** "Bagus! Salah satunya kubeli. Simpan atau jual yang lain, terserah kau."
- **Setelah M17:** "Laut terasa lebih ramai sekarang. Bahkan nelayan lama mulai kembali berlayar."

### N06 — Liora Bell

**Peran / visual / jadwal:** Innkeeper; Lantern Inn / meja makan. Mantel aprikot, notebook, hangat dan pendengar baik.  
**Quest dan layanan:** S04, storage/merchant

**Greeting:** "Masuklah. Perjalanan panjang biasanya membuat orang lupa makan dan beristirahat."

| Pilihan pemain | Balasan NPC |
|---|---|
| Ada kamar untuk beristirahat? | Ada tempat duduk dan storage yang bisa kau gunakan. Anggap saja rumah singgah. |
| Aku mendengar ada surat hilang. | Ya. Ada surat dari Elin yang tidak pernah sampai. Kalau kau ke dekat reruntuhan dermaga, coba lihat. |
| Bagaimana kabar warga pelabuhan? | Mereka berusaha tetap tenang. Nelayan paling merasakan perubahan jalur itu. |

- **Quest aktif/pengingat:** "Suratnya mungkin ada di tumpukan barang dekat wreck camp. Tak perlu menantang monster yang terlalu jauh."
- **Quest selesai / awal regional completion:** "Ini tulisan Elin... Terima kasih telah membawanya kembali."
- **Setelah M17:** "Aku tidak akan terus menyimpan kursi kosong. Hari ini, mari kita duduk bersama dan mengingatnya."

## W02

### N07 — Selene Voss

**Peran / visual / jadwal:** Mediator/guild coordinator; Courier Post / guild desk. Coat burgundy, bros gandum, lugas.  
**Quest dan layanan:** M05, M07, J02

**Greeting:** "Kau dari Luminara? Bagus. Kita kekurangan orang yang mau melihat catatan sebelum menyalahkan pihak lain."

| Pilihan pemain | Balasan NPC |
|---|---|
| Apa masalah di pasar? | Banyak kiriman tak pernah sampai. Aku ingin tahu di mana barang itu berhenti. |
| Aku punya pengalaman dari pelabuhan. | Itu berguna. Ada pola pada gangguan di sini yang mungkin pernah kau lihat. |
| Aku ingin mengambil kontrak biasa. | Tentu. Lihat board ini. Tapi jangan pergi ke jalan yang belum dibuka. |

- **Quest aktif/pengingat:** "Dua label kargo dan catatan Tobin sudah cukup untuk awal penyelidikan."
- **Quest selesai / awal regional completion:** "Kurir mulai bekerja lagi. Kau membantu banyak keluarga hari ini."
- **Setelah M17:** "Harga kembali wajar, dan laporan baru terus datang. Aku tak akan lupa kau membantu saat pasar hampir berhenti."

### N08 — Tobin Reed

**Peran / visual / jadwal:** Kurir; Roadmarker Camp / bridge. Vest zaitun, satchel, mudah gelisah.  
**Quest dan layanan:** M06

**Greeting:** "Akhirnya ada orang lain! Aku bisa bersumpah tadi lewat jembatan ini, tapi sekarang aku kembali ke sini."

| Pilihan pemain | Balasan NPC |
|---|---|
| Tunjukkan jejakmu. | Ada roda kereta dan tanda kapurku sendiri. Kalau kita ikuti itu, mungkin kita bisa keluar. |
| Kau baik-baik saja? | Sedikit pusing, tapi ya. Terima kasih sudah bertanya. |
| Aku akan memeriksa rambu. | Baik. Tiga rambu di depan tidak cocok dengan log perjalananku. |

- **Quest aktif/pengingat:** "Tanda kapur tidak berubah. Coba cocokkan dengan catatan cap paket."
- **Quest selesai / awal regional completion:** "Aku bisa mengantar paket lagi! Ternyata aku tidak tersesat karena lupa jalan."
- **Setelah M17:** "Aku selalu menuliskan tujuan kiriman sekarang. Kau sudah memberi kami alasan untuk percaya pada jalan lagi."

### N09 — Pippa Hearth

**Peran / visual / jadwal:** Chef; Triplewind Pantry / ladang. Apron krem; enerjik, peduli petani.  
**Quest dan layanan:** S05, cooking

**Greeting:** "Wah, petualang! Kau kelihatan lapar. Jangan bilang kau cuma makan ramuan sepanjang jalan."

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku mau belajar memasak. | Tentu. Kita mulai dengan stew sederhana dari bahan ladang. |
| Apa makanan berguna saat bertempur? | Makanan bisa membantu persiapanmu, tapi tetap pilih yang sesuai dengan kebutuhan. |
| Aku mau melihat menu. | Silakan. Ada bahan dan masakan sederhana hari ini. |

- **Quest aktif/pengingat:** "Dua bahan ladang sudah cukup. Sisanya aku siapkan di pantry."
- **Quest selesai / awal regional completion:** "Enak juga! Catat resepnya agar kau bisa membuat lagi."
- **Setelah M17:** "Kurir kembali membawa bahan segar. Selalu ada semangkuk stew untukmu."

### N10 — Varek Fen

**Peran / visual / jadwal:** Pedagang transport; Market Office / gerobak. Mantel slate; hitung-hitungan tetapi bukan penjahat.  
**Quest dan layanan:** S06, merchant

**Greeting:** "Apa yang kau cari? Barang? Informasi? Keduanya punya harga, meski informasi kadang kuberikan gratis."

| Pilihan pemain | Balasan NPC |
|---|---|
| Ada kesalahan di ledger. | Benarkah? Tunjukkan labelnya. Aku lebih baik memperbaiki sekarang daripada menjelaskan ke seluruh pasar nanti. |
| Apa kau mengambil untung dari krisis? | Aku tetap harus membayar kru. Tapi aku tidak akan membela biaya yang salah. |
| Aku mau melihat barang. | Silakan. Hanya persediaan yang memang masih ada. |

- **Quest aktif/pengingat:** "Bandingkan tiga label dengan kolom tagihan. Aku tunggu di sini."
- **Quest selesai / awal regional completion:** "Aku sudah mengoreksi catatannya. Bagus kau memeriksa sebelum menyebar tuduhan."
- **Setelah M17:** "Aku kembali memperdagangkan barang tanpa harus menebak apakah kurir akan tiba."

## W03

### N11 — Yara Mossveil

**Peran / visual / jadwal:** Elder/spirit keeper; Heartroot Tree / shrine. Jubah lumut, tongkat lonceng biji; tenang.  
**Quest dan layanan:** M08, M10

**Greeting:** "Kau tiba saat pohon kami sedang lelah. Duduklah sejenak. Dengarkan sebelum berbicara."

| Pilihan pemain | Balasan NPC |
|---|---|
| Apa yang terjadi pada akar? | Alirannya ditarik keluar. Kita harus mencari tempat ia mengalir. |
| Mengapa roh menjaga pohon? | Karena mereka tinggal di sini jauh sebelum kami membangun rumah. Kami berbagi tempat. |
| Aku tidak yakin bisa membantu. | Tidak perlu tahu semuanya. Mulai dari dua akar yang ditandai. |

- **Quest aktif/pengingat:** "Coba amati arah cahaya akar. Kau akan melihat polanya."
- **Quest selesai / awal regional completion:** "Pohon ini bernapas lebih tenang. Semoga kau mengingat caramu membantu tanpa merusak."
- **Setelah M17:** "Kenangan yang kita rawat tidak harus menahan kehidupan yang masih berjalan."

### N12 — Fenrick Thorne

**Peran / visual / jadwal:** Ranger; Forest Gate / Moonfern Falls. Cape cokelat; waspada, protektif.  
**Quest dan layanan:** M09, S07, J03

**Greeting:** "Jalur dalam hutan belum aman. Kalau kau berniat masuk, setidaknya beri tahu ke mana."

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku ingin menyelidiki Singing Stones. | Aku akan menandai jalur yang terlihat jelas. Ikuti tanda itu, bukan gemerlap sembarang. |
| Barang penjagamu hilang? | Satu tas suplai tertinggal. Kalau kau menemukannya, bawalah pulang. |
| Ada yang bisa kubantu dari sini? | Baca board. Kau tidak perlu pergi lebih jauh dari jalur yang sudah aman. |

- **Quest aktif/pengingat:** "Tiga rune dekat batu besar. Jangan memaksa masuk dari sisi tebing."
- **Quest selesai / awal regional completion:** "Warga bisa melewati jalur itu lagi. Terima kasih sudah berhati-hati."
- **Setelah M17:** "Aku masih menjaga hutan, hanya sekarang lebih banyak orang bisa menikmatinya."

### N13 — Meli Sapspring

**Peran / visual / jadwal:** Alchemist; cottage / kebun. Mantel ungu, tas botol; ramah ilmiah.  
**Quest dan layanan:** S08, alchemy

**Greeting:** "Hati-hati dengan tanaman yang bercahaya. Tidak semuanya cocok untuk ramuan. Mau belajar membedakannya?"

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku ingin membuat potion. | Ambil moonfern dari node yang kutandai. Kita mulai dengan resep yang sederhana. |
| Kenapa tanaman tidak boleh dipetik semua? | Kalau kita meninggalkan akar dan beberapa daun, tanaman bisa tumbuh kembali untuk warga lain. |
| Boleh lihat persediaan potion? | Tentu. Pilih yang sesuai dengan kebutuhanmu. |

- **Quest aktif/pengingat:** "Hanya dua moonfern diperlukan. Bawa ke meja racik."
- **Quest selesai / awal regional completion:** "Hasilnya bagus. Sekarang kau bisa membuat ramuanmu sendiri."
- **Setelah M17:** "Bahan dari hutan kembali sehat. Aku akan terus mengawasi cara kita memanennya."

### N14 — Oru

**Peran / visual / jadwal:** Roh berbentuk biji berdaun, glow emas; Singing Stones / shrine. Nonverbal; makna diterjemahkan jurnal.  
**Quest dan layanan:** M09, S09

**Greeting:** "[Oru mengintip dari balik batu, kedua daunnya berdiri, lalu mengeluarkan bunyi pendek.]"

| Pilihan pemain | Balasan NPC |
|---|---|
| Hai, apa kau ingin menunjukkan sesuatu? | [Oru menunjuk Singing Stones dan melompat kecil. Jurnal: ia ingin kau mengikutinya.] |
| Kau suka lentera ini? | [Oru menyentuh lentera dengan daun. Jurnal: cahaya ini membuatnya senang.] |
| Aku akan kembali nanti. | [Oru menurunkan daun, lalu melambaikan satu. Jurnal: ia menunggu.] |

- **Quest aktif/pengingat:** "[Oru menunjuk bentuk spiral, lingkaran, dan bintang pada batu.]"
- **Quest selesai / awal regional completion:** "[Oru memeluk lentera dengan kedua daun, lalu mengajak melihat clearing.]"
- **Setelah M17:** "[Oru menari di dekat akar yang menyala; tiga daun kecil baru tumbuh di dekatnya.]"

## W04

### N15 — Garran Flint

**Peran / visual / jadwal:** Master smith; Grand Forge / Supply Hall. Apron abu, trim tembaga; disiplin.  
**Quest dan layanan:** M11, M13, S10

**Greeting:** "Kau datang dari guild, ya? Jangan bilang mereka ingin lebih banyak kristal tanpa peduli para pekerjaku."

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku ingin melihat kontrak pengiriman. | Aku punya salinannya. Kau boleh memeriksa setiap cap dan tanda tangan. |
| Aku ingin belajar memperbaiki gear. | Tentu. Tapi kita mulai dari bahan yang layak, bukan sekadar mengejar kekuatan. |
| Aku ingin membeli perlengkapan. | Periksa rak. Barang bagus tidak selalu yang paling mahal. |

- **Quest aktif/pengingat:** "Cari label di pass, lalu bawa kemari. Ada tujuan pengiriman yang tidak masuk akal."
- **Quest selesai / awal regional completion:** "Kita akhirnya tahu ke mana kristal itu pergi. Aku bisa menghentikan kontrak yang bermasalah."
- **Setelah M17:** "Aku akan memastikan forge ini membangun, bukan menghancurkan. Semua material baru harus dicatat dengan benar."

### N16 — Ada Gearling

**Peran / visual / jadwal:** Engineer rel; Tram Station / lift. Coverall slate, goggles amber; optimis praktis.  
**Quest dan layanan:** M12

**Greeting:** "Oh! Kau tepat waktu. Lift ini berhenti lagi, dan aku butuh sepasang tangan tambahan."

| Pilihan pemain | Balasan NPC |
|---|---|
| Apa yang harus kuperiksa? | Dua breaker bertanda. Setelah keduanya siap, kita uji panel utama bersama. |
| Kau yakin mesin aman? | Belum sampai kita memeriksanya. Karena itu rutenya sudah kutandai agar kau tidak masuk ke zona berbahaya. |
| Aku kurang memahami mesin. | Tak masalah. Ikuti simbolnya saja, aku jelaskan satu per satu. |

- **Quest aktif/pengingat:** "Lihat simbol pada dua breaker. Setelah itu bawa fuse ke panel."
- **Quest selesai / awal regional completion:** "Lift bergerak! Nah, sekarang kita bisa memakai jalur yang benar."
- **Setelah M17:** "Aku menyimpan diagram relay baru agar kesalahan yang sama tidak terjadi lagi."

### N17 — Korr Slatehand

**Peran / visual / jadwal:** Mandor miner; Ore Shelf / supply. Jaket bulu, lampu helmet; pelindung kru.  
**Quest dan layanan:** S11, J04, M11 witness

**Greeting:** "Jangan masuk ke jalur tambang sembarangan. Aku tidak mau kehilangan satu pekerja lagi."

| Pilihan pemain | Balasan NPC |
|---|---|
| Apa yang bisa kubantu untuk kru? | Dua paket suplai di camp harus sampai ke klinik. Isolde sedang menunggu. |
| Aku mau belajar menambang. | Nanti setelah jalur aman, kutunjukkan node yang layak dan alat yang benar. |
| Ada berita soal kontrak kristal? | Ya. Kru diminta mengirim lebih banyak daripada biasanya. Garran menyimpan buktinya. |

- **Quest aktif/pengingat:** "Bungkusan sudah ditandai. Bawa ke klinik sebelum pulang."
- **Quest selesai / awal regional completion:** "Kru sudah menerima persediaan. Kau membantu lebih dari yang terlihat."
- **Setelah M17:** "Sekarang kita bekerja tanpa dikejar target yang berbahaya."

### N18 — Isolde Frost

**Peran / visual / jadwal:** Tabib/registrar; Warm Hearth Clinic / supply hall. Mantel putih-biru; perhatian, tenang.  
**Quest dan layanan:** S11, M13 witness

**Greeting:** "Masuklah, tapi jangan menghalangi pintu. Beberapa pekerja butuh ruang untuk beristirahat."

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku membawa suplai dari Korr. | Bagus. Letakkan sesuai daftar, setelah itu kita cek jumlahnya. |
| Bisa ceritakan soal pengiriman kristal? | Aku melihat beberapa pekerja dipindahkan diam-diam. Tanda tangannya mengarah ke observatorium. |
| Ada potion yang bisa kubeli? | Ada persediaan dasar. Pilih seperlunya, aku masih menyiapkan untuk kru. |

- **Quest aktif/pengingat:** "Satu paket masih di camp. Aku sudah meminta Korr menunggunya."
- **Quest selesai / awal regional completion:** "Semua sudah lengkap. Kau boleh kembali ke guild, jangan lupa beristirahat juga."
- **Setelah M17:** "Klinik akhirnya tidak seramai dulu. Itu kabar baik bagi seorang tabib."

## W06

### N23 — Vespera Noct

**Peran / visual / jadwal:** Keeper memorial Hollowrest; Mourning Hall / Shelter Gate. Mantel charcoal, pin lentera; lembut, tidak menakutkan.  
**Quest dan layanan:** M18, M20

**Greeting:** "Selamat datang di Hollowrest. Kami tidak meminta orang untuk melupakan yang hilang. Kami hanya menjaga agar yang hidup tetap aman."

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku mencari Vesper Quay. | Nama itu ada di buku memorial. Mari kita lihat daftar perjalanan terakhirnya. |
| Mengapa wilayah ini terasa begitu suram? | Cairnback telah lama menjadi tempat berduka. Gema Starway yang rusak membuat suasananya lebih berat. |
| Di mana aku bisa beristirahat? | Candlemarket dan shelter berada di balik gapura. Aman selama kau berada di dalam batasnya. |

- **Quest aktif/pengingat:** "Cari tiga marker memorial di jalur yang ditandai; jangan ikuti suara dari kabut."
- **Quest selesai / awal regional completion:** "Kau berhasil menenangkan gema. Sekarang nama-nama itu bisa kita bawa keluar."
- **Setelah M17:** "Ada daftar baru yang bisa keluarga baca. Kau tidak mengembalikan yang hilang, tetapi kau mengembalikan kebenaran."

### N24 — Dacre Wren

**Peran / visual / jadwal:** Watch captain; Watch Barracks / Duskfen Gate. Coat batu gelap, lentera besar; tegas, humor halus.  
**Quest dan layanan:** M19, S15, J06

**Greeting:** "Sebelum kau keluar, lihat lentera di gerbang ini. Di daerah seperti ini, satu cahaya yang jelas lebih berguna dari seratus dugaan."

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku siap memeriksa Cairnback. | Baik. Ikuti tiga marker. Jangan mendekati bayangan yang tak punya tanda. |
| Ada pekerjaan lain untuk penjaga? | Tiga lentera di causeway perlu dinyalakan kembali. Itu pekerjaan singkat. |
| Apa yang ada di tengah lembah? | Kerangka Cairnback, penjaga langit kuno. Kami membangun monumen di dekatnya, bukan di dalam tubuhnya. |

- **Quest aktif/pengingat:** "Kalau simbol lentera tidak cocok, kembali ke marker sebelumnya. Tidak perlu terburu-buru."
- **Quest selesai / awal regional completion:** "Jalur itu bisa dilalui lagi. Aku akan mengirim penjaga untuk memeriksanya."
- **Setelah M17:** "Kami masih menjaga kabut. Bedanya, sekarang orang tidak takut berjalan sampai batas kota."

### N25 — Maeve Lark

**Peran / visual / jadwal:** Echo researcher; Rune Desk / Cairnback overlook. Mantel ungu abu, recorder crystal; teliti, empatik.  
**Quest dan layanan:** M19

**Greeting:** "Kau mendengar suara itu juga? Sebelum menjawabnya, kita pastikan dulu apakah suara itu berubah ketika kita mendekat."

| Pilihan pemain | Balasan NPC |
|---|---|
| Apa itu seseorang yang masih hidup? | Belum tentu. Beberapa kristal hanya merekam suara dan mengulangnya, meski sudah bertahun-tahun. |
| Bagaimana cara membedakannya? | Periksa waktu dan pola kata. Jika keduanya persis sama, kemungkinan besar itu rekaman. |
| Aku takut mendengar rekaman itu. | Itu wajar. Kita bisa memeriksa catatannya tanpa memutar suara. |

- **Quest aktif/pengingat:** "Tiga marker akan memperlihatkan jejak pola. Bandingkan dengan buku ini."
- **Quest selesai / awal regional completion:** "Kau benar, itu gema lama. Kita bisa menyimpan pesannya tanpa memaksa suara itu terus berulang."
- **Setelah M17:** "Aku membantu Edda merawat arsip. Kini orang bisa mendengarnya jika mereka siap."

### N26 — Tavin Candle

**Peran / visual / jadwal:** Juru arsip memorial; Candlemarket / Mourning Hall. Rompi cokelat, kaca mata retak, buku nama; lembut.  
**Quest dan layanan:** S16, M20 support

**Greeting:** "Aku sedang menyusun kembali daftar nama. Tulisan lama sulit dibaca, tapi tidak ada alasan untuk menyerah."

| Pilihan pemain | Balasan NPC |
|---|---|
| Boleh aku membantu mencocokkan nama? | Tentu. Ada tiga slip yang belum kutempatkan. Satu keluarga meminta catatan pribadi. |
| Aku mencari pesan Elin. | Aku menemukan satu bagian. Akhir rekamannya masih tersimpan di Atlas. |
| Aku ingin membeli lentera. | Ada beberapa di meja. Pilih yang cahayanya nyaman untuk perjalananmu. |

- **Quest aktif/pengingat:** "Periksa cap setiap slip sebelum memasukkannya. Jangan menebak nama orang."
- **Quest selesai / awal regional completion:** "Satu nama lagi mendapat tempat yang tepat. Terima kasih."
- **Setelah M17:** "Kini arsip Vesper utuh. Aku tetap menanyakan izin keluarga sebelum membuka bagian pribadi."

## W07

### N27 — Neris Windward

**Peran / visual / jadwal:** Kapten ferry udara; Dock / Windwake Square. Mantel biru, scarf putih; optimis.  
**Quest dan layanan:** M21, M23

**Greeting:** "Selamat datang di Windwake Haven! Jangan khawatir, jalan di balik pagar cukup kokoh. Pemandangannya juga gratis."

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku datang untuk relay Starway. | Salah satu pulau kami kehilangan daya. Mari kita periksa dua anchor sebelum menarik kesimpulan. |
| Bagaimana pulau-pulau ini mengambang? | Anchor membagi beban melalui jaringan batu langit. Yang satu menjaga yang lain. |
| Aku ingin berkeliling dulu. | Silakan. Gunakan jembatan atau ferry yang sudah ditandai aman. |

- **Quest aktif/pengingat:** "Driftgarden belum stabil. Temui Luma sebelum masuk lebih jauh."
- **Quest selesai / awal regional completion:** "Ferry sudah bergerak lagi. Lihat, mereka bisa pulang tanpa mengganggu pulau lain."
- **Setelah M17:** "Kapal-kapal kami menghubungkan wilayah yang sebelumnya sulit dijangkau. Selamat berlayar, petualang."

### N28 — Luma Skylark

**Peran / visual / jadwal:** Sailmaker & anchor artisan; Workshop / Driftgarden entrance. Syal krem, jarum kain besar; ceria.  
**Quest dan layanan:** M22, S17

**Greeting:** "Kau datang untuk kain layar atau anchor? Keduanya berfungsi lebih baik kalau kita tidak menarik terlalu kuat."

| Pilihan pemain | Balasan NPC |
|---|---|
| Ajari aku tentang anchor pulau. | Kita seimbangkan beban di tiga titik. Kalau beratnya terbagi, taman tidak akan terjatuh. |
| Aku menemukan layang-layang. | Oh, itu bisa diperbaiki. Bawa dua bagiannya ke meja kerjaku. |
| Apa kau bisa membuatkan dekorasi? | Aku punya pola bintang dan awan. Pilih yang kau sukai jika bahannya tersedia. |

- **Quest aktif/pengingat:** "Cocokkan tiga bentuk dengan tanda di counterweight. Itulah pola yang sering kami pakai."
- **Quest selesai / awal regional completion:** "Lihat, pulau ini mulai stabil. Cara sederhana ternyata bisa berhasil."
- **Setelah M17:** "Aku membuat layar baru untuk perjalanan pulang ke Luminara. Aku harap kau melihatnya nanti."

### N29 — Eren Cloudstep

**Peran / visual / jadwal:** Navigator dan ferry courier; Dock / Causeway station. Vest langit, tas tag; ramah.  
**Quest dan layanan:** M22 support, S18 receive, J07

**Greeting:** "Ada paket untuk pulau sebelah? Aku bisa menjadwalkan ferry yang aman."

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku perlu jalur menuju Driftgarden. | Ambil peta ferry ini. Jangan melompat dari sisi yang tidak punya jembatan. |
| Tessa memintaku mengantar keranjang. | Bagus, penduduk dermaga menunggunya. Ini keranjang balasan untuk Tessa. |
| Aku mau kerja kurir. | Tentu. Dua tag suplai ini perlu diperiksa di tempat yang sudah terbuka. |

- **Quest aktif/pengingat:** "Berangkat lewat dock bertanda. Semua ferry yang aman ada di papan jadwal."
- **Quest selesai / awal regional completion:** "Paket sampai. Cara kerja kita sederhana karena orang saling percaya."
- **Setelah M17:** "Aku selalu mencatat kedatangan, bukan hanya keberangkatan. Tak ada lagi nama yang hilang begitu saja."

### N30 — Tessa Sunleaf

**Peran / visual / jadwal:** Orchard keeper; Sky Orchard / stall. Apron hijau, keranjang sunfruit; hangat.  
**Quest dan layanan:** S18, supplies

**Greeting:** "Selamat datang di kebun kami. Bau bunga di sini membuat udara terasa lebih ringan, bukan?"

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku ingin membantu mengantar panen. | Boleh. Bawa satu keranjang ke Eren, lalu ambil tanda terimanya. |
| Aku mau membeli buah. | Ada sunfruit segar hari ini. Bagus untuk perjalanan jika kau lapar. |
| Kebunmu pernah kehilangan pulau? | Hampir. Untungnya kami punya orang yang mau berbagi beban, bukan merebut daya. |

- **Quest aktif/pengingat:** "Eren menunggu di dock. Jangan lupa keranjang balasan."
- **Quest selesai / awal regional completion:** "Terima kasih! Aku akan membagikan hasilnya pada penduduk yang baru tiba."
- **Setelah M17:** "Kebun ini tumbuh lagi. Kau juga boleh mampir tanpa membawa tugas."

## W08

### N31 — Commander Sable Crest

**Peran / visual / jadwal:** Warden Galeshield; Gate / Workshop Hall. Coat navy, kancing tembaga; profesional dan peduli.  
**Quest dan layanan:** M24, M26

**Greeting:** "Kau tiba di tengah musim badai. Selamat datang. Selama di balik atap ini, kau aman."

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku membawa diagram Aeralis. | Bagus. Kestrel akan memeriksanya. Kita butuh cara membagi daya sebelum menghentikan pusat. |
| Apa yang membuat badai ini berbahaya? | Relay tidak lagi menyalurkan energi sebagaimana mestinya. Kami menjaga koridor aman untuk semua kru. |
| Aku harus beristirahat dulu. | Tentu. Juno menyediakan shelter di ruang sebelah. |

- **Quest aktif/pengingat:** "Periksa dua marker dengan rute yang sudah diberi tanda. Jangan memotong jalan lewat tebing."
- **Quest selesai / awal regional completion:** "Ketiga relay siap. Kau bisa menuju Skyglass dengan peluang yang lebih baik."
- **Setelah M17:** "Stasiun berfungsi normal. Tidak ada orang yang harus menunggu badai reda sendirian."

### N32 — Kestrel Coil

**Peran / visual / jadwal:** Relay engineer; workshop / Broken Conductor junction. Jacket slate, sarung tangan copper; analitis.  
**Quest dan layanan:** M25

**Greeting:** "Aku sudah membaca diagram dari Aeralis. Kali ini kita mungkin punya cara yang masuk akal."

| Pilihan pemain | Balasan NPC |
|---|---|
| Apa yang harus dilakukan? | Selaraskan tiga penanda aliran. Setelah ketiganya terhubung, kita buka vault. |
| Kenapa tidak langsung mematikan mesin pusat? | Kalau belum ada jalur pengganti, seluruh jaringan bisa padam. Kita perlu urutan yang aman. |
| Aku ingin melihat diagram dulu. | Tentu, ini skema simbolnya. Tidak perlu membaca istilah teknis yang rumit. |

- **Quest aktif/pengingat:** "Tiga simbol harus cocok dengan panel. Setelah itu, tunggu indikator stabil."
- **Quest selesai / awal regional completion:** "Bagus. Relay kita siap menanggung daya dari Atlas."
- **Setelah M17:** "Aku akan melatih teknisi lain memakai prosedur ini, agar pengetahuan tidak cuma kusimpan sendiri."

### N33 — Rin Farcloud

**Peran / visual / jadwal:** Weather observer; Signal Room / sheltered marker. Cloak kelabu dan pita langit; kalem.  
**Quest dan layanan:** S19, J08

**Greeting:** "Dengar angin itu? Kita belajar kapan harus maju dan kapan harus menunggu."

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku ingin membantu prakiraan cuaca. | Dua marker dekat rute aman butuh pemeriksaan. Bawa hasilnya ke sini. |
| Apa aku harus menghadapi petir? | Tidak. Gunakan koridor bertanda, dan hindari area yang ditandai sebagai hazard. |
| Aku mau melihat kondisi perjalanan. | Ini papan cuaca. Statusnya tidak menggantikan tanda bahaya di lapangan, tapi cukup untuk persiapan. |

- **Quest aktif/pengingat:** "Catat simbol pada marker, jangan hanya memperhatikan warnanya."
- **Quest selesai / awal regional completion:** "Bagus. Sekarang kru punya peringatan yang lebih jelas."
- **Setelah M17:** "Awan mulai terbuka. Akhirnya kami bisa melihat Skyglass lebih dari beberapa detik."

### N34 — Juno Hearthrain

**Peran / visual / jadwal:** Shelter keeper; shelter / warehouse. Coat hangat, scarf kuning; perhatian.  
**Quest dan layanan:** S20, supplies

**Greeting:** "Suhu di luar cukup dingin. Keringkan pakaianmu dulu, lalu kita bisa berbicara."

| Pilihan pemain | Balasan NPC |
|---|---|
| Ada yang membutuhkan suplai? | Ya. Dua paket di gudang dan satu di jalur aman belum sampai. |
| Bolehkah aku membeli perlengkapan? | Silakan. Aku simpan beberapa barang kering untuk petualang. |
| Bagaimana kabar orang-orang di stasiun? | Mereka lelah, tapi kami menjaga satu sama lain. Itu yang membuat tempat ini tetap berdiri. |

- **Quest aktif/pengingat:** "Cek label paket, lalu letakkan di meja shelter."
- **Quest selesai / awal regional completion:** "Semua persediaan lengkap. Malam ini lebih banyak orang bisa tidur dengan nyaman."
- **Setelah M17:** "Kami tetap membuka shelter. Cuaca tenang bukan berarti tidak ada orang yang membutuhkan tempat pulang."

## W05

### N19 — Arielle Starward

**Peran / visual / jadwal:** Warden refuge; Gate / memorial. Coat midnight, pin lensa; bertanggung jawab.  
**Quest dan layanan:** M14, M16, M17, J05

**Greeting:** "Kau berhasil sampai ke sini. Di belakang kita ada banyak orang yang kehilangan jalan pulang. Kita harus bertindak hati-hati."

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku punya bukti dari seluruh wilayah. | Bagus. Serahkan salinan ke Edda. Kita akan menjaga bukti dan orang-orang yang terlibat. |
| Apakah Caelen masih bisa diajak bicara? | Aku berharap begitu. Tapi kita tetap harus menghentikan mesin jika ia menolak. |
| Aku harus bersiap sebelum masuk. | Tidak terburu-buru. Gunakan fasilitas refuge dan pastikan quest relay selesai. |

- **Quest aktif/pengingat:** "Temui Soren di stasiun lensa; ia akan menjelaskan jalur ke Atlas."
- **Quest selesai / awal regional completion:** "Kau menghentikan mesin tanpa memutus jaringan. Itu keputusan yang sulit, dan kau melakukannya dengan baik."
- **Setelah M17:** "Kesaksian Caelen sedang diperiksa guild. Kami akan membantu wilayah terdampak, bukan mengubur kesalahannya."

### N20 — Soren Prismwright

**Peran / visual / jadwal:** Mekanik lensa; Lens Station / workshop. Rompi lavender, monocle; menyesali keterlibatannya.  
**Quest dan layanan:** M15, S12

**Greeting:** "Aku tahu apa yang sedang kita hadapi. Dulu aku membantu membangun alat itu, sebelum tahu untuk apa ia benar-benar digunakan."

| Pilihan pemain | Balasan NPC |
|---|---|
| Mengapa tidak menghentikannya sejak awal? | Aku mengirim peringatan, tapi tidak punya cukup bukti. Seharusnya aku berbuat lebih banyak. |
| Bisakah kita memulihkan jaringan? | Bisa. Empat fragmen mengatur jalur; tiga relay memberi kapasitas agar semuanya tetap stabil. |
| Aku perlu memperbaiki alat lensa. | Ada dua shard yang bisa dipakai. Setelah itu kita uji lensanya bersama. |

- **Quest aktif/pengingat:** "Selaraskan tiga lensa; pastikan semua relay menunjukkan indikator siap."
- **Quest selesai / awal regional completion:** "Jembatan terbuka. Kali ini kita menggunakan pengetahuan itu untuk melindungi orang."
- **Setelah M17:** "Aku menyerahkan seluruh diagram ke guild. Pengetahuan tentang Starway harus bisa diperiksa, bukan disembunyikan."

### N21 — Edda Vale

**Peran / visual / jadwal:** Arsiparis pengungsi; Archive Shelter / memorial. Mantel krem, buku biru; bijaksana.  
**Quest dan layanan:** S13, S14, M17

**Greeting:** "Ada banyak cerita di buku ini. Sebagian sudah selesai, sebagian masih ditulis. Apa yang kau cari?"

| Pilihan pemain | Balasan NPC |
|---|---|
| Aku ingin membaca kisah Vesper Quay. | Aku bisa menunjukkan laporan perjalanan dan kesaksian yang sudah diizinkan untuk dibaca. |
| Bagaimana aku bisa membantu memorial? | Cocokkan tiga memo dengan daftar. Jangan menebak jika ada nama yang kurang jelas. |
| Aku ingin mengenang seseorang. | Kau boleh menulis catatan pribadi. Tidak semua kehilangan harus diceritakan kepada semua orang. |

- **Quest aktif/pengingat:** "Periksa nama dan izin keluarga. Kita ingin mereka dihormati."
- **Quest selesai / awal regional completion:** "Catatan itu sudah tersimpan. Keluarga akan mendapat salinan yang benar."
- **Setelah M17:** "Surat dari hub mulai tiba lagi. Sedikit demi sedikit, kita membangun kehidupan yang baru."

### N22 — Archivist Caelen

**Peran / visual / jadwal:** Arsiparis antagonis; observatorium; setelah ending archive terawasi. Coat biru pudar, pin kompas retak; terobsesi lalu sadar tanggung jawab.  
**Quest dan layanan:** M16, M17. Caelen adalah antagonis perantara dan ilmuwan yang dimanipulasi Avarn, tetap bertanggung jawab atas perbuatannya.

**Greeting:** "Kau datang dengan semua fragmen itu. Kau tidak tahu seberapa dekat aku untuk menemukan mereka."

| Pilihan pemain | Balasan NPC |
|---|---|
| Caelen, suara itu rekaman. | Tidak. Aku mendengarnya setiap malam... Tapi kalau bukti ini benar, aku harus melihatnya sekali lagi. |
| Jaringanmu menyakiti warga lain. | Aku tahu ada gangguan. Aku meyakinkan diriku itu sementara. Ternyata aku membiarkan banyak orang menanggungnya. |
| Aku mau mendengar alasanmu. | Vesper hilang. Alia ada di sana. Aku membuat mesin ini karena aku tidak sanggup menerima bahwa aku mungkin tidak akan melihatnya lagi. Avarn berjanji ada jalan untuk membawa mereka kembali. |

- **Quest aktif/pengingat:** "Avarn sudah melewati segelnya. Aku akan menjaga relay dengan Soren. Hentikan dia; aku tidak akan membiarkannya mengambil jalur yang lain."
- **Quest selesai / awal regional completion:** "Avarn sudah kalah. Aku tidak bisa memutar ulang hari itu. Aku akan menutup proyeksi dan menyerahkan catatanku."
- **Setelah M17:** "Aku masih memikirkan Alia. Bedanya, sekarang aku tidak akan meminta dunia berhenti hanya karena aku kehilangan seseorang."

### N35 — Avarn, the First Warden

**Peran / visual / lokasi:** Antagonis legendaris, pendiri jalur kuno yang menjadi tiran. Armor indigo berlapis, wajah terlihat, mahkota cincin kompas retak dan bilah Terminus. Proyeksi singkat dari jaringan W04/W06/W08; tubuh asli baru hadir di D05 Atlas Spire setelah segel melemah. Tidak ada merchant/quest hub. 
**Quest:** M16 konfrontasi/B05 final boss, M17 kekalahannya telah selesai; ia tidak bisa ditemukan sebagai NPC bebas atau dibangkitkan melalui postgame.

**Foreshadow W04 (proyeksi):** "Satu jalan. Satu kehendak. Semua akan sampai jika mereka mengikuti arahku."
**Greeting sebelum duel:** "Aku membuka jalan pertama di dunia ini. Aku membangun peradaban yang saling terhubung. Sekarang kalian datang untuk mengambilnya dariku?"

| Pilihan pemain | Balasan Avarn |
|---|---|
| Orang tidak membutuhkan izinmu untuk pulang. | Kalau kau percaya itu, buktikan bahwa kau sanggup menjaga jalan-jalan tersebut tanpa aku. |
| Kau menggunakan kehilangan orang lain demi kuasamu. | Mereka menginginkan sebuah harapan. Aku memberi mereka sesuatu untuk dikejar, dan mereka membuka pintuku. |
| Aku datang untuk menghentikanmu, bukan berunding. | Bagus. Aku sudah lama menunggu seseorang yang berani menantang kehendakku. |

- **Fase I (combat bark, tidak mengunci kontrol):** "Perhatikan bilahku. Kau hanya punya satu kesempatan membaca gerakannya."
- **Fase II (transisi singkat):** "Tidak ada perjalanan tanpa izin. Semua jalan akan kembali kepadaku."
- **Fase III:** "Kau pikir harapan saja cukup? Mari lihat seberapa jauh kau bisa melangkah!"
- **Defeat:** "Kau akan kehilangan seseorang lagi. Lalu kau akan mengerti." Respons akhir player di M16.
- **Postgame:** tidak ada NPC layanan Avarn. Ia kalah, disegel tanpa otoritas. Hanya catatan Edda dan rekonstruksi archive trial dapat mengulang dialog combat, bukan kesadaran atau kemunculan fisik baru.

## State yang mempengaruhi respons tambahan

| Flag | Trigger | Teks tambahan |
|---|---|---|
| origin_tone | M01 | N01 "Masih ingin melihat dunia?" (wanderer) atau "Pekerjaanmu sekarang benar-benar membawa dampak." (work) |
| rowan_tag | S01 | N02 di M17 "Kau masih ingat tanda kompas kecil yang dulu kaubawa? Itu milik Elin." |
| liora_letter | S04 | N06 di M17 "Surat lama yang kaubawa dulu akan kusimpan bersama pesan terakhirnya." |
| ledger_disposition | S06 | N07 "Pelanggan sudah diberi ganti rugi." atau "Suplai tambahan sudah sampai ke gudang." |
| letter_tone | M19 | N02 merespons surat awal sesuai Story Walkthrough |
| final_tone | M17 | N22 greeting: compassion "Aku masih belajar untuk berhenti menunggu."; accountability "Aku menyerahkan semua catatanku, termasuk kesalahanku."; remembrance "Aku ingat mereka tanpa menjalankan kembali mesin." |
| memorial | M17 | N21 "Pesan pribadi sudah kukirim kepada keluarga." atau "Daftar nama yang disetujui sudah kami pasang di memorial." |

Flag tidak menentukan damage, gear power, boss drop atau akses main quest. Player dapat memilih tanpa rasa takut akan kehilangan build. Pilihan dialog NPC berfungsi sebagai konteks dan ekspresi persona; perubahan lokal dinyatakan eksplisit pada quest (tidak menyiratkan dunia bercabang penuh).
