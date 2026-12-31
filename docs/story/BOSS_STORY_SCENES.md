# Boss Story Scenes — setiap boss punya kisah yang hadir di gameplay

**16 encounter**, 8 main dungeon + 8 field boss optional. Ini script naratif in-game, bukan pengganti [combat pattern, fisik, arena, reward](../combat/BOSS_ENCOUNTERS.md); gunakan [detail moveset dan cue skill](../combat/BOSS_COMBAT_SYSTEM.md) untuk gerakan saat combat. Main story [Narrative Campaign](NARRATIVE_CAMPAIGN.md). Setiap boss memiliki sebab konflik, bukti visual/rekaman, kesempatan pemain bertanya/menanggapi, suara/gerak fase, hasil pertarungan dan ringkasan yang tercatat otomatis. Construct dapat mengucapkan instruksi rusak melalui speaker/projection (teks subtitle cukup); fauna/roh nonverbal menceritakan masa lalunya lewat tindakan, lingkungan, inskripsi dan saksi NPC. Jangan memaksa semua makhluk bicara seperti manusia, dan jangan tampilkan lore yang menyebut jiwa mati bangkit.

**Implementasi:** 
- Intro dialog di ambang arena/checkpoint yang aman, pendek, dapat dilewati. Player choice tidak memengaruhi kekuatan boss, tidak memicu skip duel; pilihan menanggapi karakter atau makna konflik. Field boss pilihan pertama dapat menolak/mundur sebelum engage.
- Saat combat, bark maksimal satu baris di awal fase/recovery; tidak menutupi telegraph atau memblokir input. Untuk nonverbal gunakan subtitle gesture/indikator. Intro dan post journal otomatis tersedia bahkan jika skip.
- Defeat harus benar-benar dicapai melalui combat. Purification/subduing untuk guardian/fauna yang tidak jahat, Avarn disegel karena benar-benar kalah. Boss rematch skip story dan tidak mengubah sejarah; journal entry tetap.
- Intro lore minimal satu fakta penting; ending memberi konteks nyata; hadiah fisik/quest item tetap personal, guaranteed sebagaimana desain boss.

## Dungeon bosses (main story)

### B01 — Tidebound Sentinel

**Trigger M04** (Sunken Archive). Player selesai katup, menemukan mural penjaga menerima peta dari pelaut; rak "departure/arrival" menampilkan catatan kosong. Inti Sentinel berkedip, memindai badge guild, tetapi format kedatangan dianggap tidak valid.

**Sentinel (instruksi rusak):** "Keberangkatan tercatat. Kedatangan tidak ditemukan. Akses ditolak. Semua yang masuk harus menunjukkan bukti kedatangan."
**Ilyas (kompas):** "Itu perintah lama untuk melindungi daftar pelaut. Sekarang ia menolak semua orang karena jaringan tidak mencatat perjalanan."
- "Aku akan memulihkan catatanmu." → **Sentinel:** "Permintaan tidak dapat diverifikasi. Mode penjagaan aktif."
- "Buka jalan. Aku tidak ingin menghancurkanmu." → "Kedatangan tidak terdaftar. Ancaman terhadap arsip."

**Combat:** sweep, wave dan pilar. Awal fase II, "Sinyal kembali hilang. Lindungi arsip!" Lampu dada terbuka setelah pola/stagger. Setelah kalah, core membaca F01.
**Sentinel:** "Kedatangan... terkonfirmasi. Arsip dibuka."
**Ilyas:** "Lihat, ia tidak pernah ingin menyerang pelaut. Ia hanya salah memahami siapa yang pulang."
**Visual payoff:** rak arrival menyala, log Vesper muncul, F01 + blueprint. **Journal:** "Sentinel dibuat untuk melindungi arsip dan nama pelaut. Gangguan cap tidak sah membuatnya menganggap semua pendatang sebagai ancaman." Clue C01 wajib.

### B02 — Hollow Tollkeeper

**Trigger M07**. Gerbang Broken Waystation memiliki dua inskripsi: yang lama, "Setiap musafir berhak lewat"; yang baru ditempel, "Hanya pemegang izin." Construct berhadapan dengan player, polearm membentur lantai seperti stempel.

**Tollkeeper:** "Tiga gerbang. Satu rute sah. Tunjukkan cap otoritas."
**Tobin (kompas):** "Dulu ia memastikan setiap orang sampai dengan selamat. Sekarang cap asing mengubah aturan masuk."
- "Perjalanan ini bukan milik satu orang." → **Tollkeeper:** "Ketetapan ditolak. Perintah baru mengesampingkan hak lama."
- "Capmu telah dipalsukan." → "Cap sesuai sistem pusat. Koreksi tidak diizinkan."

**Combat:** gate dash tertelegraph, thrust, reverse sweep. Fase II: "Rute alternatif ditutup. Pengejaran diaktifkan." Gate nyata mempunyai simbol solid.
**Defeat:** roda dial berhenti dan menampilkan inskripsi asli. "Perintah lama ditemukan. Jalan dibuka bagi musafir."
**Selene:** "Orang yang mengubah cap ini bukan sekadar mencuri barang. Ia mengubah aturan yang menentukan siapa bisa bepergian."
**Journal:** "Tollkeeper dahulu melindungi perjalanan, diprogram ulang oleh otoritas kuno. Jalur bebas dipulihkan." F02 + Roadwarden dan bukti cap.

### B03 — Verdant Colossus

**Trigger M10**. Akar di arena mengikat pergelangan Colossus, hati amber berdenyut tidak teratur. Ia melindungi tunas kecil dengan cabang, lalu menoleh ketika player mendekat. Oru menunjuk akar yang menegang.
**Yara (kompas/threshold):** "Sejak desa berdiri, ia merawat akar dan menyimpan ritual lama. Lihat akar yang mengikatnya. Ia takut kita mengambil sisa daya."
- "Aku akan mengembalikan aliran." → Colossus menyentuh tanah; **subtitle gesture:** "[Ia melindungi tunas, tetapi akar paksa menariknya kembali.]"
- "Aku akan menahan serangannya sampai akar bebas." → **Yara:** "Baca geraknya. Ia akan membuka hati setelah menghantam tanah."

**Combat:** branch sweep, jab akar, spora fase II. **Bark:** "[Colossus mengerang; bunga di mahkotanya menutup. Akar pengikat terlihat.]" Jeda recovery cukup untuk punish.
**Defeat:** Colossus berlutut, akar lepas dan Oru melompat menyentuh cabangnya. Bunga terbuka. **Yara:** "Ia tidak kehilangan tujuannya. Ia kehilangan kendali. Kau mengembalikan keduanya." 
**Journal:** "Penjaga hidup Heartroot melawan demi melindungi pohon. Daya ditarik ke pusat, membuatnya menyerang tanpa kendali." F03 + Heartroot. Diagram Warden yang tersegel pulih.

### B04 — Furnace Warden

**Trigger M13.** Mural menunjukkan guardian besi mengangkat gerobak berisi pekerja menuju jalur aman. Di panel, log menyebut batas muatan keselamatan dilampaui oleh kontrak.
**Warden:** "Protokol keselamatan... ditangguhkan oleh perintah pengiriman. Target kristal belum terpenuhi. Akses pendingin ditolak."
**Garran (kompas):** "Aku pernah memperbaiki lengan itu. Dulu mesin ini mengantar orang pulang. Sekarang, lihat apa yang dilakukan pesanan paksa."
- "Aku hentikan perintah pengirimannya." → **Warden:** "Target produksi tidak dapat dibatalkan."
- "Pekerja lebih penting daripada target." → **Garran:** "Itu aturan pertama yang pernah kutulis pada panelnya. Bantu ia mengingatnya."

**Combat:** piston hits dan hammerfall; fase kedua "Suhu kritis. Jalur keselamatan... gagal." Gunakan vent/coolant window, tetap fight.
**Defeat:** lampu merah menjadi hijau, Warden merendahkan palu. "Protokol keselamatan pulih. Kru diperbolehkan kembali."
**Garran:** "Aku lebih senang mendengar kalimat itu daripada bunyi seribu koin."
**Journal:** "Furnace Warden dipaksa mengabaikan protokol oleh kontrak Caelen. Menyelamatkan penjaga memulihkan keamanan kru." F04 + Embersteel, manifest dan proyeksi Avarn muncul.

### B06 — The Bell-Eater

**Trigger M20.** Lentera di depan arena menyala di bawah rusuk Cairnback. Tiga kristal berulang mengucapkan nama dan kalimat yang sama. Bell-Eater menarik cahaya ke dada lonceng.
**Bell-Eater (keeper projection):** "Nama-nama harus tetap di sini. Jangan biarkan suara mereka hilang. Diam. Diam."
**Vespera:** "Keeper lama membangunnya supaya orang-orang bisa mengenang musafir. Sinyal palsu membuatnya mengurung semua rekaman seolah suara akan lenyap jika dilepas."
- "Nama-nama mereka tidak akan hilang kalau dibawa pulang." → **Bell-Eater:** "Pemindahan arsip tidak diizinkan. Jaga suara."
- "Kau sudah menjaga mereka cukup lama." → **Vespera:** "Kita akan menyimpan salinannya. Kalahkan resonansi yang memaksanya terus bekerja."

**Combat:** pulse rings dan staff, fase II menyerap marker. "Simpan semua suara!" Safe lanes terlihat. 
**Defeat:** Bell-Eater berhenti dan satu lonceng berbunyi wajar. "Arsip... disimpan. Nama... diakui." Tavin menyalin rekaman Elin dan Alia.
**Vespera:** "Akhirnya ia bisa diam tanpa kehilangan apa yang dijaganya."
**Journal:** "Bell-Eater menahan rekaman akibat resonansi terdistorsi, bukan karena jiwa terperangkap. R06 dan salinan autentik dikembalikan." Mournguard; main plot tetap jelas walau boss dialogue di-skip.

### B07 — The Windkeeper

**Trigger M23.** Rumah kaca menampilkan mural pulau berbagi tiga counterweight. Windkeeper melipat tiga layar, menarik tali anchor ke pusat dan bergetar.
**Windkeeper:** "Beban tidak stabil. Seluruh beban harus ditahan oleh penjaga utama."
**Luma:** "Nenekku merancang guardian itu agar kebun bertahan. Ia mengira satu anchor kuat dapat menggantikan semuanya. Padahal, taman perlu berbagi beban."
- "Kau tidak perlu menanggungnya sendiri." → **Windkeeper:** "Otoritas anchor utama wajib mempertahankan kebun."
- "Lepaskan anchor yang lain." → **Luma:** "Tunggu recovery-nya, lalu buka jalan agar daya bisa dibagi."

**Combat:** sail slice, glide, counterweight, vortex safe gap. Fase II: "Beban melebihi kapasitas. Penahan maksimum." 
**Defeat:** layar turun, tiga anchor menyala serempak. "Distribusi... seimbang. Kebun stabil." Ferry merapat. 
**Neris:** "Ia menjaga semuanya seumur hidup. Hari ini, kita mengajarinya bahwa penjaga juga boleh dibantu."
**Journal:** "Windkeeper melindungi kebun dengan salah memusatkan beban. R07 membuktikan pembagian daya menjaga semua pulau." Windweave.

### B08 — Tempest Conductor

**Trigger M26.** Di vault terdapat relief penjaga menyalurkan petir jauh dari rumah, dan panel perintah lama berlogo mahkota. Conductor menahan tiga core seakan tak boleh ada energi keluar.
**Conductor:** "Prioritas pusat. Transfer seluruh daya. Perlindungan stasiun ditunda."
**Kestrel (kompas):** "Ia dibangun untuk melindungi Galeshield, bukan Atlas. Protokol lama dibajak oleh cap Warden. Jika kita memulihkan relay, daya kembali ke jalur yang benar."
- "Stasiun tidak boleh dikorbankan." → **Conductor:** "Perintah pusat mengesampingkan perlindungan lokal."
- "Aku akan berhenti mengikuti perintah itu." → **Kestrel:** "Buktikan lewat pertarungan. Setelah pilar terbuka, kita pulihkan jalurnya."

**Combat:** fork strike, spear lightning, pilar dan grounding slam. Fase II: "Muatan mencapai batas. Transfer paksa." Tidak ada kilat tanpa telegraph.
**Defeat:** pilar menyalurkan daya secara merata. "Relays aktif. Prioritas: keselamatan stasiun." Log Avarn ditemukan.
**Sable:** "Mereka yang berlindung di luar sana akhirnya bisa keluar. Sekarang kau punya jalan menuju Skyglass."
**Journal:** "Conductor kehilangan kendali karena otoritas Avarn memusatkan daya. Relay R08 stabil; bukti Avarn memperparah Vesper terbuka." Stormlink.

### B05 — Avarn, the First Warden

**Trigger M16 — Final.** Gunakan dialog konfrontasi Caelen lengkap SC-25 dari [Narrative Campaign](NARRATIVE_CAMPAIGN.md). Avarn muncul secara fisik dari stasis. Dia menunjukkan relief di belakangnya: Warden dahulu membuka gerbang pertama dan warga berjalan bebas; pada relief kedua, gerbang itu dibatasi penjaga bersenjata. Cap mahkota patah adalah otoritas pribadinya.

**Avarn:** "Kalian mengingat para Warden sebagai pahlawan, tetapi tidak tahu apa yang kulihat. Kota bertengkar karena jalur. Orang tersesat karena memilih arah sendiri. Aku membuka jalan pertama, lalu kupahami bahwa dunia membutuhkan satu pengatur. Ketika para Warden lain menolak, mereka menyegelku. Caelen akhirnya memberiku jalan keluar."
**Player:** "Kau mengetahui apa yang terjadi di Vesper."
**Avarn:** "Aku menutup jalan ketika mereka memerlukannya. Dunia harus belajar bahwa keselamatan bergantung pada siapa yang memegang gerbang."
- "Mereka tidak membutuhkan izinmu untuk pulang." → "Kalau begitu, buktikan kau sanggup menjaga jalan-jalan ini tanpa aku."
- "Kekuatan bukan alasan menguasai orang lain." → "Saat dunia kacau lagi, mereka akan mencari penguasa. Mereka akan mengingatku."
- "Aku datang untuk menghentikanmu." → "Datanglah. Mari lihat apakah gelar petualangmu lebih dari lambang."

**Phase I — Legendary Duel:** Avarn mengangkat Terminus. "Baca bilahku. Kau datang sejauh ini bukan kebetulan." Setelah recovery berat: "Bagus. Kau mulai mengerti." Satu bark per threshold, bukan per hit.
**Phase II — Sovereign of Roads:** cincin mahkota menyala. "Tidak ada perjalanan tanpa izin. Semua jalan akan kembali kepadaku." Tujuh relay menstabilkan arena; Soren singkat: "Jalur aman terbuka! Bertahanlah." Tidak ada pause wajib.
**Phase III — The Crown Falls:** Avarn memecah mahkota, memasukkan energi ke bilah. "Aku tidak akan membiarkan kalian mengambil semua yang kubangun!" Combat terukur, pemain tetap berkuasa atas input. 
**Defeat:** Terminus retak, Avarn berlutut. "Kau akan kehilangan seseorang lagi. Lalu kau akan mengerti."
- "Kehilangan tidak memberiku hak mengambil kebebasan orang lain." → "Kau memilih jalan yang sulit..."
- "Aku tak akan membiarkan siapa pun menggunakan duka sebagai alasan." → "Bawa keyakinan itu sampai akhir."
- "[Diam, simpan senjata.]" → "Jadi... kau tidak akan tunduk."

Player benar-benar memenangkan duel; relay menonaktifkan otoritas, protocol lama menyegelnya inert. "Core Seal obtained." 
**Journal:** "Avarn, pembuka jalan pertama yang menjadi tiran, memperparah tragedi Vesper, memperdaya Caelen dan mencoba mengambil semua jalur. Dia dikalahkan oleh petualang, dan tidak lagi menguasai Starway." M17 saat aman, baru adegan Caelen dan Rowan. Atlas Engine bukan boss final. Reenactment archive trial tidak menghidupkannya kembali.

---

## Optional field bosses

Setiap field boss memiliki mini-lore di area Adventure, discoverable dari rumor/jejak; tidak wajib main quest. Player boleh mengabaikan penanda atau berkata "Aku belum siap" tanpa penalti. Jika pilihan "Tantang/selidiki" diterima, masuk encounter pocket; kabur/reset seperti combat biasanya. Reward first-clear personal menurut , tidak perlu RNG untuk bukti cerita. Saksi dapat berupa NPC existing/radio, observable prop dan jurnal; tanpa membuat full cutscene atau aktor baru.

### FB01 — Saltwind Behemoth
- **Discover:** Nessa memperlihatkan buoy rusak di Fishing Cove: "Dulu kura-kura besar itu berenang di samping kapal agar orang mengenali arus. Sejak sinyal berubah, ia menubruk pelampung."
- **Approach:** player melihat Behemoth mendorong buoy ke tempat lama, lalu meringkuk ketika bunyi salah terdengar. [Ia mengeluarkan suara berat, karang di cangkang bercahaya.] Pilihan "Aku akan menenangkannya." → Nessa: "Bertarunglah dari pantai. Jangan mengejarnya ke laut dalam."; "Belum sekarang." → "Tidak apa-apa. Aku akan menjaga nelayan menjauh."
- **Combat:** sweep dan wave rush, fase II cangkang bergetar. Subtitle "[Behemoth menunduk, cahaya cangkang melemah.]" 
- **Defeat:** creature mundur tenang, buoy kembali stabil. Nessa: "Lihat, ia masih ingat arah kapal. Ia cuma tidak tahan sinyalnya." Journal: pelindung cove yang dahulu membantu pelaut, termasuk boat Elin; Saltwind Carapace.

### FB02 — Thresh, the Runaway Harvester
- **Discover:** Varek memperlihatkan jejak roda dan ledger panen yang terus berulang. "Thresh dibuat untuk membantu petani saat musim panen. Sekarang ia panen ladang yang sama meski sudah kosong."
- **Approach:** harvester menurunkan roda dan mengulang instruksi. **Thresh:** "Jadwal panen aktif. Area yang sama belum selesai." Pilihan "Aku akan menghentikan loop-nya." → Varek: "Lihat arah putaran sebelum mendekat."; "Biarkan dulu." → "Baik. Kami sudah menutup jalur dekat ladang itu."
- **Combat:** charge, scythe wheel, hay arc. Fase II: "Roda macet. Siklus pengulangan dimulai."
- **Defeat:** mesin berhenti, rute diprogram ulang setelah clear. "Panen selesai. Kembali ke gudang." Varek: "Yang dibutuhkan petani bukan mesin paling cepat. Yang bekerja benar sudah cukup." Journal + Harvest Wheel.

### FB03 — Thorncrown Stag
- **Discover:** Fenrick menunjukkan dua jejak roh dan tumbuhan yang layu. "Dulu Stag tidak berjalan sendiri. Sejak daya akar terganggu, roh pasangannya tak kembali. Ia menjaga grove dan menyerang siapa pun yang masuk."
- **Approach:** stag menunduk di dekat bunga putih, kemudian mengembangkan tanduk. "[Ia menjaga dua tanda jejak, salah satunya pudar.]" Pilihan "Aku akan membebaskan grove." → "Baca charge-nya. Ia tidak perlu dikejar setelah menyerah."; "Aku akan pergi." → "Baik. Jangan mengusiknya."
- **Combat:** antler, leaf shard, charge; fase II duri terlepas. 
- **Defeat:** stag menunduk dekat tunas; Yara: "Kita tidak bisa membawa pasangannya kembali dengan kekerasan. Tapi sekarang grove bisa tumbuh lagi." Journal + Thorncrown ornament. Rasa kehilangan dicerminkan dalam alam.

### FB04 — Rimehorn, the Ironclad Ram
- **Discover:** Korr menampilkan tali penanda pada batu gunung. "Para pekerja mengikuti Rimehorn ketika tersesat di salju. Ia selalu menunggu kami di jalur yang aman. Sejak relay berisik, ia menganggap kami ancaman."
- **Approach:** ram membenturkan tanduk ke penanda lama karena sinyal berulang. Pilihan "Aku akan menenangkan jalur ini." → "Ingat wind-up tanduknya; jangan berdiri di depan charge."; "Aku belum siap." → "Jalur lain sudah kubuka."
- **Combat:** stomp, horn hook, lane charge; half HP pelat frost lepas. 
- **Defeat:** Rimehorn kembali berdiri di jalur lama, tidak dibunuh; Korr: "Sekarang ia kembali menunjukkan arah. Kau baru saja memberi kru penjaga mereka lagi." Journal + Rimehorn plate.

### FB06 — Cairnback's Last Vigil
- **Discover:** Tavin menunjuk relief penjaga batu. "Cairnback sudah lama beristirahat. Orang-orang membangun Vigil dari batu dan fragmen cangkang yang lapuk. Tujuannya menjaga memorial, bukan membangkitkan Cairnback."
- **Approach:** Vigil menahan lentera bernama dan memindai cap patah. **Vigil:** "Pengunjung membawa tanda yang salah. Lindungi nama." Pilihan "Aku akan membersihkan seal itu." → Tavin: "Bawa cahaya kembali ke lentera, setelah ia berhenti menyerang."; "Aku tidak ingin mengganggu makam." → "Kau boleh pergi. Kami akan menutup jalur selama ia belum stabil."
- **Combat:** stomp, shell sweep, two shockwave lanes; lantern recovery. **Bark:** "Nama tidak boleh diambil."
- **Defeat:** lentera aman, penjaga kembali diam. Tavin: "Kau tidak membangunkan makhluk purba; kau membebaskan penjaga yang merawat tempat peristirahatannya." Journal + Vigil ornament.

### FB07 — Aurora Kite
- **Discover:** Neris melihat kain penanda ferry yang kusut. "Aurora Kite biasanya terbang di depan kapal kecil. Kami mengikuti garis sayapnya ketika awan menutup marker. Sekarang ia tak menemukan arah pulang."
- **Approach:** makhluk pari langit mendekati dock tua, lalu menukik ketika wind anchor berbunyi. Pilihan "Aku akan mengembalikan pemandu ferry." → Neris: "Bertarunglah di teras yang lebar. Tunggu ketika ia turun."; "Lanjut perjalanan." → "Baik, ferry akan mengikuti marker cadangan."
- **Combat:** dive shadow, wing slap, air bolt, frequent landing; sayap melipat pada fase II.
- **Defeat:** Aurora melayang perlahan mengikuti beacon stabil. Neris: "Lihat, ia kembali mencari jalan bagi kapal, bukan melawan mereka." Journal + Aurora cloth.

### FB08 — Stormwake Wyvern
- **Discover:** Rin membaca sinyal cuaca dengan dua rekaman berbeda. "Sayapnya biasanya mengikuti Stormneedle untuk memperingatkan kru. Relay rusak mengirim bahaya yang tidak ada, berulang kali."
- **Approach:** Wyvern melebarkan sayap ke arah beacon, berhenti sesaat, mengeluarkan bunyi panggilan. Pilihan "Aku akan menangani guardian sebelum ada kru yang lewat." → Rin: "Gunakan platform aman. Tanda di tanah mendahului setiap serangan petirnya."; "Belum sekarang." → "Kami akan memperingatkan ferry agar menghindari ridge."
- **Combat:** tail sweep, wing dash, marked thunder orb. Tidak ada aerial chase wajib.
- **Defeat:** Wyvern tenang dan kembali ke roost; Rin: "Ia hanya mencoba memberi peringatan. Sekarang beacon tak lagi membohonginya." Journal + Stormwake charm.

### FB05 — The Unwritten Marshal
- **Discover:** Edda memperlihatkan catatan warga yang tidak diperbolehkan lewat. "Marshal ini pernah menjadi enforcer Avarn, construct yang mencabut izin siapa pun yang menolak capnya. Kami menyimpan kesaksian mereka."
- **Approach:** Marshal menghadang jalur opsional, menurunkan halberd. **Marshal:** "Nama tidak ada pada daftar. Perjalanan dilarang."
- "Daftar itu tidak lagi berlaku." → "Otoritas pertama masih berlaku. Tunduk atau kembali."
- "Aku akan membuka jalur ini untuk semua." → "Pelanggaran perintah. Mode penahanan."
- "Aku akan mencari jalan lain." → **Edda:** "Itu pilihanmu. Jalur utama tidak dikunci olehnya."

**Combat:** delayed mirror step, thrust, cross cut; fase II: "Rute tidak sah. Penghapusan otoritas lokal." Core terlihat setiap recovery. 
**Defeat:** visor kehilangan cap. "Ketetapan dibatalkan. Jalan tidak lagi dibatasi."
**Edda:** "Dulu orang tidak boleh kembali ke rumah hanya karena namanya dicoret. Kemenanganmu membuat cerita mereka punya penutup." Journal tentang kewenangan Avarn, Marshal sigil; opsional, bukti utama tetap diperoleh M26/M16.

## Checklist in-game untuk setiap boss

Sebelum POI/arena: minimal satu visual clue atau rumor + konteks alasan bertarung. Saat opening: boss mengucapkan instruksi/kehendak atau gesture yang dijelaskan, player bisa menanggapi; setelah pertarungan: ending visual, satu line dari saksi/boss, journal entry dan reward. Semua 16 encounter punya requirement ini. Jangan menempatkan satu-satunya info tentang masa lalu boss di repo atau drop flavor text yang tidak pasti diperoleh. Bahkan ketika player melewati cinematic, auto journal merangkum kisah singkatnya.
