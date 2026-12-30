# Side Story Scenes v0.4 — Optional narratives

20 side quest tetap menggunakan objective, NPC dan reward dari [Side Quest Catalog v0.3](../v0.3/SIDE_QUESTS.md) dan [NPC Dialogue v0.3](../v0.3/NPC_DIALOGUES.md). Ini tambahan **framing naratif in-game**, bukan quest baru. Setiap entry memiliki intro di NPC, payoff setelah objective, dua pilihan respons, dan flag/reward. Player boleh menerima, menunda atau menutup menu. Jika side quest baru diselesaikan setelah M17, gunakan postgame greeting dan jangan berpura-pura krisis lama masih aktif; objective intact dengan varian maintenance. Main story tidak bergantung pada side quest mana pun.

### S01 — The Captain's Promise

**Offer scene:** Rowan menyeka kompas usang di yard dan menatap tag kapal di meja. "Ada tanda lain seperti ini di Broken Pier. Aku tidak ingin mengirim murid mencari sesuatu tanpa alasan, tapi aku ingin tahu milik siapa."

**Setelah objective v0.3:** Setelah tag dibawa: "Anakku, Elin, selalu mengukir kompas kecil. Aku belum tahu apa yang terjadi padanya."

**Pilihan:** "Aku akan mencari kabar jika menemukan sesuatu." → "Terima kasih. Jangan berjanji sebelum kau punya bukti." / "Aku tak akan memaksamu bercerita." → "Aku menghargainya."

**Payoff:** rowan_tag; callback M17, tidak wajib.

### S02 — A Blade Worth Keeping

**Offer scene:** Bram meletakkan sepotong kayu dan copper di forge. "Jangan membeli gear hanya karena terlihat hebat. Coba buat satu benda yang benar-benar bisa kau gunakan."

**Setelah objective v0.3:** Setelah craft: Bram mengetuk gear. "Bagus. Kau sudah tahu bagaimana rasanya membawa hasil kerja sendiri."

**Pilihan:** "Aku ingin yang kuat." → "Kekuatan yang tak bisa kau kendalikan bukan bantuan." / "Aku ingin yang nyaman." → "Pilihan bijak untuk perjalanan panjang."

**Payoff:** Forge access/blueprint, tidak memberi combat gate.

### S03 — A Fish on the Line

**Offer scene:** Nessa menarik pelampung dan mengangkat ikan. "Kalau kau lelah bertarung, laut juga bisa mengajarimu soal timing. Mau mencoba?"

**Setelah objective v0.3:** Setelah dua fish dan satu dijual: "Satu untuk pasar, satu untukmu. Kau belajar cepat."

**Pilihan:** "Ternyata menyenangkan." → "Nanti coba spot yang lebih tenang." / "Aku cuma butuh koin." → "Ikan tetap membayar tagihan."

**Payoff:** Rod/bait/mastery, J01.

### S04 — Letter Without a Port

**Offer scene:** Liora menunjuk kotak surat kecil di Inn. "Ada surat yang tertinggal di barang wreck camp. Aku mengenali capnya. Bawalah jika kau menemukannya, tapi jangan membuka surat orang lain."

**Setelah objective v0.3:** Setelah kembali: "Ini tulisan Elin. Ia selalu menulis kapan akan pulang. Kali ini, suratnya yang pulang lebih dulu."

**Pilihan:** "Aku membawanya tanpa membaca." → "Terima kasih menjaga privasinya." / "Bolehkah aku tahu sedikit isinya?" → "Tentang pulang. Itu saja yang bisa kubagikan."

**Payoff:** liora_letter; M17 callback.

### S05 — Harvest Table

**Offer scene:** Pippa mengangkat panci kosong. "Kurir kembali lapar. Kita tak perlu masakan mahal untuk membuat mereka sanggup berjalan lagi. Ambil dua bahan ladang, sisanya kusiapkan."

**Setelah objective v0.3:** Setelah stew: "Wah, hasil pertama yang bagus. Sekarang kau punya bekal untuk perjalanan berikutnya."

**Pilihan:** "Aku simpan resepnya." → "Makan sebelum berangkat." / "Kurir juga perlu makan." → "Aku sisihkan satu porsi."

**Payoff:** Cooking recipe + optional lore.

### S06 — The Honest Ledger

**Offer scene:** Varek menunjukkan lembar dengan tiga cap berbeda. "Satu tagihan tidak cocok. Aku ingin memperbaikinya sebelum pembeli ikut menanggung biaya yang bukan milik mereka."

**Setelah objective v0.3:** Setelah rekonsiliasi: "Catatan benar sekarang. Kita harus mengembalikan selisih dengan cara yang disetujui keluarga."

**Pilihan:** "Kembalikan ke pelanggan." → "Aku catat kompensasinya." / "Suplai untuk gudang guild, jika mereka setuju." → "Aku akan meminta persetujuan dahulu."

**Payoff:** ledger_disposition, Selene callback.

### S07 — Lost Among Leaves

**Offer scene:** Fenrick mengikat pita di gate. "Satu tas penjaga tertinggal. Aku tahu jejaknya. Jangan merusak hutan hanya untuk mencarinya."

**Setelah objective v0.3:** Setelah tas kembali: "Setidaknya ranger berikutnya tak kehilangan persediaan."

**Pilihan:** "Jalurnya aman sekarang." → "Aku tutup arah yang salah." / "Ada monster dekat sana." → "Aku kirim penjaga. Kau tak perlu kembali."

**Payoff:** Map hint + material.

### S08 — Moonfern Medicine

**Offer scene:** Meli merapikan botol. "Tanaman ini pulih jika akarnya kita sisakan. Ambil dua moonfern pada tanda, lalu kita buat potion yang bisa kau bawa."

**Setelah objective v0.3:** Setelah crafting: "Sampel ini cukup. Kau sudah bisa membuatnya sendiri."

**Pilihan:** "Aku ingin mempelajarinya." → "Catat resepnya." / "Aku ingin membantu stok desa." → "Satu sampel ini sudah cukup. Sisanya untukmu."

**Payoff:** Recipe/tool/mastery.

### S09 — A Lantern for Oru

**Offer scene:** Oru menunjuk ke lentera kosong dan tiga batu berbentuk rune, lalu mengeluarkan bunyi kecil. Journal: ia ingin memperlihatkan tempat yang biasa ia kunjungi.

**Setelah objective v0.3:** Setelah puzzle, Oru mengangkat lentera dengan dua daun, lalu menunjuk ke clearing.

**Pilihan:** "Ini untukmu." → [Oru memeluk lentera dan memancarkan cahaya.] / "Gantung di jalur agar orang tidak tersesat." → [Oru menunjuk kait kosong dan melompat dua kali.]

**Payoff:** Spirit Lantern cosmetic, secret journal.

### S10 — The Smith's Signature

**Offer scene:** Garran memperlihatkan tanda pengrajin di rak. "Buat gear sederhana dengan bahan yang kusiapkan. Tanda smith tak diberikan karena barang mahal, melainkan kerja yang benar."

**Setelah objective v0.3:** Setelah test dummy: "Kau tahu bagaimana gear ini terasa saat dipakai. Itu lebih penting daripada ornamen."

**Pilihan:** "Bagaimana hasilnya?" → "Cukup untuk tanda pengrajin." / "Aku masih harus belajar." → "Semua smith memulai begitu."

**Payoff:** Upgrade recipe, mastery.

### S11 — Warmth for the Crew

**Offer scene:** Korr menghitung paket suplai. "Dua paket belum sampai ke klinik. Kami tak akan meminta kru kembali bekerja sebelum mereka pulih."

**Setelah objective v0.3:** Isolde menerima paket: "Kini mereka punya waktu dan persediaan untuk beristirahat."

**Pilihan:** "Persediaan lengkap." → "Bagus, kau menjaga mereka hari ini." / "Masih ada pekerja di luar?" → "Korr menjemput. Kau boleh pulang."

**Payoff:** Mining tool, clinic flag.

### S15 — The Lantern Keeper

**Offer scene:** Dacre mengangkat lentera di barracks. "Tiga lampion di causeway padam. Dulu seseorang menjaga tanda ini setiap malam. Kita harus meneruskannya."

**Setelah objective v0.3:** Setelah marker menyala: "Sekarang orang bisa membaca jalan tanpa mengikuti suara dari kabut."

**Pilihan:** "Beri nama jalan ini agar mudah diingat." → "Lantern Road. Aku tulis di papan." / "Jaga saja agar tetap menyala." → "Aku buat jadwal pemeriksaan."

**Payoff:** Candle charm + flag.

### S16 — A Name on the Stone

**Offer scene:** Tavin menunjukkan tiga slip di ledger. "Aku tidak ingin memahat nama yang salah. Cocokkan tanda ini; satu keluarga meminta hanya inisial."

**Setelah objective v0.3:** Setelah padanan: "Catatan itu akhirnya berada di tempat yang tepat."

**Pilihan:** "Simpan bagian pribadi untuk keluarga." → "Akan kusimpan dengan aman." / "Nama yang diizinkan boleh dibaca umum." → "Hanya yang disetujui."

**Payoff:** Memorial rubbing + journal, bukan bukti main.

### S17 — The Kite That Came Back

**Offer scene:** Luma memegang kain layang-layang yang sobek. "Seorang anak membuatnya untuk menyambut kapal. Terbangnya terlalu jauh. Kalau kau menemukan dua bagian, kita bisa memperbaikinya."

**Setelah objective v0.3:** Setelah repair: "Lihat, tidak harus baru untuk bisa terbang lagi."

**Pilihan:** "Motif bintang, agar ingat arah pulang." → "Indah." / "Awan, cocok dengan pulau." → "Kau punya selera bagus."

**Payoff:** Kite decoration.

### S18 — A Basket Across the Clouds

**Offer scene:** Tessa menyiapkan keranjang sunfruit. "Pulau sebelah kekurangan buah. Eren juga punya keranjang balasan untuk kami. Mau membantu pertukaran kecil?"

**Setelah objective v0.3:** Setelah kiriman: "Kami tidak hidup sendirian, bahkan di langit. Terima kasih."

**Pilihan:** "Aku ingin warga terus berbagi." → "Kau mengerti alasan jembatan ini dijaga." / "Aku ingin mencoba panennya." → "Ambil dua buah dari bagian kami."

**Payoff:** Recipe, trade journal.

### S19 — Weather for Tomorrow

**Offer scene:** Rin mengamati simbol marker. "Kru berpengalaman bisa membaca diagram panjang, tapi pendatang perlu tanda yang sederhana. Periksa dua marker ini dahulu."

**Setelah objective v0.3:** Setelah hasil: "Sekarang kita bisa memberi prakiraan yang benar."

**Pilihan:** "Buat singkat agar semua paham." → "Tiga simbol jelas." / "Tambahkan detail untuk kru." → "Aku tulis versi lengkap di sampingnya."

**Payoff:** Weather charm, hazard hint intact.

### S20 — A Dry Place to Rest

**Offer scene:** Juno menunjuk tiga paket selimut. "Orang yang baru datang kadang tak punya tempat berteduh. Bawa paket dari gudang dan satu dari marker aman."

**Setelah objective v0.3:** Setelah suplai datang: "Lebih banyak orang bisa tidur dengan nyaman malam ini."

**Pilihan:** "Utamakan yang baru tiba." → "Mereka belum punya persiapan." / "Bagikan merata." → "Aku periksa daftar agar adil."

**Payoff:** Coat cosmetic/koin.

### S12 — A Lens for the Sky

**Offer scene:** Soren menunjukkan lensa retak mengarah ke langit. "Dulu aku membuat alat untuk Atlas. Kali ini hanya lensa kecil yang bisa dipakai semua warga. Bawa dua shard, kita pasang di workshop."

**Setelah objective v0.3:** Setelah repair: "Ini alat yang membantu orang melihat, bukan mengambil hak mereka."

**Pilihan:** "Aku suka melihat langit." → "Lensa ini menemukan tempatnya." / "Yang penting berfungsi." → "Setuju, pemandangan bonus."

**Payoff:** Prism collectible.

### S13 — Names That Remain

**Offer scene:** Edda memperlihatkan tiga memo. "Kota bisa hilang dari peta, tetapi orang-orangnya bukan angka. Cocokkan nama yang keluarga izinkan."

**Setelah objective v0.3:** Setelah match: "Daftar ini benar; keluarga akan mendapat salinannya."

**Pilihan:** "Aku ingin memastikan tak ada nama salah." → "Baca pelan-pelan. Setiap nama seseorang." / "Aku ingin membantu keluarga mencari arsip." → "Aku catat bantuanmu."

**Payoff:** Journal/reputation kosmetik.

### S14 — The First Route Home

**Offer scene:** Setelah ending Edda memberikan surat rekonstruksi. "Tidak perlu mengunjungi semua wilayah. Pilih satu tempat yang ingin kau lihat lagi. Berikan surat ini kepada guild dan bawa tanda terimanya."

**Setelah objective v0.3:** Setelah kembali: "Orang-orang sudah berani mengirim surat dan membuat rencana lagi."

**Pilihan:** "Mereka mulai bepergian lagi." → "Itulah yang mereka tunggu." / "Masih banyak yang harus dipulihkan." → "Benar. Tidak harus selesai dalam sehari."

**Payoff:** Postgame badge/epilog letter.

Guild jobs J01–J08 tetap repeatable, NPC menyampaikan alasan singkat sebelum kontrak (pasar membutuhkan kiriman, ranger menjaga rute, kru perlu data relay, dsb.). Board menunjukkan target dan reward. Tidak ada mandatory lore pada job. Random encounters memiliki katalog terpisah dan tidak menggantikan S01–S20 atau J01–J08.
