# Arcane Vale v0.4 — Narrative Campaign Screenplay
## Beyond the Horizon

**Draft screenplay original · 30 Desember 2026.** Dokumen ini adalah cerita yang benar-benar akan terlihat/didengar pemain di game, bukan ensiklopedia yang harus dibaca dari GitHub. Ditulis sebagai narasi perjalanan + dialog, dengan trigger gameplay. Tidak mengubah urutan quest, boss, region, atau ending v0.3. Nama quest, ID, reward dan detail combat yang belum disebut mengikuti [Story Walkthrough v0.3](../v0.3/STORY_WALKTHROUGH.md) dan [Boss Encounters v0.3](../v0.3/BOSS_ENCOUNTERS.md). Dialog lengkap NPC umum ada di [NPC Dialogues v0.3](../v0.3/NPC_DIALOGUES.md); jika ada variasi konflik, script perjalanan v0.4 digunakan pada event main story. [Boss Story Scenes](BOSS_STORY_SCENES.md) wajib disertakan pada encounter terkait, bukan lampiran lore saja. Semua ucapan ditulis dalam bahasa sehari-hari yang sopan; kata "kau" digunakan oleh orang yang akrab dengan pemain.

## Cara menyampaikan cerita tanpa mengorbankan combat

**Narator:** suara narator netral opsional, maksimal 1–2 kalimat saat pembukaan/masuk wilayah, akhir chapter dan epilog. Teks yang sama muncul sebagai subtitle/kartu jurnal bahkan jika tanpa voice acting. Narator hanya menggambarkan fakta yang pemain sudah lihat; jangan membocorkan misteri atau menjelaskan sesuatu yang belum diketahui. Narasi dalam paragraf adalah arahan sutradara untuk lingkungan, kamera dan aksi; hanya kalimat diberi label "Narator", "NPC", "Echo", "Journal" atau "Objective" yang memang tampil ke player. Semua info penting disampaikan di dialog wajib atau interaksi quest, sekaligus dicatat otomatis dalam jurnal yang bisa dibaca kapan saja. Jangan tampilkan teks paragraf panjang sekaligus.

**Tempo scene:** narasi awal saat pemain dapat berjalan, tidak terus-menerus mengunci kamera. Mayoritas percakapan muncul di safe zone, sebelum arena, checkpoint, atau setelah encounter. Boss punya opening, satu atau dua bark fase saat pemain sudah bergerak, dan post-fight singkat. Jangan membuat pemain membaca sambil harus menghindari serangan. Semua dialog utama skip-able, jurnal menyimpan ringkasan dan clue secara otomatis; retry boss tidak memutar ulang cutscene. Dialog player bisa dipilih tanpa mengubah akses main quest; pilihan berbeda menghasilkan respons dan callback jika relevan. Combat tetap fokus, puzzle/investigasi singkat memecah ritme. 

**Peta perjalanan:** Luminara → Eldermarch → Sylvanreach → Ironpeak → Mournbone Reach → Aeralis → Tempest Crown → Skyglass Vale → pulang Luminara. 26 main quest. Narasi berikut menggunakan [scene ID] dan [quest ID] untuk implementasi. M14–M17 sengaja tetap ID asli walau tampil terakhir.

**Landasan cerita:** Starway menghubungkan delapan menara dan kota. Empat Route Fragment F01–04 adalah kunci konfigurasi; tiga relay R06–08 menyebarkan beban; Atlas Spire pusat jaringan. Vesper Quay hancur ketika Avarn memperparah bencana resonansi; navigator Elin dan teknisi Alia hilang. Caelen menggunakan Echo Loom (alat rekam sejarah, bukan alat menghidupkan orang) karena ditipu Avarn. Avarn masih hidup dalam stasis terkunci dan ingin merebut jaringan. Pemain memulihkan simpul, mendapat bukti, mengalahkan Avarn langsung, lalu Caelen dan Rowan menerima kehilangan. Tidak ada info alur yang hanya terdapat di bagian ini; semuanya disampaikan kembali pada scene explicit di bawah.

---

# CHAPTER I — Signals in the Salt (W01 Luminara Coast)

### SC-01 / M01 — A New Horizon

Ombak pagi menghantam pelan tiang Arrival Pier. Di kejauhan, Lanternspire berdiri di antara rumah-rumah pelabuhan, cahayanya berkedip dengan pola yang tak biasa. Seorang veteran berdiam di ujung dermaga, mengawasi lautan bahkan ketika kapal-kapal nelayan mulai merapat. Di sampingnya, sebuah papan mencatat nama kapal yang belum pulang.

**Narator:** "Di Luminara, semua perjalanan dimulai dengan satu harapan: suatu hari, bisa pulang."

Kontrol diberikan begitu kaki pemain menyentuh dermaga. Ikuti papan guild melewati pasar; Mira menyapa dari Guild Plaza. Seorang porter mengeluh bahwa barang dari Eldermarch belum tiba, tetapi pasar masih hidup. Mira menyodorkan kompas kosong berukir delapan titik dan formulir guild.

**Mira:** "Selamat datang! Panggil aku Mira. Kau datang untuk pekerjaan atau ingin melihat dunia?"
- **Pemain:** "Aku ingin melihat dunia." → **Mira:** "Bagus. Kompas ini akan mencatat tempat yang kau kunjungi, bukan sekadar arah mata angin."
- **Pemain:** "Aku mencari pekerjaan." → **Mira:** "Kami punya pekerjaan untuk orang yang mau belajar. Jangan khawatir, upahmu tercatat."
**Mira:** "Starway adalah jalur kuno yang menghubungkan kota-kota. Belakangan, beberapa gerbangnya berhenti bekerja. Kapal dan kurir hilang di tengah perjalanan. Guild sedang mencari sebabnya. Sebelum pergi ke pantai, temui Captain Rowan di halaman latihan. Pilih senjata yang nyaman untukmu."

**Objective:** Daftar guild, pilih starter Sword & Shield atau Staff, temui Rowan. Badge dan kompas masuk journal; flag origin_tone sesuai pilihan; M02.

### SC-02 / M02 — The First Step

Halaman latihan berbau kayu dan garam. Rowan menurunkan topinya dan menunjuk dummy bergores. Ia tidak memberi pidato soal keberanian. Ia meminta pemain melihat bagaimana musuh berancang-ancang sebelum menyerang. Latihan light/heavy, dodge, dan block/parry untuk senjata yang mendukung berlangsung singkat.

**Rowan:** "Lihat bahu lawan, bukan cuma bilahnya. Kalau kau panik, kau akan kehabisan tenaga."
- "Aku akan belajar membaca gerakannya." → "Bagus. Bertarung itu memilih waktu yang tepat."
- "Kalau aku gagal?" → "Bangun lagi. Halaman ini tempat untuk melakukan kesalahan."

Rowan menugaskan pemeriksaan Broken Pier. Di luar kota, Sandscuttler menghalangi pasir dangkal; Brine Wisp menyerang dari kejauhan. Kalahkan encounter, lalu inspeksi tag kapal di antara puing. Tag itu memiliki tanda kompas kecil yang digores tangan. Kembalilah ke Rowan. Ketika melihat ukirannya, ekspresi Rowan berubah.

**Pemain:** "Kau mengenali tanda ini?"
**Rowan:** "Sepertinya... ya. Ada seorang navigator yang selalu menandai barangnya begini. Aku belum tahu apakah ini miliknya. Jangan anggap itu kabar pasti. Bawa laporanmu ke Ilyas. Mercusuar juga berkedip sejak serpihan itu ditemukan."

**Journal otomatis:** "Rowan mengenali ukiran kompas, tetapi identitasnya belum pasti. Ilyas memeriksa gangguan Lanternspire." M03 terbuka. S01 opsional menjelaskan hubungan lebih dekat; main story akan tetap menjelaskannya kelak.

### SC-03 / M03 — The Lighthouse That Forgot

Ilyas membentangkan peta pantai. Tiga garis dari mercusuar seharusnya sejajar, tetapi kini selalu bertemu di titik yang salah. Ia menempelkan penanda pada peta, meminta pemain memeriksa dua marker pesisir. Satu jalur dijaga Reefbound Marauder; pemain menembus pertahanannya dengan heavy/stagger atau flank.

**Ilyas:** "Lampunya masih utuh. Yang rusak justru irama energinya. Kalau kau lihat tiga simbol ini di pantai, cocokkan dengan urutan cahaya, bukan warnanya saja."
Pemain menyelesaikan puzzle bentuk singkat. Saat simbol cocok, buku log menampilkan cap aneh: cincin kompas terbelah seperti mahkota retak.

- "Ada yang mengubah aliran ini?" → **Ilyas:** "Pola ini terlalu teratur untuk kebetulan, tetapi kita belum tahu siapa."
- "Mungkin kerusakan lama?" → **Ilyas:** "Bisa jadi. Arsip lama menyimpan konfigurasi aslinya. Dari sana kita bisa membandingkan."

**Ilyas:** "Sunken Archive dulunya tempat para pelaut menyimpan jalur. Penjaganya belum menerima catatan baru. Fragmen rute pertama mungkin masih tersimpan di sana."

**Journal C01:** "Denyut Starway berubah secara teratur. Tanda mahkota kompas terbelah belum dikenali; arsip menyimpan pola asli." D01/M04 unlocked.

### SC-04 / M04 — Echoes Under the Tide

Sunken Archive berdengung seperti mercusuar yang terbenam. Patung pelaut menghadap ke sebuah rak kosong bertuliskan "Kedatangan". Di ruang pertama, common enemies menjaga jalan; setelah menang, player memutar katup tiga simbol untuk mengeringkan jalur ke ruang arsip. Di dinding, ukiran menunjukkan bagaimana penjaga dahulu mencatat setiap nama yang tiba. 

**Ilyas via kompas (teks/radio):** "Penjaga itu pernah menjaga keselamatan pelaut. Sekarang sistemnya mengira semua orang yang masuk belum terdaftar. Kau harus melewatinya untuk mencapai inti."

**Arena:** jalankan B01 Tidebound Sentinel dengan opening/phase/defeat di [Boss Story Scenes](BOSS_STORY_SCENES.md#b01--tidebound-sentinel). Player menang lewat combat, bukan sekadar puzzle.

Inti berhenti bergetar dan ruang terbuka. F01 memancarkan cahaya kompas. Sebuah log muncul di meja baca: *Vesper Quay — keberangkatan tercatat. Kedatangan tidak tercatat.* Cap mahkota retak sama dengan yang di pesisir. 
**Ilyas:** "Nama ini dulu ada di peta. Sekarang, peta lama pun hanya menunjukkan garis putus-putus."
- "Kita cari tahu siapa yang belum pulang." → "Aku setuju. Setiap garis di peta pernah membawa seseorang."
- "Pulihkan jalur lain dulu." → "Ya. Lebih banyak kota mungkin punya bukti."

Saat kembali ke Luminara, Lanternspire menyala stabil. Kapal nelayan kecil merapat; Rowan mengangkat pandangan dan tersenyum tipis. Bukan kapal yang ia tunggu.
**Rowan:** "Malam ini, setidaknya ada orang yang pulang."
**Mira:** "Fragmen itu membuka jalur ke Eldermarch. Mereka butuh kiriman dan bantuan guild. Kau siap melanjutkan?"

**Narator:** "Satu cahaya kembali. Masih ada jalan yang belum ditemukan."
F01 + Tideforged, C01 tersimpan, W02 unlock saat shipped. Jika belum rilis, chapter complete dan teaser Eldermarch; tidak ada incomplete promise.

---

# CHAPTER II — Roads Without End (W02 Eldermarch)

### SC-05 / M05 — Crossroads Closed

Pemain keluar dari Starway Pavilion dan melihat kincir Triplewind Tower berputar di atas ladang keemasan. Di Crossroads Market, beberapa kios tutup, sementara Pippa membagikan persediaan kepada warga. Selene sedang menenangkan dua pedagang yang memperdebatkan kiriman.

**Narator:** "Jalan yang menghilang tidak hanya menelan jarak. Ia menghentikan kehidupan orang-orang yang saling bergantung."

**Selene:** "Kiriman dari tiga desa tak sampai. Warga mengira pedagang menimbun barang, tetapi cap pada kiriman terakhir tidak cocok. Tobin sedang mencoba menemukan rute."
- "Aku akan memeriksa catatannya." → "Ambil dua label kargo di jalur luar kota. Bandingkan dengan ledger ini."
- "Bagaimana dengan orang yang kekurangan makanan?" → "Pippa membagi yang tersisa. Membuka jalan adalah cara terbaik menolong mereka untuk jangka panjang."

Di luar, bandit dan Dustling menghadang area survey. Lawan campuran jarak dekat dan jauh, periksa dua label setelah clear. Salah satu paket lama berasal dari Vesper dan telah dicap ulang; simbol otoritas kuno mirip mahkota patah. Selene menunjuk Roadmarker Camp.

**Selene:** "Cap ini bukan milik guild atau pedagang. Tobin mungkin tahu rambu mana yang berubah. Coba cari dia, dan jangan jauh dari penanda."
**Surat Rowan (kompas/journal):** "Jangan buru-buru. Makan yang benar. Kita tidak menyelamatkan siapa pun dengan lupa menjaga diri."
Objective M06; clue label tercatat.

### SC-06 / M06 — A Road That Repeats

Tiga rambu dekat Crossroads Bridge menunjuk ke arah yang terlihat masuk akal, tetapi jejak roda yang sama tampak berulang. Tobin duduk dengan satchel di samping batu, menghitung tanda kapur. 
**Tobin:** "Aku sudah melewati batu ini tiga kali. Aku tahu kedengarannya aneh, tapi tanda yang kubuat tadi masih ada di sini."
- "Kita ikuti jejak, bukan papan." → "Benar. Jejak roda tidak berubah."
- "Tenang. Kau tidak sendirian." → "Terima kasih. Sekarang aku bisa fokus lagi."

Pemain mempertahankan rute dari Roadbarrow Automaton, bergerak ke samping saat charge, lalu mencocokkan tiga cap perjalanan dengan tanda asli. Bukan mengejar kurir dalam AI escort; Tobin berada di safe pocket dan memberi arahan. Paket untuk pengungsi ditemukan pada titik akhir. 
**Tobin:** "Lihat! Rambu yang benar mengarah ke waystation lama. Kalau gerbang itu yang mengulang perjalanan, kita harus membuka jalurnya."
**Journal C02:** "Otoritas kuno membelokkan rute secara sengaja. Waystation tua adalah sumber loop." D02 → M07.

### SC-07 / M07 — Break the Toll

Di Broken Waystation, rambu-rambu miring mengarah ke tiga gerbang yang masing-masing berkedip. Ruang pertama menghadirkan bandit/Dustling, lalu puzzle orientasi tiga simbol membuka ruang pengawal. Sebuah prasasti di gerbang tertulis: *Setiap musafir berhak lewat.* Perintah baru di dial bertabrakan dengan prasasti lama.

Gunakan scene B02; Hollow Tollkeeper berpindah gerbang, tetapi tanda tujuan selalu memberi kesempatan membaca serangan. Setelah menang, seal otoritas yang dipalsukan mengendur. 
**Tobin (kompas):** "Capnya berubah lagi. Aku bisa melihat tujuan yang benar dari sini!"
**Selene (debrief hub):** "Barang tiba. Orang-orang bisa saling bertemu lagi. Namun orang yang mengubah cap ini tahu betul cara kerja jaringan."
- "Jadi ini bukan kecelakaan." → "Catatan itu menguatkan dugaanmu. Kita masih harus menemukan pelakunya."
- "Bisa jadi percobaan gagal." → "Mungkin. Tetapi warga menanggung akibatnya, jadi kita tetap perlu menghentikannya."

F02 + Roadwarden. Kurir dan keranjang kembali berjalan; satu kios membuka tirai, Pippa menawarkan makanan kepada Tobin. 
**Ilyas (kompas):** "Garis energi berikutnya mengarah ke pohon Heartroot di Sylvanreach. Jika cap ini memengaruhi akar, warga di sana butuh pertolongan."
W03 unlock. Mira mengirim kabar ikan dari Luminara kembali dijual di pasar.

---

# CHAPTER III — The Roots Remember (W03 Sylvanreach)

### SC-08 / M08 — A Heart in Silence

Dari sela kanopi hijau, Living Belfry terlihat seperti menara yang tumbuh hidup. Bunga-bunganya tertutup, dan cahaya di akar memudar. Elder Yara menyambut pemain, sementara Oru mengintip dari balik batu.

**Narator:** "Di Heartroot, bahkan pohon menyimpan sejarah. Tetapi sesuatu telah membuatnya hampir kehilangan suara."
**Yara:** "Akar ini tidak sakit karena umur. Daya ditarik keluar, seperti sungai yang dipaksa mengalir ke tempat lain. Bantu kami memeriksanya."

Pemain mempertahankan dua akar dari Mossling yang resah. Setelah clear, inspeksi dua jejak aliran. Yara menunjukkan tablet cerita Warden dan batu yang mengulang satu nada upacara.
**Yara:** "Dulu First Warden membuka jalan bagi semua orang. Kemudian, ia mencoba menentukan siapa yang boleh melewatinya. Para penjaga lain menghentikannya. Batu ini menyimpan suara para penjaga, tapi dengarkan: suaranya selalu sama."
- "Jadi kenangan bisa bertahan tanpa orangnya?" → "Benar. Suara itu kenangan, bukan kehidupan."
- "Apa akar bisa disembuhkan?" → "Bisa, jika alirannya dikembalikan. Kita tidak perlu merampas daya dari tempat lain."
**Journal C03:** "Daya akar ditarik ke luar. Starway merekam gema; rekaman bukan kesadaran. Legenda First Warden berakhir karena ia ingin mengendalikan semua jalur." M09.

### SC-09 / M09 — Wisps at the Stones

Fenrick menandai jalur Moonfern Wood. Thornback Boar mengawali charge, Spore Sprite memaksa pemain reposisi, sementara Mossling menekan dari dekat. Pemain bergerak menuju Singing Stones; setelah encounter, Oru menunjuk urutan tanda di tiga batu dan melompat kecil.

**Fenrick:** "Dia biasanya menghindari kami. Hari ini dia seperti ingin menunjukkan jalan."
- "Kita ikuti Oru." → "Baik. Aku tandai jalan pulang supaya kita tetap tahu arah."
- "Periksa jejak dulu." → "Lihat akar kecil itu; semua menuju batu yang paling tua."
**Oru:** [bunyi pendek, menunjuk bentuk daun, spiral, bintang; subtitle/journal menerjemahkan maksud tanpa menjadikannya manusia].
Pemain mencocokkan tiga rune berdasarkan ukiran dan petunjuk visual, tidak wajib mengandalkan audio. Pintu akar membuka jalur Rootbound Hollow.
**Fenrick:** "Colossus menjaga akar sejak awal desa. Jika ia menyerang, ingat bahwa ia mencoba melindunginya. Kalahkan resonansi yang mengikatnya."
M10 unlocked.

### SC-10 / M10 — Rootbound Promise

Di chamber akar, tanaman menggulung karena aliran terbalik. Setelah encounter dan rune singkat, Verdant Colossus mengangkat lengan seperti menahan sesuatu yang tak terlihat. Oru terdengar dari safe threshold (tidak ikut terkena damage). Main boss B03 memakai root, branch sweep dan spora; scene lengkap di boss script.

Setelah pemain menaklukkannya, akar pengikat mengendur. Colossus membuka telapak tangan dan menurunkan tubuhnya. Oru mendekat setelah arena aman, menyentuh cabang yang kembali berbunga.
**Yara:** "Kau tidak menghancurkan penjaga kami. Kau membebaskannya. Diagram ini dulu dipakai para Warden untuk menyeimbangkan daya antarsimpul."
- "Kita bisa memakai cara yang sama di wilayah lain." → "Jika bukti mendukungnya, ya."
- "Kalau kita salah, wilayah lain akan terkena dampaknya." → "Itulah mengapa kita membawa bukti, bukan hanya keberanian."

F03 + Heartroot. Living Belfry berbunga kembali, ukiran mengonfirmasi bahwa Warden yang menolak kebebasan rute pernah disegel. Aliran diagram menunjuk gunung Ironpeak.
**Surat Rowan:** "Aku menemukan ukiran yang sama di rumah. Namanya Elin, putriku. Dulu dia navigator kapal bantuan. Kalau kau mendapat kabar, tulis padaku. Tak perlu memberi janji."
**Narator:** "Sekarang perjalanan itu bukan lagi sekadar memperbaiki peta."
W04 unlock.

---

# CHAPTER IV — Fire Beneath the Snow (W04 Ironpeak)

### SC-11 / M11 — The Cold Forge

Lampu tungku Hammerhold terasa hangat di tengah salju. Namun beberapa forge mati dan pekerja menunggu di klinik. Garran menolak pesanan baru sebelum kru selamat.
**Garran:** "Kristal yang seharusnya menyalakan alat keselamatan tambang dikirim ke pembeli lain. Kru dipaksa mempercepat pengiriman. Aku tidak mau membuat sesuatu yang membahayakan mereka."
- "Boleh kulihat kontrak aslinya?" → "Ada salinan di Supply Hall dan dua label di jalur kargo."
- "Kita utamakan keselamatan kru." → "Isolde sedang merawat pekerja. Kita harus hentikan sumber gangguan."

Temui Korr dan Isolde. Isolde menyerahkan daftar kru serta tanda tangan sebagian; Korr menunjukkan ore shelf. Player berhadapan Rusted Hauler dan Cinder Wisp, membaca armor dan ranged pressure, lalu mengumpulkan dua label. Nama "Caelen" dan tujuan "Atlas Engine" muncul; logo mahkota patah kembali terlihat.
**Isolde:** "Aku pernah melihat pengiriman kristal seperti ini. Mereka menyebut observatorium di langit. Kalau alat itu memang memerlukan energi sebesar ini, seseorang harus menjelaskan untuk apa."
C04 tersimpan, M12.

### SC-12 / M12 — The Last Tram

Ada memperlihatkan lift berhenti di tengah jalur. Tidak ada teknisi yang dapat mencapai pendingin tambang. 
**Ada:** "Kita perlu membuka jalur aman dulu, bukan memaksa mesin bekerja semakin keras. Dua breaker bertanda dan satu fuse cadangan. Setelah itu lift akan turun."
- "Beri tahu urutannya." → "Keduanya ditandai di jurnal. Panel utama terakhir."
- "Bagaimana jika kembali rusak?" → "Rute keluar selalu terbuka. Kita uji satu demi satu."

Di breaker kedua pemain menghadapi relay patrol. Setelah menang, aktifkan simbol mekanis fiksi, ambil fuse, dan perbaiki lift. Kamera singkat menampilkan rel kembali bergerak. Ada dan kru tidak hadir sebagai NPC escort; player membuka shortcut sendiri.
**Ada:** "Bagus. Aku bisa mengirim kru setelah guardian tambang berhenti. Masuklah ke Emberdeep, aktifkan pendinginnya, lalu hadapi Warden. Jangan lupa gunakan jalur yang sudah kau buka untuk kembali."
M13 / D04 unlock.

### SC-13 / M13 — Furnace of Echoes

Emberdeep memerah. Jalur panas berpola jelas, dua unit pendingin bisa diperbaiki sebelum pertarungan. Di depan ruang furnace ada mural pekerja dan cap Grand Forge; mesin yang sama dulu mengantar kru pulang dengan selamat. Main boss B04 Furnace Warden memperlihatkan hammer dan ventilasi, pemain memanfaatkan recovery.

Begitu guardian berhenti, lampu keselamatan kembali hijau. Terminal menampilkan F04, manifest Caelen, dan peta relay Vesper yang telah ditutup. Tiba-tiba bayangan mahkota retak muncul di layar.
**Proyeksi (Avarn, belum disebut namanya):** "Satu jalan. Satu kehendak. Semua akan sampai jika mereka mengikuti arahku."
Bayangan padam; bukan serangan tambahan. Garran dan Isolde melihat log setelah kembali.
**Garran:** "Cap lama itu bukan milik forge. Nama Caelen jelas di sini. Apa kau menemukan alasan mengapa ia mengumpulkan kristal?"
- "Belum. Aku akan mengikuti bukti." → "Bagus. Jangan menuduh lebih dari apa yang kau tahu."
- "Aku harus menghentikan mesin itu." → "Hentikan, tapi jangan sampai jalan yang masih dibutuhkan ikut hancur."
**Isolde:** "Di daftar ini ada Vesper Quay. Pengiriman menuju kawasan memorial Mournbone menyimpan salinan perjalanan lama. Mungkin mereka tahu apa yang disembunyikan."
F04 + Embersteel; C05, W06. W05 belum dapat ditembus karena relay mati. Empat titik pusat sudah tercatat, tetapi kompas menunjukkan tiga relay luar masih gelap. 
**Narator:** "Empat jalan telah pulih. Di balik nama Caelen, masih ada bayangan yang belum dikenal."

---

# CHAPTER V — Where the Names Remain (W06 Mournbone Reach)

### SC-14 / M18 — The City of Candlelight

Kabut menutupi rawa kelabu. Dari jalan menuju Hollowrest, tulang belulang Cairnback tampak seperti jembatan raksasa di tengah lembah. Ossuary Spire berdiri di antara rusuknya, loncengnya berbunyi sekali. Di balik gerbang kota, lentera amber menyala hangat; penduduk masih berdagang, menjaga satu sama lain, dan menyambut pelan seorang pendatang.

**Narator:** "Tidak semua tempat yang sunyi kehilangan kehidupan. Di Hollowrest, orang-orang menjaga nama mereka yang tak bisa pulang."

Vespera membawa pemain ke Mourning Hall. Di salah satu daftar, nama Vesper Quay telah dicoret dari rute, tetapi buku penumpang masih tersimpan. Dua lentera bernama menyala, sementara kristal mengulang suara: "Masih ada yang menungguku." 
**Vespera:** "Cairnback adalah makhluk penjaga jalur langit purba. Tulang itu sudah lama beristirahat. Kami membangun monumen di dekatnya untuk para musafir yang hilang. Kalau kau mendengar suara dari kabut, jangan langsung menganggap mereka masih hidup."
- "Aku mencari Vesper Quay." → "Ada salinan daftar perjalanan di hall dan marker luar. Maeve sudah memeriksanya."
- "Apakah warga di sini aman?" → "Di balik lentera gerbang, ya. Di luar, ikuti marker Dacre."

Pemain memperoleh memorial key dan menandai dua lentera. Di gerbang, Mourning Hound mengancam jalur marker (pocket opsional yang dapat dihindari) sebelum Vespera mengarahkan ke Dacre. M19. Belum ada kesimpulan untuk Rowan.

### SC-15 / M19 — Beneath the Ancient Ribs

Dacre memandu dari pos, menunjukkan tiga marker di bawah lengkung tulang Cairnback. Pertarungan pertama menghadirkan Hound dan Ash Mote; yang kedua Husk Lantern dan gema, membuat pemain berganti posisi dan menghancurkan pertahanan. Seusai mengamankan ketiga marker, Maeve memperlihatkan waktu dan pola rekaman dari kristal.

**Maeve:** "Dengarkan sekali. Suaranya mengucapkan kalimat yang sama pada waktu yang sama, walau kita tidak menjawab."
**Echo Elin (rekaman, bukan jiwa):** "Kapal bantuan berangkat. Aku akan memeriksa jalur kembali."
**Echo Alia:** "Ayah, relay tidak stabil. Kami menunggu sinyal yang benar."
Panel tertulis tanggal bencana Vesper. Nama keduanya cocok dengan daftar penumpang. Pada salinan perintah lama, cap mahkota retak disertai nama **Avarn, First Warden**. Ia pernah disegel, tetapi jejak otoritasnya masih muncul pada sinyal baru.

- "Kalau begitu, ini rekaman terakhir mereka." → **Maeve:** "Ya. Kita masih bisa menghargai pesan itu tanpa berpura-pura bisa menjawab."
- "Mungkinkah mereka masih hidup di tempat lain?" → "Aku tidak akan menjanjikan sesuatu yang tidak didukung bukti. Yang kita miliki hanya rekaman dan daftar perjalanan."
**Maeve:** "Bell-Eater menjaga arsip bawah tanah. Resonansi rusak membuatnya menolak semua suara. Jika inti pulih, mungkin kita bisa membaca salinan lengkap."

**Journal C06 (wajib otomatis):** "Elin dan Alia tercatat di Vesper. Suara mereka adalah rekaman lama; belum ada bukti mereka selamat. Avarn adalah Warden legendaris yang dahulu disegel. Cap yang muncul sejak Luminara miliknya." Pilihan letter_tone: "Aku akan menulis kabar yang jujur sekarang." / "Aku ingin membawa catatan lengkap dulu." Keduanya tidak mengubah akses atau bukti, hanya balasan Rowan nanti. D06 unlock.

### SC-16 / M20 — The Bell That Swallows Names

Pintu ossuary memperlihatkan ukiran para keeper membawa buku, bukan senjata. Ruang pertama memiliki encounter gelap yang tetap terbaca; panel berikutnya meminta player memilih rekaman autentik dengan log waktu dan bentuk simbol. Puzzle tidak mengandalkan pendengaran. Di lantai arena, lonceng bergetar ketika Bell-Eater berdiri.

**Vespera (kompas):** "Bell-Eater dibuat untuk menjaga nama. Resonansi yang bercampur memaksanya menahan setiap suara agar tidak ada yang lepas. Bebaskan penjaga itu, dan arsip bisa kembali dibaca."
Jalankan B06 [Boss Story Scenes](BOSS_STORY_SCENES.md#b06--the-bell-eater), pertarungan pulse/lane dan core. Setelah menang, lonceng berbunyi sekali secara alami. Tavin masuk ke safe chamber dan menyalin log.
**Tavin:** "Ini pesan Elin, tapi bagian terakhir disimpan di Atlas. Waktu dan nama pada catatan ini asli. Sinyal baru yang mengulangnya datang dari segel Avarn. Dia membuat orang mengira rekaman itu menjawab mereka."
**Vespera:** "Kau bisa membawa nama mereka pergi dari sini. Itu bukan berarti membawa mereka pulang."
- "Aku akan menyampaikan pesan ini." → "Sampaikan dengan lembut. Orang yang menunggu tidak selalu siap menerima kabar."
- "Kita simpan semua nama dulu." → "Tentu. Catatan yang benar tidak boleh hilang lagi."

R06 + Mournguard; relay memiliki kapasitas menyimpan sebagian beban jaringan. Vespera menunjuk rute tua menuju Aeralis, tempat pulau-pulau menggunakan metode distribusi. 
**Surat Rowan:** jika letter_tone=honest, "Terima kasih karena tidak berbohong padaku."; jika wait, "Kirimi aku kabar jika kau yakin. Aku akan menunggu." W07.
**Narator:** "Sang petualang membawa sesuatu yang lebih berat daripada sebuah fragmen: sebuah kabar yang tidak seorang pun ingin mendengar."

---

# CHAPTER VI — Islands That Hold Together (W07 Aeralis Archipelago)

### SC-17 / M21 — A Harbor Above the Clouds

Kapal udara bergerak meninggalkan kabut dan naik menuju pulau hijau yang terapung. Air terjun menghilang ke lautan awan, Sailspire mengembangkan layar-layarnya. Windwake Haven ramai oleh penenun, pedagang buah, dan awak ferry. Namun satu pulau kebun tampak miring; beberapa ferry tak dapat berangkat.

**Narator:** "Di atas awan, sebuah pulau tak pernah benar-benar berdiri sendirian."
**Neris:** "Selamat datang. Lihat pulau kecil itu? Anchor-nya kehilangan keseimbangan. Kalau kita menarik dayanya dari pulau lain, masalahnya hanya berpindah."
- "Kalau satu anchor gagal, bagaimana?" → "Bagikan bebannya sebelum semuanya goyah."
- "Aku belum pernah melihat tempat seperti ini." → "Pandanglah sebentar. Setelah itu, kita mulai bekerja."

Player inspeksi dua anchor, clear satu guard di bridge (grounded arena), kemudian kembali ke Luma. Neris menjelaskan Starway membutuhkan relay dengan cara yang serupa. 
**Neris:** "Temui Luma di workshop. Dia yang membuat layar dan penyeimbang. Rute Driftgarden aman setelah guardian di jembatan berhenti."
M22.

### SC-18 / M22 — The Garden Without Weight

Di kebun terapung, tanaman condong dan peti hasil panen tak lagi dapat diangkut. Luma menyiapkan tiga counterweight; Eren menandai jalur ferry. Player terlebih dahulu menghadapi Anchor Crablet dengan shield dan Gale Sprite yang memaksa reposisi. Setelah jelas, interaksi tiga pemberat mengikuti ikon shape dan keseimbangan diagram.

**Luma:** "Satu anchor tidak harus menanggung seluruh taman. Perhatikan, ketika beban dibagi, ketiganya tetap stabil."
- "Kita pakai semuanya bersama." → "Itulah yang dilakukan penenun angin sejak dulu."
- "Bisakah dipakai di Starway?" → "Bisa jadi. Ambil diagram ini. Kestrel di Tempest Crown pernah mempelajari relay."
**Eren:** "Aku bisa membuka jalur pengiriman lagi kalau Windkeeper melepaskan beban dari rumah kaca. Guardian itu terus berusaha menanggung semuanya sendiri."
Tanaman perlahan kembali tegak, player melihat dampak solusi sebelum dungeon. C07, D07.

### SC-19 / M23 — The Unmoored Garden

Rumah kaca transparan berdiri di platform berpagar; cahaya matahari menembus layar. Sekelompok Cloudray dan Vineglider menjaga area awal. Player align tiga rune anchor yang sudah dikenal lalu memasuki arena Windkeeper. B07 memiliki glide, angin dan sweep counterweight; tidak ada lompatan jurang wajib.

**Luma (kompas):** "Windkeeper dibangun untuk menjaga semuanya. Ketika anchor gagal, ia malah menarik seluruh beban ke dirinya. Tolong lepaskan penahannya, bukan menghancurkan pulau."
Selepas duel, guardian menurunkan layar, tiga anchor menyala bersamaan. Ferry yang tertahan merapat. Seorang warga turun membawa keranjang; keluarga di dock menyambutnya.
**Neris:** "Kau membawa pulau itu kembali tanpa mengambil tempat milik orang lain."
- "Jadi selalu ada cara selain mengorbankan orang lain." → "Selalu layak kita cari."
- "Aku membutuhkan bantuan semua orang." → "Dan kau mendapatkannya. Menerima bantuan itu bukan kelemahan."

R07 + Windweave. Neris menunjukkan Stormneedle melalui garis pada kompas. Tempest Crown mampu menguji pembagian energi bahkan di tengah badai.
**Surat Rowan:** "Aku akan tetap di dermaga. Tapi sekarang aku ingin tahu apa yang terjadi, bukan sekadar menunggu."
**Narator:** "Di tempat yang hampir jatuh dari langit, mereka justru menemukan cara menjaga satu sama lain."
W08.

---

# CHAPTER VII — The Storm Between Us (W08 Tempest Crown)

### SC-20 / M24 — Under the Thunder

Hujan miring melintasi Galeshield Station. Stormneedle menjulang dengan cincin keramiknya, sementara kanopi logam melindungi tempat tidur dan gudang. Juno membagikan selimut; Rin mengawasi signal board. Commander Sable menyambut di gate.

**Sable:** "Selamat datang. Di balik atap ini kau aman. Di luar, relay kehilangan kendali. Jika pusat kita putus tanpa jalur pengganti, semua simpul bisa padam."
- "Aku membawa diagram dari Aeralis." → "Itu kabar baik. Kestrel akan mengujinya. Kita perlu membagi daya terlebih dahulu."
- "Aku akan ikuti jalur aman." → "Ikuti bentuk pada marker. Jangan memotong jalan lewat tebing."
Player baca dua weather marker, clear Shielded Relay Golem dan Static Mote di marker pertama, gunakan area hazard yang tertelegraph jelas. Marker kedua memberi laporan yang tenang. 
**Rin:** "Lihat polanya. Petir mengikuti jalur yang dipaksa menuju pusat; bukan badai acak. Kestrel ingin membandingkannya dengan diagram."
**Kestrel:** "Jika tiga relay sekunder aktif, kita bisa menghentikan Atlas tanpa memutus jaringan lainnya. Dua sudah aktif berkat usahamu. Tinggal yang ini."
M25; C08 mulai terisi.

### SC-21 / M25 — A Path Through Rain

Kestrel menunjukkan tiga penanda aliran dan safe beacon. Di Rainveil Steps, relay patrol dengan perilaku elite Thunderclad-like menghadang. Gerak beratnya tertelegraph; player memilih dodge dan punish saat overload atau heavy stagger. Setelah encounter, selaraskan tiga simbol penanda dan aktifkan beacon sebelum Broken Conductor.
**Kestrel:** "Jangan langsung memutus pusat. Relays kita harus siap menerima daya lebih dahulu."
- "Kita nyalakan relay dulu." → "Tepat. Dengan begitu, aliran punya tempat untuk berpindah."
- "Ada cara yang lebih cepat?" → "Ada, tapi bukan yang aman. Cara ini memberi semua wilayah kesempatan bertahan."

Kode prosedur tercatat. Jalur ke vault terbuka, shelter di belakang tetap aman.
**Sable (kompas):** "Di vault ada Tempest Conductor yang dulu menjaga kami dari badai. Ia tak lagi menerima perintah yang benar. Kalahkan guardian itu dan aktifkan relay terakhir."
D08 / M26.

### SC-22 / M26 — The Sound of Clear Skies

Thunderline Vault memperlihatkan tiga pilar konduktor. Puzzle arah aliran membuka arena, lalu Tempest Conductor memusatkan seluruh charge pada inti. Jalankan B08; interaksi pilar atau serangan selama recovery memberi kesempatan menghentikan pola, namun kemenangan harus lewat combat. Kilat lokal tidak menyilaukan layar.

Setelah boss jatuh, relay R08 menyala. Satu rekaman kuno pulih di terminal: *Perintah Avarn: tutup rute Vesper agar jalur lain dipaksa tunduk*. Cap mahkota retak tampak jelas. Rekaman kedua menunjukkan perintah itu menyimpang dari protokol keselamatan; Vesper sudah dalam bencana, Avarn memperparahnya, dan orang-orang yang mencoba menolong tak bisa kembali.

**Kestrel:** "Ini catatan perintah asli. Avarn bukan sekadar legenda yang salah dipahami. Ia sengaja menutup jalan ketika Vesper membutuhkan bantuan. Sinyal yang sama digunakan untuk menipu Caelen."
**Sable:** "Ketiga relay sudah aktif. Dengan empat fragmen daratan, kau bisa menghadapi Atlas tanpa mengorbankan kota lain."
- "Aku akan membawa Caelen agar bertanggung jawab." → "Bagus. Bukti dan kebenaran harus pulang bersamamu."
- "Aku harap ia mau mendengarkan." → "Cobalah. Jika tidak, hentikan mesin dan siapa pun yang mengendalikannya."

Awan terbuka memperlihatkan Atlas Spire di kejauhan. R08 + Stormlink, C08 lengkap; W05.
**Pesan Mira:** "Apa pun yang terjadi di sana, pulanglah."
**Narator:** "Tujuh menara telah menyala. Di antara awan, satu yang terakhir menunggu."

---

# CHAPTER VIII — Beyond the Horizon (W05 Skyglass Vale)

### SC-23 / M14 — Above the Cloudline

Pemain keluar dari gerbang menuju Astral Refuge. Bangunan batu putih dan prisma memantulkan langit violet. Di balik keindahan itu, memorial pengungsi Vesper terlihat di plaza. Edda merapikan surat lama; Arielle menjaga daftar keluarga. 
**Edda:** "Aku masih ingat kota itu lewat catatan, bukan peta. Elin dan Alia tercatat di perjalanan terakhir. Bukti dari Hollowrest cocok dengan laporan kami."
**Arielle:** "Caelen membangun Atlas karena percaya gema putrinya masih bisa dibawa kembali. Dia tahu energi ditarik dari wilayah lain, tetapi berharap semuanya sementara. Avarn memanfaatkan harapan itu."

- "Aku bisa memahami kenapa ia ingin percaya." → "Aku juga. Tapi sekarang orang lain kehilangan rumah karena keputusannya."
- "Ia harus dihentikan." → "Ya. Kita ambil bukti dan dengarkan apa yang harus ia katakan."

Pemain menyerahkan salinan arsip W06; journal otomatis menyatakan mereka hilang dalam Vesper dan rekaman bukan bukti hidup. Opsional, latih combat melawan Echo Sentry pada terrace pendek. Arielle mengarahkan Soren.
**Arielle:** "Soren pernah bekerja pada lensa Atlas. Dia tahu bagaimana membuka bridge tanpa memutus jalur yang lain."
M15.

### SC-24 / M15 — Four Points of Light

Di Echo Terraces, Soren menunjukkan lensa-lensa besar yang mengarah ke Atlas Spire. Echo Bridge belum stabil. 
**Soren:** "Empat Route Fragment yang kau kumpulkan adalah kunci konfigurasi. Tiga relay menyediakan tempat aliran berpindah. Kita tidak menghabiskan fragmennya; kita memakai catatannya untuk mengatur jaringan. Begitu bridge terbuka, Avarn tidak bisa menutup seluruh arena sesuka hati."
- "Kau yakin?" → "Aku sudah menguji diagram dengan relay lain. Kali ini kita punya bukti."
- "Apa yang harus kubantu?" → "Lewati guardian, selaraskan tiga lensa, pastikan ketiga relay menyala."

Dua encounter menahan bridge; Echo Sentry dan Prism Mote menguji timing, Lost Atlas Construct menguji heavy/dodge. Player align tiga lensa dengan F01–04 dan R06–08. Bridge terbentuk, kompas memancarkan tujuh titik. 
**Soren:** "Jalur aman. Aku akan menjaga relay dari sini. Tidak ada lensa yang bisa memenangkan duel untukmu, tetapi jaringan akan bertahan selama kau melawannya."
**Objective:** masuk D05. Checkpoint dan prompt final, tidak perlu party. 

### SC-25 / M16 — The First Warden

Di Observatory, pemain melawan kelompok konstruksi terakhir. Satu alignment singkat memverifikasi relay. Tiga log wajib muncul di panel, disajikan sebagai fragmen pendek dengan teks/ikon, bukan buku panjang:
1. **Record Vesper:** "Avarn memerintahkan penguncian rute ketika Vesper sedang dilanda badai. Kapal bantuan tidak dapat kembali." 
2. **Record Echo Loom:** "Pesan Elin dan Alia tercatat pada hari bencana. Gema yang diklaim sebagai jawaban baru mengulang pola lama."
3. **Record Atlas:** "Caelen tetap menjalankan mesin meskipun Soren memperingatkan bahwa wilayah lain kehilangan daya. Sinyal mahkota retak memperlemah segel Avarn."

Caelen berdiri di sisi proyeksi kota hancur, mendengar suara Alia berulang. Ia tidak mengerti mengapa pola itu tidak lagi menjawab.
**Caelen:** "Kalian tidak tahu rasanya mendengar seseorang yang sudah tidak bisa kalian temui."
- "Aku tidak akan menghapus kenanganmu. Aku akan menghentikan apa yang menyakiti orang lain." → "Kau bicara seolah keduanya bisa dipisahkan. Tapi... buktimu memang benar."
- "Ada ribuan orang yang masih bisa kita selamatkan." → "Aku tahu. Aku terus berharap masih ada waktu untuk satu orang lagi."

Segel retak. Avarn melangkah keluar, masih hidup setelah bertahun-tahun dalam stasis, mengenakan mahkota kompas patah dan bilah Terminus. Ia bukan gema Alia, bukan penunggu mati yang dibangkitkan.
**Caelen:** "Kau berjanji akan membawanya kembali."
**Avarn:** "Kau membuka jalan bagiku, bukan bagi mereka yang telah tiada. Mereka tidak akan kembali. Tetapi seluruh dunia kini punya kesempatan tunduk pada satu kehendak."
**Caelen:** "Aku... aku yang membuat mereka semua menanggung ini."
**Soren (radio):** "Caelen, aku perlu bantuanmu menjaga relay. Kita masih bisa mencegah jaringan runtuh."
Caelen memilih membantu; ini tindakan pertama memperbaiki kerusakan, bukan pengampunan otomatis.

Avarn mengangkat Terminus, kamera memperlihatkan arena kompas terbuka. 
**Avarn:** "Aku membuka jalan pertama. Kota-kota tumbuh karena aku. Kini kalian datang untuk mengambilnya dariku?"
- "Mereka tidak membutuhkan izinmu untuk pulang." → "Kalau begitu, buktikan bahwa kau sanggup menjaga jalan-jalan itu tanpa aku."
- "Kekuatanmu bukan alasan menguasai mereka." → "Saat kekacauan datang, mereka semua akan meminta aku kembali."
- "Aku akan menghentikanmu." → "Datanglah. Mari lihat apakah gelar petualangmu patut dihormati."

**Gameplay B05 (wajib):** duel langsung tiga fase. Player melawan sword combo dan positioning pada Legendary Duel, lalu serangan jalur dan echo tertelegraph pada Sovereign of Roads, akhirnya duel agresif The Crown Falls. Relay memberi safe gap tetapi player tetap harus menyerang, menghindar, parry bila senjata mendukung, dan menggunakan recovery. Script lengkap opening/phase/recovery/counter dan ending berada di Boss Story Scenes; dialog pilihan tidak membuat Avarn kalah.

Avarn berlutut ketika Terminus retak. Mahkotanya kehilangan cahaya; ia berusaha meraih junction, tetapi tujuh simpul sudah mendistribusikan daya dan combat strength-nya habis.
**Avarn:** "Kau akan kehilangan seseorang lagi. Lalu kau akan mengerti."
- "Kehilangan tidak memberiku hak mengambil kebebasan orang lain." → "Kau memilih jalan yang sulit..."
- "Aku tidak akan membiarkan siapa pun memakai duka sebagai alasan." → "Kalau begitu, bawa keyakinan itu sampai akhir."
- "[Simpan senjata dan hentikan otoritasnya.]" → "Jadi... kau tidak akan tunduk."

Setelah kemenangan, player menonaktifkan seal otoritas yang sudah rusak dan menggunakan protokol Warden lama; relay menyegel Avarn ke core inert tanpa kuasa. Ia kalah definitif, tidak kembali sebagai ancaman. Arielle dan Caelen menunggu di safe chamber. Core Seal, Warden's Remnant blueprint, reward pribadi; M17. (Retry mengulang duel dari checkpoint, bukan seluruh dialog/cutscene.)

### SC-26 / M17 — Beyond the Horizon

**Bagian A: Ruang Atlas, setelah duel**

Energi di arena akhirnya tenang, tetapi Echo Loom masih mengulang suara Vesper. Caelen meminta satu menit. Pemain menatap log dengan tanggal yang tidak pernah berubah. Edda memastikan salinan pesan autentik dapat dipertahankan sebagai dokumen tanpa menjalankan proyeksi.

**Echo Alia:** "Ayah, kalau kapal bantuan datang, beri mereka alamat yang benar. Jangan suruh mereka mencari aku terus."
**Echo Elin:** "Kalau pesan ini sampai ke mercusuar, bilang ke Ayah aku sudah mencoba. Aku tahu jalan pulangnya."
Caelen memandang pesan yang ia dengar selama bertahun-tahun, kali ini tanpa mencoba menjawabnya.

**Caelen:** "Aku mengira kalau aku berusaha lebih keras, semua ini bisa kuperbaiki. Aku membiarkan orang lain kehilangan rumah karena aku tak sanggup menerima kenyataan. Aku tidak bisa mengambil kembali apa yang sudah kulakukan."
- "Kita simpan nama mereka. Sekarang, lepaskan mesin itu." → "Aku tidak tahu bagaimana caranya berhenti menunggu. Tapi aku akan mencoba." (compassion)
- "Kau harus memperbaiki apa yang masih bisa diperbaiki." → "Kau benar. Aku akan menyerahkan seluruh catatanku dan menjelaskan semuanya pada guild." (accountability)
- "Aku juga tidak ingin melupakan mereka." → "Kalau kau sanggup mengingat mereka tanpa menahan dunia, mungkin aku juga bisa belajar." (remembrance)

**Edda:** "Pesan ini bisa menjadi arsip keluarga. Nama yang mereka izinkan dapat ditempatkan di memorial. Mana yang ingin kau utamakan?"
- "Biarkan keluarga membaca pesannya sendiri." → "Aku menjaga salinannya dan mengirimnya kepada mereka." (private)
- "Mari buat tempat untuk mengenang mereka." → "Aku membuka daftar yang telah disetujui. Tak seorang pun harus hilang dari sejarah." (public)
Caelen menutup proyeksi secara sukarela. Player mengaktifkan junction terakhir; garis cahaya menyebar ke delapan titik. Tidak ada kebangkitan orang yang hilang. Arielle menerima seluruh log untuk pemeriksaan dan meminta Caelen membantu pemulihan di bawah pengawasan.
**Arielle:** "Kau membantu menghentikan kerusakan hari ini, Caelen, tetapi tanggung jawabmu belum selesai."
**Caelen:** "Aku akan mengatakan yang sebenarnya. Semua kenyataan, bukan bagian yang nyaman."
 
**Narator:** "Jalan-jalan yang telah lama terpisah kembali terhubung. Tidak semua yang hilang dapat kembali, tetapi yang masih hidup kini punya kesempatan untuk pulang."

**Bagian B: Jalan pulang**

Montage singkat menggunakan menara wilayah yang sudah ada: pasar Eldermarch kembali menerima barang, akar Heartroot berbunga, tungku Ironpeak stabil, lentera Mournbone tidak lagi bergetar, ferry Aeralis berangkat, badai Tempest mereda, Atlas Spire memancarkan daya stabil. Semua perubahan non-destruktif per-player. Contoh reaksi singkat NPC melalui surat kompas, tidak memerlukan actor baru:
- **Tobin:** "Kiriman pertama sudah sampai, dan aku mencatat kedatangannya sendiri."
- **Yara:** "Akar kembali menyala. Oru menunggumu di jalan lama."
- **Garran:** "Kru pulang dengan selamat. Itu cukup bagiku."
- **Neris:** "Ferry membawa warga pulang. Mereka akan punya cerita untuk diceritakan."
- **Sable:** "Koridor terbuka. Perjalananmu selesai; sekarang, kembali ke guild."

Fade ke Luminara Harbor saat senja. Mira berdiri di Guild Plaza dan mengembalikan kompas yang telah mencatat delapan tanda.
**Mira:** "Kau datang membawa kompas kosong. Lihat sekarang. Setiap tanda adalah tempat yang pernah kau bantu."
**Ilyas:** "Aku sudah menggambar peta baru. Vesper tidak kujadikan tujuan perjalanan, tetapi namanya tetap tercatat."
Mira memberi tahu Rowan ada di dermaga, dan meminta player membawa salinan asli Elin. Berjalan dengan kontrol bebas/marker ke tempat yang sama dengan opening (opsional shortcut). Jika random encounter yang relevan telah dibantu, Mira menyebut satu kabar singkat dari orang itu; tidak wajib untuk ending.

**Bagian C: Lentera Rowan**

Di ujung dermaga, Rowan masih melihat laut. Lentera kecil pribadinya menyala di samping papan "Belum Kembali". Pemain memberikan surat. Rowan membaca perlahan. Tidak ada dialog yang memalsukan suara Elin sebagai orang yang hidup.

**Rowan:** "Dari kecil dia selalu ingin membawa orang pulang. Aku dulu mengajarinya membaca cahaya mercusuar. Aku tidak menyangka suatu hari justru aku yang menunggu."
Jeda; gelombang dan ambience. 
**Rowan:** "Selama ini aku menyalakan lampu itu karena kupikir dia akan melihatnya. Aku takut kalau lampu padam, artinya aku berhenti mencintainya."

- "Kau tidak berhenti mencintainya hanya karena kau berhenti menunggu." → **Rowan:** "Aku belum terbiasa mendengarnya. Terima kasih sudah pulang dan membawakannya padaku."
- "Dia membantumu menjaga cahaya itu sampai akhir." → "Dari kecil dia selalu ingin membantu orang menemukan jalan. Aku bangga padanya."
- "[Duduk di samping Rowan.]" → "...Temani aku sebentar, ya. Sebentar saja." Kamera/idle pada laut; skip kapan saja.

Rowan melepaskan nama Elin dari papan Belum Kembali dan memasukkannya ke buku memorial. Ia memadamkan lentera pribadinya, bukan mercusuar navigasi. Lalu ia menyalakan lampion baru untuk semua orang yang masih mencari jalan pulang. 
**Liora:** (jika S04 selesai) "Surat yang kau temukan dulu akan kusimpan bersama pesan terakhirnya."; (jika belum) "Aku sudah menyiapkan salinan surat untuk keluarga. Hari ini, kita duduk bersama." Ia membawa dua cangkir untuk Rowan dan pemain. Tidak lagi ada kursi kosong untuk Elin.

**Mira:** "Selamat datang kembali."
Kamera menjauh dari dermaga, menara Lanternspire menyala normal. Judul **Beyond the Horizon**, kredit singkat, tombol Continue. Gelar Wayfarer, kosmetik kompas, journal dan memorial. Semua delapan wilayah terbuka, side quest tetap playable, dungeon rematch berupa guild/archive trial; Avarn tidak muncul kembali sebagai villain aktif. Pemain dapat kembali membantu petualang lain. Tamat cerita, bukan tamat gameplay.

---

## Epilog replayable

Setelah M17 flag complete, NPC memperoleh dialog postgame dari v0.3. S14 dapat dimainkan untuk mengirim surat rekonstruksi ke hub pilihan. Random encounter tetap dapat muncul, tetapi tahap cerita mengatur varian (settled/recovery, bukan ulang bencana lama). Katalog [Random Encounters](RANDOM_ENCOUNTERS.md) menjelaskan callback. Pilihan dialog akhir disimpan per player; skip/replay cinematic tidak mengulang reward. Pemain tidak perlu menyelesaikan semua encounter sampingan untuk menyaksikan epilog.

