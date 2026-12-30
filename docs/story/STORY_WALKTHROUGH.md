# Arcane Vale — Story & Main Quest Walkthrough 

**SPOILER / draft combat-first untuk review.** Subtitle: *Beyond the Horizon*. Tema: **jalan pulang, kehilangan, dan harapan bukan berarti menolak kenyataan**. Pemain bukan keturunan raja atau chosen one; ia seorang petualang yang memilih untuk terus membantu. Semua 26 main quest dapat diselesaikan solo, dengan rute dan hadiah inti yang sama. Eksplorasi dan combat adalah gameplay utama; investigasi/puzzle singkat memecah ritme dan memperjelas motivasi. Target encounter dan role musuh lihat [Combat & Exploration](../combat/COMBAT_EXPLORATION.md), [Bestiary](../combat/BESTIARY.md), [Boss Encounters](../combat/BOSS_ENCOUNTERS.md). Dialog menggunakan "aku/kau" dalam percakapan akrab dan "Anda" hanya bila konteks formal; tidak memakai bahasa terlalu kaku.

## Premis & reveal ladder

- Delapan Waystone menghubungkan wilayah. Empat simpul daratan utama menyimpan Route Fragments F01–F04, kunci konfigurasi jaringan. Tiga relay sekunder R06–R08 memungkinkan penyaluran merata; Atlas Spire di W05 pusat pengaturan. Jaringan tidak bangkit karena pemain mengumpulkan relic sembarangan, melainkan ia memahami cara simpul saling melindungi.
- Bertahun-tahun sebelum cerita, badai resonansi yang diperparah oleh campur tangan Avarn menghancurkan Vesper Quay, pelabuhan kecil yang tadinya terhubung ke jalur langit. Elin Ashford (anak dewasa Rowan, navigator kapal bantuan) serta Alia (putri dewasa Caelen, teknisi relay) hilang dalam bencana. Kota sudah tidak dapat dihuni. Peta resmi hanya menandai "jalur ditutup", nama korban belum lengkap.
- **Avarn, the First Warden (N35)**, pencipta legendaris Starway dan pendekar kuno yang awalnya melindungi semua perjalanan. Lama-kelamaan ia ingin satu penguasa menentukan siapa boleh pergi dan pulang. Para Warden lain menyegel tubuhnya yang masih hidup di Atlas Spire; dalam stasis ia merusak gema dan memperburuk bencana Vesper dari dalam jaringan. Ia memanipulasi harapan Caelen agar membangun Atlas Engine sehingga segelnya melemah. Avarn bukan gema, monster tanpa pikiran, atau orang mati yang dibangkitkan. Ia adalah villain legendaris yang harus pemain kalahkan dalam pertarungan langsung.
- Caelen, arsiparis jaringan, menemukan **Echo Loom**: alat yang menyimpan jejak akustik dan visual saat sebuah perjalanan dicatat. Gema dapat mengulang pesan, tetapi bukan kesadaran dan tidak dapat membuktikan seseorang masih hidup. Karena putus asa, Caelen, dipengaruhi janji dan gema yang diselewengkan Avarn, menganggap pola tanggapan gema sebagai bukti ia dapat mengembalikan Alia dan kota. Ia diam-diam membangun Atlas Engine untuk memusatkan energi dari seluruh simpul. Akibatnya jalur lain mengulang, menghilang, kapal terdampar, akar kehilangan daya dan pulau langit goyah.
- Rowan menjaga mercusuar setiap malam karena mungkin Elin kembali; Liora menyimpan meja dan kotak surat untuknya. Ilyas awalnya ingin menggambar peta sempurna, belajar bahwa catatan perjalanan milik manusia, bukan sekadar garis. Pemain menerima kompas kosong dari Mira, mengisi catatan dan mengirim pesan singkat balik ke guild selama perjalanan. Rowan bukan companion AI atau rig permanen; hadir melalui dialog di hub/surat sehingga murah diproduksi.
- Reveal secara bertahap: C01 denyut buatan dan tanda mahkota patah → C02 pembelokan jalur, cap otoritas kuno → C03 daya ditarik, legenda First Warden, gema bukan kehidupan → C04 kontrak kristal → C05 nama Caelen + proyeksi Avarn samar → C06 rekaman Vesper, identitas Elin/Alia dan nama Avarn → C07 bukti relay berbagi daya (melawan prinsip penguasa tunggal) → C08 prosedur stabilisasi dan catatan kejahatan lama Avarn → konfrontasi Caelen/Avarn, duel legendaris, epilog.
- Tidak ada petunjuk bahwa pilihan pemain dapat membangkitkan orang mati. Semua pilihan akhir menghormati kehilangan dan bertanggung jawab atas akibatnya.

## Urutan chapter dan dependency

| Chapter | Wilayah | Main quest / urutan | Kunci akhir |
|---|---|---|---|
| I — Signals in the Salt | W01 | M01 → M02 → M03 → M04 | F01, W02 |
| II — Roads Without End | W02 | M05 → M06 → M07 | F02, W03 |
| III — The Roots Remember | W03 | M08 → M09 → M10 | F03, W04 |
| IV — Fire Beneath the Snow | W04 | M11 → M12 → M13 | F04, W06 |
| V — Where the Names Remain | W06 | M18 → M19 → M20 | R06, W07 |
| VI — Islands That Hold Together | W07 | M21 → M22 → M23 | R07, W08 |
| VII — The Storm Between Us | W08 | M24 → M25 → M26 | R08, W05 |
| VIII — Beyond the Horizon | W05 | M14 → M15 → M16 → M17 | Ending & postgame |

ID M14–17 tetap final agar referensi lama aman. Urutan tampil UI gunakan story_order, bukan urutan angka ID. Syarat quest: previous main completed + region tersedia. Jika episode berikut belum rilis, layar chapter complete dan teaser, tanpa quest gantung. Flag fragmen/relay otomatis dari clear personal, bukan drop acak; tidak bisa dijual. Setiap misi berikut punya tindakan, lokasi, karakter, payoff, dan sedikit dialog cabang; dialog penuh karakter ada di [NPC_DIALOGUES](NPC_DIALOGUES.md).

## CHAPTER I — Signals in the Salt

**Opening (30–45 detik, skip):** kamera melewati ombak, menara Lanternspire memantulkan kilat cyan yang terputus. Rowan di dermaga melihat laut, kemudian kamera kembali ke pemain yang baru tiba. Di sebelahnya ada papan "Kapal belum kembali". Mira memanggil untuk registrasi. Tidak ada exposition panjang sebelum pemain bisa bergerak.

### M01 — A New Horizon | Mira (N01)
- **Mulai:** Arrival Pier (SAFE) → Guild Plaza. Mira memberi kompas kosong dan badge, pemain pilih Sword atau Grimoire. Kunjungi yard dan baca papan perjalanan; temui Rowan.
- **Pilihan fase registrasi:** Mira: "Selamat datang. Apa yang membuatmu datang sejauh ini?"
  - "Aku ingin melihat dunia." → "Kalau begitu, simpan kompas ini. Peta akan lebih menarik kalau kau yang mengisinya."
  - "Aku mencari pekerjaan." → "Masuk akal. Kami selalu butuh orang yang bisa dipercaya. Kau akan mendapat upah yang layak."
- **Selesai:** Mira mencatat nama pemain sebagai petualang pemula. Badge, starter gear, M02. Flag origin_tone (wanderer/work; dialog saja).
- **Combat & eksplorasi:** demo dummy opsional di Yard; tidak menunda registrasi dengan tutorial yang panjang.

### M02 — The First Step | Rowan (N02)
- **Mulai:** Training Yard SAFE; latihan light/heavy, dodge, block/parry jika senjata mendukung. Rowan memperagakan winding up dengan dummy. Masuk Saltwind Shore, kalahkan dua Sandscuttler, inspeksi Broken Pier; lihat tag kapal Elin tetapi belum tahu siapa.
- Rowan: "Lawan yang kuat itu bukan alasan untuk menyerang lebih dulu. Coba baca gerakannya."
  - "Aku akan berlatih sampai bisa." → "Bagus. Cepat itu hadiah dari latihan, bukan dari panik."
  - "Kalau aku gagal?" → "Bangun lagi. Itulah gunanya halaman latihan."
- **Selesai:** tag berukir kompas memicu ingatan Rowan; ia meminta Ilyas menyelidiki kilatan mercusuar. EXP/koin + M03, tidak memaksa perfect parry.
- **Combat & eksplorasi:** dua pocket pendek: Sandscuttler, lalu Wisp yang memberi ranged pressure. Tag ditemukan setelah pertarungan; tutorial belajar membaca gerak, bukan kill quota.

### M03 — The Lighthouse That Forgot | Ilyas (N03)
- Ilyas menjelaskan bahwa lampu tidak rusak secara mekanis. Periksa T01, dua marker pantai, cocokkan 3 bentuk. Buku catatan bergetar setiap pulsa. Buka D01.
- Ilyas: "Pola ini berulang persis. Ombak tidak pernah sejelas itu."
  - "Seseorang sengaja melakukannya?" → "Mungkin. Tapi kalau kita menuduh orang sekarang, kita cuma punya dugaan."
  - "Apa ini cuma kerusakan lama?" → "Itu juga mungkin. Mari kita bandingkan dengan arsip sebelum menyimpulkan."
- **Selesai:** clue C01; F01 masih berada di arsip. Ilyas tidak ikut combat; marker/pesan di journal.
- **Combat & eksplorasi:** bersihkan satu pocket Reefbound Marauder sebelum marker kedua; player bisa flank atau heavy stagger. Investigasi 3 simbol singkat, bukan mengulang lawan. Tanda mahkota kompas patah terselip di log cahaya (foreshadow Avarn, belum bernama).

### M04 — Echoes Under the Tide | Ilyas → Mira (N03/N01)
- D01: kalahkan common encounter, putar katup 3 simbol sesuai panel, lawan Tidebound Sentinel (sweep, gelombang dan pillar phase). Buka arsip/fragmen F01; blueprint Tideforged dijamin. Aktifkan Waystone, kembali ke guild.
- Ilyas menemukan log rute lama dengan tulisan **Vesper Quay — departure confirmed** tanpa arrival.
  - "Kita harus cari tahu siapa yang belum pulang." → "Aku setuju. Setiap garis di peta pernah membawa seseorang."
  - "Kita perbaiki jalurnya dulu." → "Ya. Kalau satu jalan pulih, kita bisa memperoleh bukti yang lain."
- **Debrief:** Mira menerima laporan, Rowan melihat cahaya mercusuar normal; kapal kecil kembali, bukan kapal Elin. Rowan: "Malam ini, setidaknya ada orang yang pulang." Guild membuka Starway W02. Chapter I selesai dengan semangat, bukan cliffhanger tanpa payoff; P1 dapat berhenti di sini.
- **Combat & bukti:** ketiga room tetap action-first; Tidebound Sentinel mempunyai recovery/exposed core. Fragmen menunjukkan pola mahkota patah yang bukan simbol guild.

## CHAPTER II — Roads Without End

### M05 — Crossroads Closed | Selene (N07)
- Tiba di Crossroads Market; lihat kios kosong. Bicara Selene, periksa dua tag cargo dan log kurir, temui Tobin di Roadmarker Camp. Paket lama milik Vesper dicap ulang oleh kanal observatorium.
- Selene: "Warga mulai saling menyalahkan. Aku perlu bukti, bukan rumor."
  - "Aku akan mulai dari catatan kiriman." → "Bagus. Dua kargo terakhir masih punya cap yang bisa diperiksa."
  - "Bagaimana dengan warga yang kekurangan makanan?" → "Pippa sedang membagikan persediaan. Jalur yang pulih akan membantu lebih banyak orang."
- **Selesai:** map marker, M06. Surat pertama dari Rowan: "Jangan buru-buru. Makan yang benar."
- **Combat & eksplorasi:** bandit + Dustling menghadang jalur survey di luar kota. Setelah dikalahkan, ambil evidence tag dengan otoritas cap kuno; selesaikan dua inspeksi.

### M06 — A Road That Repeats | Tobin (N08)
- Ikuti rambu berdasarkan log kurir; tiga rambu di loop visual menunjuk tujuan salah. Tandai jejak, gunakan simbol kompas untuk rute keluar. Selamatkan paket statis milik pengungsi; bukan escort AI.
- Tobin: "Aku sudah melewati batu yang sama tiga kali. Aku mulai meragukan kakiku sendiri."
  - "Kita ikuti tanda di tanah, bukan papan." → "Benar. Jejak roda tidak ikut berbohong."
  - "Tenang, kau tidak sendirian." → "Terima kasih. Kalau begitu, aku bisa fokus membaca tanda lagi."
- **Selesai:** C02: pengalihan disetel dari jaringan; D02 terbuka.
- **Combat & eksplorasi:** Roadbarrow Automaton memblokir satu rambu, gunakan positioning di sisi; jalur pintas terbuka saat defeated. Tiga tanda jadi clue route, bukan ban berjalan.

### M07 — Break the Toll | Selene (N07)
- D02: orientasikan tiga pintu/rambu, lawan Hollow Tollkeeper. Core merespons cap yang sama dengan surat. F02, pulihkan hub.
- Selene: "Orang yang melakukan ini mengerti cara kerja jalur kita."
  - "Jadi ini bukan kecelakaan." → "Catatan itu menguatkan dugaanmu. Tapi siapa dan mengapa masih belum jelas."
  - "Bisa jadi ia mencoba sesuatu yang gagal." → "Kemungkinan itu ada. Tetap saja, yang menanggung akibatnya adalah warga."
- **Selesai:** kurir kembali, blueprint Roadwarden, W03. Mira mengirim pesan bahwa perdagangan ikan mulai normal.
- **Combat & bukti:** pola gate dash Tollkeeper memberi combat timing; setelah pertarungan, seal menunjukkan otoritas Warden lama yang dipalsukan. F02 tetap guaranteed.

## CHAPTER III — The Roots Remember

### M08 — A Heart in Silence | Yara (N11)
- Heartroot Village: pohon hidup redup. Periksa dua akar yang layu dan tablet. Yara menunjukkan bahwa sebuah batu menyimpan gema lagu upacara meskipun penyanyinya sudah tiada; batu tidak menghidupkan mereka.
- Yara: "Akar ini mengingat bunyi. Tapi bunyi bukanlah kehidupan."
  - "Jadi kenangan bisa bertahan tanpa orangnya?" → "Benar. Itu sebabnya kita merawatnya dengan hati-hati."
  - "Apa akar ini bisa disembuhkan?" → "Bisa, asal alirannya kita kembalikan. Kita tak perlu mengambil nyawa dari tempat lain."
- **Selesai:** C03, M09. Mekanisme gema diperkenalkan jauh sebelum finale.
- **Combat & eksplorasi:** lindungi akar dari dua Mossling sebelum membaca tablet. Tablet menuliskan bahwa First Warden dulu menjaga jalan namun kemudian ingin menguasainya.

### M09 — Wisps at the Stones | Fenrick (N12)
- Jelajahi Moonfern Wood, dua encounter, temui Oru dekat Singing Stones. Oru menunjuk tiga rune; gunakan petunjuk bentuk + bunyi opsional (subtitel). 
- Fenrick: "Aku biasanya membiarkan roh itu sendiri. Hari ini dia seperti ingin menunjukkan sesuatu."
  - "Ikuti Oru. Dia mengenal hutan." → "Baik. Aku akan menandai jalan pulangnya."
  - "Kita periksa jejak dulu." → "Lebih aman. Lihat, jejaknya menuju batu yang paling tua."
- **Selesai:** buka D03; Oru memberi gesture farewell.
- **Combat & eksplorasi:** 2 pocket kombinasi boar, Mossling dan Spore Sprite, setiap telegraph berbeda. Oru memberi hint bentuk rune tanpa menggantikan combat.

### M10 — Rootbound Promise | Yara (N11)
- D03: aktifkan rune akar dan bebaskan Verdant Colossus dari resonansi paksa. Setelah clear, F03 stabilkan jaringan. Tanda aliran menuju gunung; ditemukan diagram distribusi daya.
- Yara: "Kau menyelamatkan akar tanpa merusak hutan. Ingat cara itu."
  - "Kita bisa memperbaiki semuanya dengan menyeimbangkan aliran." → "Kalau diagram ini benar, harapan itu masuk akal."
  - "Kalau kita salah, wilayah lain bisa terkena dampaknya." → "Itulah mengapa kau harus membawa bukti, bukan hanya keberanian."
- **Selesai:** blueprint Heartroot, W04. Surat Rowan: "Aku menemukan nama di papan lama. Elin. Kalau kau mendengar sesuatu, tulis padaku."
- **Combat & bukti:** Verdant Colossus harus dikalahkan dan dilepaskan dari resonansi paksa. Ukiran setelah boss menyebut segel terhadap Warden yang menolak kebebasan rute.

## CHAPTER IV — Fire Beneath the Snow

### M11 — The Cold Forge | Garran (N15)
- Di Hammerhold forge nyaris berhenti karena kristal dijual ke pembeli misterius. Periksa ledger, tanya Korr dan Isolde, cari dua label angkut. Nama depan Caelen ada di sebagian label, belum diketahui motif.
- Garran: "Aku bisa membuat alat apa pun. Tapi aku tidak mau membuat sesuatu yang membahayakan pekerjaku."
  - "Boleh aku lihat kontrak aslinya?" → "Tentu. Ada salinan di supply hall, dan cap terakhir di kereta."
  - "Kita utamakan keselamatan kru." → "Setuju. Isolde tahu siapa yang masih membutuhkan bantuan."
- **Selesai:** C04 (kristal menuju Atlas Engine), M12.
- **Combat & eksplorasi:** hadapi Rusted Hauler + Cinder Wisp di cargo pocket, lalu bandingkan dua label dengan ledger. Saksi melihat simbol mahkota kompas patah.

### M12 — The Last Tram | Ada (N16)
- Aktifkan dua breaker, ambil fuse melalui jalur aman, nyalakan lift. Ada menjelaskan overload jaringan pusat melalui diagram, bukan instruksi realistis kelistrikan. Jembatan akses D04 terbuka.
- Ada: "Kita hanya perlu alat ini bekerja kembali. Tidak perlu membuatnya jadi paling kuat."
  - "Beri tahu aku urutannya." → "Dua kotak bertanda, lalu panel utama. Aku tandai di jurnalmu."
  - "Bagaimana kalau mesin kembali bermasalah?" → "Ada jalur aman. Kita uji satu bagian dulu agar tidak membahayakan orang."
- **Selesai:** save shortcut, D04 unlock.
- **Combat & eksplorasi:** satu relay patrol di breaker kedua, timing serangan berbeda saat jalur rel terbuka. Dua interaksi dan lift sebagai transisi.

### M13 — Furnace of Echoes | Garran (N15)
- D04: pendingin → ventilasi → Furnace Warden. Ambil F04, manifest akhir dan peta rute relay yang lama ditutup. Isolde mengonfirmasi tanda tangan Archivist Caelen serta Vesper Quay. Simpul aktif tetapi tidak cukup untuk pusat.
- Garran: "Kau sudah menemukan pelakunya?"
  - "Namanya Caelen. Aku belum tahu niatnya." → "Bagus. Seseorang harus bertanggung jawab, tapi dengarkan bukti sampai selesai."
  - "Aku akan menghentikan mesin itu." → "Kalau mesin itu milik kita, semua orang harus ikut selamat. Jangan hancurkan jalan yang masih dibutuhkan."
- **Selesai:** C05, blueprint Embersteel, W06. Mira mengirim peta wilayah memorial. W05 belum dapat diakses karena relay mati; no skip.
- **Combat & reveal:** Furnace Warden memakai armor/vent; setelah menang, proyeksi samar bersiluet mahkota retak berbisik 'Satu jalan, satu kehendak.' N15 belum mengenali siapa; log tetap menunjuk Caelen dan rute memorial.

## CHAPTER V — Where the Names Remain

### M18 — The City of Candlelight | Vespera (N23)
- Tiba di Hollowrest; arkus aman dengan lampion, tetapi kabut menunjukkan bayangan Cairnback Basin. Penjaga memorial meminta pemain memeriksa daftar penumpang dan dua lentera bernama. Dengarkan sebuah gema "Masih ada yang menungguku."
- Vespera: "Tempat ini sepi, tapi bukan berarti tak ada yang hidup."
  - "Aku mencari Vesper Quay." → "Datang ke Mourning Hall. Nama kota itu masih ada, meski jalannya hilang."
  - "Apa penduduk di sini aman?" → "Selama lentera gerbang menyala, ya. Di luar, berjalanlah mengikuti batu penanda."
- **Selesai:** memorial key, M19. Rowan tidak langsung diberi berita belum terverifikasi.
- **Combat & eksplorasi:** orientation aman, lalu satu pocket Hound dekat gerbang dapat dilewati lewat marker alternatif; pertarungan mempersiapkan suasana, tidak ada jumpscare.

### M19 — Beneath the Ancient Ribs | Dacre (N24), Maeve (N25)
- Di Cairnback Basin, amati skeleton makhluk purba; cek tiga memorial marker, pertahankan pos dari dua encounter, bandingkan satu gema berulang dengan rekaman timeline. Maeve membuktikan suara mengulang pola, bukan percakapan hidup; log berisi Elin dan Alia di Vesper Quay.
- Maeve: "Kau ingin mendengar lagi? Aku mengerti. Tapi pola ini tidak pernah berubah."
  - "Kalau begitu, ini pesan terakhir mereka." → "Ya. Pesan itu masih berharga meski kita tidak bisa menjawabnya."
  - "Apa mungkin mereka masih hidup di tempat lain?" → "Aku tidak bisa menjanjikannya. Bukti yang kita punya hanya rekaman; aku tak mau memberi harapan palsu."
- **Selesai:** C06, akses D06. Pemain dapat menulis surat dengan jujur atau menunggu rekaman lengkap (flag letter_tone; Rowan tetap menerima bukti).
- **Combat & bukti:** tahan dua grup pendek Hound + Ash Mote/Husk, lalu cocokkan tiga rekaman. Log mencatat nama Avarn sebagai Warden yang disegel, dan menunjukkan gema Vesper bukan jiwa hidup.

### M20 — The Bell That Swallows Names | Vespera (N23)
- D06: puzzle urutan gema arsip, boss Bell-Eater, nonaktifkan resonansi palsu. Dapatkan R06, catatan bahwa relay dapat menyerap beban. Juru arsip Tavin menyalin pesan Elin yang terpotong; akhir pesannya masih di Atlas.
- Vespera: "Kau bisa membawa nama mereka keluar dari sini. Itu bukan berarti kau membawa mereka pulang."
  - "Aku akan menyampaikan pesan itu." → "Sampaikan dengan lembut. Orang yang menunggu sering lupa bagaimana menerima kabar."
  - "Aku ingin semua nama disimpan dulu." → "Tentu. Kita akan menyalinnya ke buku fisik sebelum berangkat."
- **Selesai:** blueprint Mournguard, W07. Jika ditulis, Rowan membalas "Terima kasih karena tidak berbohong padaku." Jika ditunda: "Kirimi aku kabar jika kau sudah yakin. Aku akan menunggu."
- **Combat & bukti:** Bell-Eater duel pulse/staff, puzzle autentisitas sebelum arena. R06 mengungkap pengaruh sinyal segel yang sama di rekaman, memberi alasan menghentikan manipulasi tanpa melupakan korban.

## CHAPTER VI — Islands That Hold Together

### M21 — A Harbor Above the Clouds | Neris (N27)
- Kapal udara transisi singkat membawa pemain ke Windwake Haven, Sailspire terbentang. Neris menunjukkan pulau kecil miring dan jalur ferry terhenti. Cek dua anchor dan minta Luma menyiapkan kain penanda.
- Neris: "Di sini, setiap pulau bergantung pada pulau di sebelahnya."
  - "Kalau satu anchor gagal, bagaimana?" → "Kita bagikan bebannya sebelum menarik terlalu keras. Jangan korbankan pulau yang lain."
  - "Aku belum pernah melihat tempat seperti ini." → "Pandanglah sebentar. Setelah itu, kita mulai bekerja."
- **Selesai:** akses Causeway, M22; satu beat harapan setelah horror.
- **Combat & eksplorasi:** clear satu guard di bridge untuk akses island; normal play ground aman. Pemandangan cerah menjadi payoff setelah horror.

### M22 — The Garden Without Weight | Luma (N28), Eren (N29)
- Kunjungi Driftgarden, susun tiga counterweight statis, bantu Eren tandai jalur ferry. Pulau tidak turun mendadak; lihat tanaman membaik ketika daya dibagi.
- Luma: "Satu anchor tidak harus menanggung seluruh taman."
  - "Kalau begitu, kita pakai semuanya bersama." → "Tepat! Itu prinsip yang dipakai para penenun angin sejak dulu."
  - "Bisakah cara ini diterapkan pada Starway?" → "Mungkin. Ambil diagram ini. Orang di Tempest Crown bisa mengujinya."
- **Selesai:** C07, kunci D07.
- **Combat & eksplorasi:** Anchor Crablet + Gale Sprite sebagai encounter campuran sebelum puzzle counterweight. Sebarkan anchor, lihat perbedaan positif dari pilihan Avarn.

### M23 — The Unmoored Garden | Neris (N27)
- D07: selaraskan tiga rune anchor, lawan Windkeeper, stabilkan pulau kebun. R07. Saksikan ferry kecil berisi warga kembali dan berpelukan (NPC idle gestur sederhana).
- Neris: "Kau membawa pulau itu kembali tanpa mengambil tempat milik yang lain."
  - "Jadi selalu ada jalan selain mengorbankan orang lain." → "Selalu layak kita cari, setidaknya."
  - "Aku membutuhkan bantuan semua orang untuk ini." → "Dan kau mendapatkannya. Itu bukan tanda kelemahan."
- **Selesai:** blueprint Windweave, W08. Surat Rowan: "Aku akan tetap di dermaga. Aku ingin sekarang tahu apa yang terjadi, bukan sekadar menunggu."
- **Combat & bukti:** Windkeeper cepat, glide dan counterweight membuka punish. R07 membuktikan prinsip bebas dan saling menjaga, bukan satu penguasa.

## CHAPTER VII — The Storm Between Us

### M24 — Under the Thunder | Commander Sable (N31)
- Galeshield Station aman di tengah badai. Baca meter relay, temui Kestrel dan cek dua marker Thunderwalk. Telusuri jadwal C08: mesin dapat diputus tanpa merobohkan seluruh Starway jika tiga relay aktif.
- Sable: "Kau datang pada waktu yang tidak nyaman. Bagaimana caramu bekerja dalam badai?"
  - "Aku akan ikuti instruksi dan rute aman." → "Bagus. Ikuti simbol terang; jangan mengejar jalur yang belum kita buka."
  - "Aku membawa diagram dari Aeralis." → "Itu kabar terbaik hari ini. Kestrel akan membantu mengujinya."
- **Selesai:** blueprint prosedur, M25.
- **Combat & eksplorasi:** bersihkan Golem/Static Mote pada satu weather marker; cek marker kedua tenang, prakiraan jadi clue hazard berikut.

### M25 — A Path Through Rain | Kestrel (N32)
- Rainveil Steps: selaraskan tiga penanda aliran, menyalakan safe beacon dengan bantuan technician; lawan satu encounter, buka Broken Conductor. Dapatkan kode prosedur.
- Kestrel: "Kalau jalur pusat dimatikan begitu saja, kita kehilangan semua simpul."
  - "Kita nyalakan relay dulu." → "Tepat. Setelah itu aliran akan berpindah sebelum pusat kita hentikan."
  - "Apa ada pilihan yang lebih cepat?" → "Ada, tapi bukan yang aman. Yang ini memberi semua wilayah waktu untuk menyesuaikan diri."
- **Selesai:** D08 unlock.
- **Combat & eksplorasi:** defense singkat terhadap elite Thunderclad-like relay patrol (pakai rig/perilaku reusable); tiga penanda aliran setelah encounter, bukan puzzle berulang.

### M26 — The Sound of Clear Skies | Sable (N31)
- D08: puzzle arah aliran, aktifkan pilar, lawan Tempest Conductor; R08. Ikuti cahaya menara Stormneedle saat awan membuka jalan Skyglass.
- Sable: "Semua relay siap. Sekarang kau punya kesempatan menghentikan Atlas tanpa menghancurkan jaringan."
  - "Aku akan membawa Caelen pulang agar ia bertanggung jawab." → "Bagus. Membawa kebenaran pulang juga bagian dari tugas kita."
  - "Aku harap ia mau mendengarkan." → "Cobalah. Kalau tidak, kau masih bisa menghentikan mesin."
- **Selesai:** blueprint Stormlink, C08, W05. Semua tujuh waypoint lokal stabil. Mira mengirim pesan terakhir: "Apa pun yang terjadi di sana, pulanglah."
- **Combat & bukti:** Tempest Conductor menyalurkan charge ke pilar; setelah kemenangan, record asli menegaskan Avarn sengaja memperparah Vesper dan manipulasi Caelen. Relay R08 mensiapkan counter kekuatan Avarn.

## CHAPTER VIII — Beyond the Horizon

### M14 — Above the Cloudline | Arielle (N19)
- Astral Refuge: pengungsi, foto/simbol kota yang hilang, memorial. Edda membenarkan Alia & Elin berada dalam daftar perjalanan terakhir. Pemain memberikan salinan arsip W06; Arielle menjelaskan Caelen menolak menutup Echo Loom.
- Arielle: "Dia mengira kalau gema itu cukup keras, orang yang hilang akan kembali."
  - "Aku bisa mengerti mengapa ia ingin percaya." → "Aku juga. Tapi sekarang orang-orang lain kehilangan rumah karena keputusannya."
  - "Ia harus dihentikan." → "Ya. Kita tetap harus mendengarnya dan mengambil bukti."
- **Selesai:** M15. Edda bersedia menyimpan nama yang dibawa pulang.
- **Combat & eksplorasi:** breather di refuge untuk mendengar saksi, lalu satu Sentry encounter opsional di sisi terrace sebagai latihan fase final.

### M15 — Four Points of Light | Soren (N20)
- Echo Terraces, align three lenses memakai empat F01–F04; tiga relay R06–R08 wajib aktif. Perbaiki Echo Bridge. Soren menjelaskan F = kunci konfigurasi; R = kapasitas distribusi. Tidak mengonsumsi item.
- Soren: "Ini bukan cara tercepat, tapi kita bisa memutus Atlas tanpa memutus kota-kota."
  - "Kau yakin?" → "Aku sudah menguji diagramnya dengan relay lain. Kali ini kita punya bukti."
  - "Kalau ada yang perlu kubantu sebelum masuk, katakan." → "Pastikan ketiganya menyala. Aku akan menjaga jalur dari sini."
- **Selesai:** D05 unlock; checkpoint, prompt final story.
- **Combat & eksplorasi:** 2 encounter (Sentry, Prism Mote, Lost Atlas Construct) di bridge. Lens alignment memastikan relay aktif dan dunia tidak runtuh saat duel final, bukan cara otomatis mengalahkan Avarn.

### M16 — The First Warden | Arielle → Caelen → Avarn (N19/N22/N35)

- **Entry:** D05 Skyglass Observatory. Lawan dua kelompok campuran Echo Sentry, Prism Mote, Lost Atlas Construct, Horizon Lancer. Satu short node alignment memverifikasi F01–F04 dan R06–R08. Checkpoint sebelum arena; log wajib tiga (bukti tidak bergantung side quest).
- **Investigation payoff:** log pertama laporan Vesper menunjukkan Avarn memperparah penguncian rute demi kekuasaan; log kedua adalah rekaman asli Alia/Elin, pola yang jatuh pada tanggal lama; log ketiga memperlihatkan Caelen mengaktifkan Atlas meski tahu wilayah lain akan terdampak. Makna simbol mahkota patah terjawab. 
- **Konfrontasi Caelen:** "Kalian tidak tahu rasanya mendengar suara seseorang yang sudah tidak bisa kalian temui."
  - "Aku tidak akan menghapus kenanganmu. Aku akan menghentikan apa yang menyakiti orang lain." → "Kau bicara seolah keduanya bisa dipisahkan. Tapi... buktimu memang benar."
  - "Ada ribuan orang yang masih bisa kita selamatkan." → "Aku tahu. Aku hanya terus berharap ada waktu untuk menyelamatkan satu orang lagi."
- Segel retak, Avarn bangkit dari stasis. Ia tampil dengan armor indigo, cincin mahkota kompas rusak, dan bilah Terminus. Caelen bertanya mengapa janjinya tidak terwujud. Avarn menjawab: "Kau bekerja untuk membuka jalan bagiku, bukan untuk mereka yang sudah tiada." Caelen memilih mempertahankan relay bersama Soren. Tidak ada redemption otomatis: ia membantu mengoreksi kerusakan tetapi tetap bertanggung jawab.
- **Konfrontasi Avarn:** "Aku membuka jalan pertama di dunia ini. Kota-kota tumbuh karena aku. Apa hakmu memutuskan ke mana mereka boleh pergi?"
  - "Mereka tidak membutuhkan izin untuk pulang." → "Kalau begitu, buktikan bahwa kau bisa menjaga jalan-jalan itu tanpa aku."
  - "Kekuatanmu bukan alasan untuk menguasai semua orang." → "Ketika kekacauan datang, mereka semua akan memohon padaku."
  - "Aku akan menghentikanmu." → "Datanglah. Mari lihat apakah gelar petualang itu lebih dari sebuah lambang."
- **Final legendary boss B05 — Avarn, the First Warden (combat langsung 3 fase):**
  1. Legendary Duel — Avarn menggunakan bilah Terminus, tebasan bertahap, feint/guard, lunge, parry/dodge/recovery. Pemain harus menembus pertahanannya.
  2. Sovereign of Roads — kekuatan Starway menghasilkan lane cuts, perpindahan yang terlihat, echo tebasan tertunda, crown pulse; relay menjamin ada safe gap dan membuka recovery, bukan menang otomatis. 
  3. The Crown Falls — Avarn memecahkan mahkota dan menyatukan daya ke bilah; fast duel terukur, overhead finisher telegraph dan long recovery. Skill pemain menentukan hasil. Tidak ada wajib perfect parry, QTE, atau puzzle pengganti pertarungan.
- **Final defeat:** Avarn tersungkur, tidak mampu merebut junction yang energinya sudah tersebar. Ia berkata, "Kau akan kehilangan seseorang lagi. Lalu kau akan mengerti." 
  - "Kehilangan tidak memberiku hak untuk mengambil kebebasan orang lain." → "Kau memilih jalan yang sulit..."
  - "Aku tidak akan membiarkan siapa pun menggunakan rasa kehilangan sebagai alasan." → "Kalau begitu, bawa keyakinanmu itu sampai akhir."
  - "[Simpan senjata dan hentikan otoritasnya.]" → "Jadi... kau tidak akan tunduk." 
- Pemain menonaktifkan seal otoritas yang telah runtuh akibat kemenangan; para Warden menyegel Avarn kembali dalam core inert, tanpa kuasa, tidak bisa bertarung lagi. Ia dikalahkan benar-benar oleh pemain, bukan diselamatkan oleh cutscene. **Atlas Engine adalah perangkat lingkungan, bukan boss final HP bar.** Caelen dan Arielle berada di safe chamber untuk penutupan.
- **Selesai:** Core Seal personal, Warden's Remnant blueprint (armor/cosmetic entitlement, not weapon tier), chapter-clear boss loot, checkpoint retry (pilihan dialog skip saat retry); M17. Rincian moveset, visual, kekuatan dan counter di [Boss Encounters](../combat/BOSS_ENCOUNTERS.md).

### M17 — Beyond the Horizon | Caelen, Arielle, Rowan, Mira, Ilyas (N22/N19/N02/N01/N03)
**Adegan ruang final (SAFE sesudah boss; skip dialog tersedia, jurnal menyimpan ringkasan).**
1. Avarn telah dikalahkan dan disegel tanpa otoritas Starway. Atlas Engine stabil sementara lewat relay, tetapi Echo Loom masih mengulang gema Vesper. Caelen memutar rekaman terakhir Alia: "Ayah, kalau kapal bantuan datang, beri mereka alamat yang benar. Jangan suruh mereka mencari aku terus." Elin terdengar di kanal terpisah: "Kalau pesan ini sampai ke mercusuar, bilang ke Ayah aku sudah mencoba. Aku tahu jalan pulangnya."
2. Caelen meminta pemain memberinya satu menit. Ia telah melihat sendiri bahwa Avarn memperdayanya, tetapi mengakui bahwa keputusannya sendiri turut merusak jaringan. Ia membuka log dan melihat tanggal yang selalu sama. Pemain menunjukkan bahwa pesan yang dianggap respons baru adalah rekaman lama. Ia akhirnya mengakui: "Aku menjadikan kehilangan ini alasan untuk menyakiti orang lain. Aku tidak bisa mengambil kembali apa yang sudah kulakukan."
3. **Pilihan tanggapan, bukan pilihan membangkitkan orang:**
   - "Kita simpan nama mereka. Sekarang, lepaskan mesin itu." → Caelen: "Aku tidak tahu bagaimana caranya berhenti menunggu. Tapi aku akan mencoba." Flag final_tone=compassion.
   - "Kau harus memperbaiki apa yang masih bisa diperbaiki." → "Kau benar. Aku akan menyerahkan seluruh catatanku dan menjelaskan semuanya pada guild." Flag final_tone=accountability.
   - "Aku juga tidak ingin melupakan mereka." → "Kalau kau sanggup mengingat mereka tanpa menahan dunia, mungkin aku juga bisa belajar." Flag final_tone=remembrance.
4. Pemain menetapkan **salinan arsip** (bukan menjalankan ulang gema): menyimpan pesan sebagai arsip pribadi bagi keluarga atau memasukkan daftar nama yang telah diizinkan keluarga ke memorial umum.
   - "Biarkan keluarga membaca pesannya sendiri." → Edda: "Aku akan menjaga salinannya dan mengirimnya kepada mereka." Flag memorial=private; memorial publik hanya nama yang telah disetujui.
   - "Mari kita buat tempat untuk mengenang mereka." → Edda: "Aku akan membuka daftar nama yang telah mereka izinkan. Tak seorang pun harus hilang dari sejarah." Flag memorial=public; same world layout, extra inscription/diary.
5. Caelen secara sukarela menutup proyeksi dan menggunakan prosedur relay untuk mengembalikan daya, pemain mengaktifkan junction akhir. Gema tidak kembali. Energi menyebar, tampak delapan menara mulai menyala. Caelen tidak gugur atau bebas begitu saja; Arielle menawarkannya menyerahkan diri dan membantu rekonstruksi di bawah pengawasan. Ia berkata: "Aku akan mengatakan yang sebenarnya. Semua kenyataan, bukan bagian yang nyaman." Pilihan tone mengubah dialog, bukan hukuman/loot atau kondisi dunia.
6. **Scene pulang (Luminara Harbor, senja):** Mira menyambut pemain bukan sebagai pahlawan terpilih, tetapi petualang yang menyelesaikan amanah. Ilyas memberikan kompas pemain yang sekarang menyimpan delapan tanda wilayah. Mereka berjalan ke dermaga dengan kamera pendek atau fade.
7. Rowan menunggu di ujung dermaga. Pemain menyerahkan rekaman Elin yang disalin ke surat; Rowan membaca tanpa voice mimic, menahan jeda: "Selama ini aku menyalakan lampu itu karena kupikir dia akan melihatnya. Aku takut kalau lampu padam, artinya aku berhenti mencintainya."
   - "Kau tidak berhenti mencintainya hanya karena kau berhenti menunggu." → Rowan: "Aku belum terbiasa mendengarnya. Terima kasih sudah pulang dan membawakannya padaku."
   - "Dia membantumu menjaga cahaya itu, sampai akhir." → Rowan: "Dari kecil dia selalu ingin membantu orang menemukan jalan. Aku bangga padanya."
   - "[Duduk di samping Rowan.]" → Rowan: "...Temani aku sebentar, ya. Sebentar saja." (kamera diam pada laut.)
8. Rowan memindahkan nama Elin dari papan **Belum Kembali** ke buku memorial. Ia tidak mematikan mercusuar navigasi; ia memadamkan **lentera kecil pribadinya** di dermaga, lalu menyalakan lampion baru untuk semua orang yang masih mencari jalan pulang. Liora membawa dua cangkir, satu untuk Rowan dan satu untuk pemain, tidak lagi menyisakan kursi untuk Elin. Dialog Liora tergantung flag S04; jika belum, Mira menyediakan surat identifikasi otomatis.
9. Ilyas menambahkan satu titik kosong pada peta bertuliskan "Vesper Quay — diingat, bukan dilupakan"; namanya tidak dihidupkan sebagai biome. Mira mengucapkan: "Selamat datang kembali." Kamera menampilkan langit senja dan mercusuar yang normal. Kredit singkat; judul **Beyond the Horizon**.

**Hasil akhir wajib:** Avarn benar-benar dikalahkan dalam combat dan kehilangan otoritasnya; jalur hidup, orang yang telah hilang tidak dihidupkan kembali, Caelen menghadapi konsekuensi, Rowan menerima fakta kedukaan, pemain tetap bebas menjelajah. Gelar Wayfarer, satu kompas cosmetic universal, blueprint/EXP final, memorial journal. Tidak ada ending gagal karena memilih dialog berbeda. Pengalaman emosional berasal dari perkenalan dan surat-surat sejak M01, bukan mendadak memaksa karakter mati.

## 3. Epilog & postgame

- Pemain kembali di Luminara Harbor; main quest selesai, tidak otomatis teleport ke NG+. Tombol Continue membuka dunia normal. Semua region yang sudah dirilis/terbuka dapat dikunjungi via Starway. D01–D08 replayable sebagai "guild challenge" dengan boss instance/rekonstruksi arsip, bukan mengulang kejadian secara kanon. D05 Atlas Trial tidak membebaskan Avarn, hanya reenactment dari data. Field boss dan elite bisa dilawan opsional.
- Perubahan per-player: lampu menara menyala normal, dialog check-in, barang pasar tersedia, ketegangan kabut/badai berkurang melalui local overlay, memorial terbuka. Jangan ubah shared server sampai memblokir pemain yang belum tamat.
- Rowan kembali melatih petualang, memilih membicarakan Elin kapan ia mau. Ilyas mengerjakan peta baru, Mira membuka kontrak non-cerita. Caelen tidak menjadi merchant eksklusif; berada di ruang archive terawasi dan menulis kesaksian. Edda menjaga arsip.
- S14 First Route Home menjadi epilog quest opsional: surat diantar ke salah satu hub, kembali dan dengar ucapan. Side quest lain dan guild jobs tetap tersedia; flag/actor setelah quest disesuaikan, pemain tidak kehilangan layanan.
- Teaser ekspansi opsional: titik cahaya di luar batas peta dan kontrak penjelajahan tanpa mencabut makna ending atau membatalkan kehilangan. Tidak wajib untuk rilis.
