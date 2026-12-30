# Random Encounters v0.4 — Stories on the Road

**24 encounter unik (3 per wilayah)**, sepenuhnya opsional, terpisah dari 26 main quest, 20 side quest, 8 repeatable job dan 16 boss. Ini peristiwa perjalanan yang muncul di POI/hub edge atau Adventure Zone, bukan event global penuh atau kewajiban. Ada rescue, defense, investigasi, repair, delivery, bantuan persediaan, dan momen emosional. Tidak semuanya pertempuran, namun banyak memakai encounter campuran dari bestiary. Tujuan: pemain pernah melihat orang yang membutuhkan pertolongan saat menjelajah, bisa memutuskan membantu atau meneruskan petualangan, dan dunia terasa memiliki kehidupan sendiri.

## Aturan sistem encounter yang adil dan murah

- Main story selalu prioritas; trigger tidak muncul di arena, saat boss/cutscene utama, saat travel loading, ketika pemain sedang menyelesaikan objective main, atau di jalur yang hanya punya satu pintu keluar. Safe zone request boleh ada sebagai noncombat, monster tetap di Adventure Zone.
- **Spawn:** authored encounter templates di anchor statis (satu atau dua anchor alternatif per region), eligibility chapter/persist flag, pilihan weighted dari daftar region; gunakan jarak dan cooldown saat pemain melewati pocket. Target awal satu kesempatan setiap beberapa perjalanan/10–20 menit eksplorasi aktif (tuning, bukan probabilitas final), maksimal 1 aktif per pemain, setiap event dikenali marker `?` atau suara panggilan dengan subtitle. Tidak memicu terlalu dekat berturut-turut. RE24 hanya postgame; templat lain dapat punya varian recovery setelah progress. 
- **Choice:** prompt singkat "Ada seseorang yang membutuhkan bantuan" → Help / Continue / (jika relevan) Mark for Guild; ikut event melalui interaksi eksplisit, bukan otomatis menyerang NPC. Mendekati encounter memberi kesempatan, lewat tanpa interaksi = tidak accepted. Decline menutup encounter secara wajar (NPC menunggu patroli/menjaga diri); tidak ada hukuman stat/reputasi, tidak ada ending buruk, tidak ada NPC mati permanen. Beberapa events berupa rescue combat nyata, tetapi cerita selesai setelah berhasil.
- **Lifecycle:** offered → accepted → objective → resolved (success/abandoned/timeout/declined). Tidak ada timer panic tersembunyi; jika accepted dan keluar jauh / ganti server, NPC kembali ke safe anchor dan misi dapat muncul lagi jika belum first-clear. Label "Opsional — boleh dilewati" dan objective/abort jelas. Tidak ada penalty untuk abort/kegagalan. Jika NPC safety menjadi bagian mekanik defense, jangan gunakan AI escort dengan HP rapuh pada P1; static safe pocket, wave pendek, clear, lalu NPC berjalan 3–10 m ke marker atau fade.
- **Reward:** first-clear per template positif, claim sekali (server-authoritative, idempotent). Koin kecil, common material, consumable, kosmetik/journal vignette; beberapa hanya terima kasih atau catatan kecil. Tidak ada item wajib main story, kekuatan eksklusif, progression gate, pity manipulation atau reward premium. Repeatable variant kelak boleh memberi reward umum kecil setelah cooldown; tidak memberi first-clear ulang. Jika player menggunakan item miliknya, tampilkan biaya + konfirmasi, tidak auto konsumsi; alternatif gratis atau menolak selalu ada.
- **Follow-up:** flag `road_helped_RExx` menambah satu baris greeting guild/saksi yang relevan, bukan membangun cutscene panjang; NPC recurs sebagai generik role/outfit/prop, tidak mengambah jumlah 35 named characters global. Tidak membuat pemain merasa side quest wajib untuk emotional ending. Saksi yang sudah ditemui dapat dirujuk melalui surat/kompas; actor tetap simple.
- **Party:** tawaran/pilihan dan reward per player; combat event bisa diselesaikan co-op jika kedua pihak sudah menerima (atau support tanpa reward quest). Player lain tidak dapat menolak/memaksa pilihan orang lain. Spawn combat di pocket terpisah/personal atau server-scoped dengan ownership, tidak menutup main route dan tidak menyerang safe road. Validasi server, leashing, despawn setelah semua keluar, anti-duplikasi.
- **Postgame:** judul/lines sedapatnya diganti menjadi kondisi stabil/maintenance atau fauna residual setelah M17; jangan membuat Avarn hidup ulang, krisis seolah belum pernah selesai, atau membawa kembali korban Vesper. Gunakan gate flag atau varian berbeda. RE24 adalah event epilog yang eksklusif secara availability, bukan reward yang memaksa.

## Katalog adegan encounter

Format setiap entry: ID, anchor + eligibility, tipe, scene, offer, option + response, objective, resolusi, reward/callback. Reward persis dalam angka akan dibalancing; "kecil" berarti proporsional terhadap level region, opsional bukan strategi grind terbaik.

## W01

### RE01 — A Call from the Pier

**Lokasi/prasyarat:** Broken Pier — setelah M02  
**Kategori:** rescue / combat  

Seorang petualang pemula bersembunyi di balik peti; Sandscuttler mengurung jalan pulangnya. Pedangnya terjatuh di luar pagar.

**Tawaran:** Petualang: "Hei! Aku salah memperkirakan jumlahnya. Bisa buka jalan ke pantai?"

- **Bantu:** "Bertahan di situ. Aku akan membukakan jalan." → "Terima kasih! Aku tidak akan bergerak sampai aman."
- **Lanjutkan / tolak:** "Aku harus menyelesaikan urusanku dulu." → "Baik, aku akan menunggu patroli guild. Hati-hati."

**Side objective jika diterima:** Kalahkan 2 Sandscuttler + 1 Brine Wisp, interact peti, beri isyarat jalur aman. Petualang berjalan pendek ke marker lalu fade; tidak perlu escort panjang.

**Selesai:** "Kukira aku harus membuktikan diri sendirian. Ternyata meminta bantuan juga bagian dari menjadi petualang."

**Reward/callback:** Koin kecil + potion dasar, trust callback guild (satu kali first rescue); kemudian Mira: "Petualang di dermaga sudah kembali berlatih."

### RE02 — The Broken Net

**Lokasi/prasyarat:** Fishing Cove — setelah M01  
**Kategori:** repair / choice  

Nelayan berdiri di tepi air, jaringnya tersangkut pada puing dan ikan-ikan kecil terlepas. Satu Skimfin opsional hanya jika sudah shipped, gunakan Sandscuttler pada P1.

**Tawaran:** Nelayan: "Kalau jaring itu kubiarkan, kami tak punya hasil untuk pasar sore ini. Kau punya waktu sebentar?"

- **Bantu:** "Aku bantu mengambilnya." → "Tolong tarik dari batu bertanda, jangan masuk arus dalam."
- **Lanjutkan / tolak:** "Maaf, aku sedang mengejar misi." → "Tidak apa-apa. Aku akan minta bantuan Nessa."

**Side objective jika diterima:** Pilihan jalur: kalahkan 1 Sandscuttler/Skimfin dan tarik jaring, atau gunakan interaksi dari jalur samping yang aman (beban singkat setara). Bawa jaring ke nelayan.

**Selesai:** "Ini sudah cukup untuk hari ini. Berkatmu, keluargaku punya makan malam."

**Reward/callback:** Satu ikan/bait atau 1 porsi makanan; setelah S03 Nessa menyebut jaring kembali dipakai.

### RE03 — The Unsent Postcard

**Lokasi/prasyarat:** Saltwind Shore — setelah M04  
**Kategori:** investigation / delivery  

Sebuah kartu pos terjepit pada peti yang terdampar; cap alamat masih terbaca. Di pinggirnya tertulis bahwa pengirim ingin berterima kasih kepada pengajar combat.

**Tawaran:** Pemain membaca: "Untuk pelatih yang mengajarkan kami pulang, bukan sekadar menang."

- **Bantu:** "Bawa kartu ini ke penginapan." → Liora (kompas setelah pickup): "Aku akan periksa daftar pengiriman. Jangan buka pesan pribadi itu."
- **Lanjutkan / tolak:** [Biarkan kartu pada tempatnya / tandai untuk patroli.] → Journal: "Lokasi kartu tercatat untuk guild; perjalanan dilanjutkan."

**Side objective jika diterima:** Baca cap alamat + interaksi peti, antarkan kartu ke Liora ketika kembali ke kota. Tidak ada info main quest atau identitas Elin di kartu.

**Selesai:** Liora: "Pengirimnya sudah pulang. Aku akan memastikan kartu ini sampai kepada orang yang tepat."

**Reward/callback:** Ucapan terima kasih dan satu journal vignette; kadang potion kecil; bukan reward combat signifikan.

## W02

### RE04 — The Overturned Cart

**Lokasi/prasyarat:** Goldleaf Fields — setelah M05  
**Kategori:** defense / repair  

Gerobak pedagang terguling, Dustling berputar di sekeliling karung tepung. Pedagang sedang menahan roda.

**Tawaran:** Pedagang: "Aku cuma perlu waktu beberapa saat untuk mengangkat barang. Kau bisa menjaga jalan?"

- **Bantu:** "Aku akan mengusir monster." → "Terima kasih. Aku akan mulai mengikat karung."
- **Lanjutkan / tolak:** "Aku belum bisa membantu." → "Baik. Aku akan menunggu penjaga pasar."

**Side objective jika diterima:** Bersihkan satu wave bandit + Dustling dan satu follow-up hare, interact roda. Tidak ada NPC HP bar rapuh; dua wave maksimal.

**Selesai:** "Aku tidak menjual barang ini kalau tak sampai ke pasar. Kau menyelamatkan kiriman hari ini."

**Reward/callback:** Koin kecil + bahan cooking; voucher normal optional, tidak menumpuk diskon permanen.

### RE05 — Wrong Way Home

**Lokasi/prasyarat:** Roadmarker Camp — setelah M06  
**Kategori:** investigation / combat optional  

Kurir muda kebingungan di persimpangan. Ia memiliki dua cap yang berbeda dan rambu salah menuju camp monster.

**Tawaran:** Kurir: "Aku belum pernah mengambil rute ini. Salah satu tanda pasti palsu. Kau bisa melihat log-ku?"

- **Bantu:** "Kita bandingkan cap dan jejaknya." → "Bagus. Aku akan tetap di marker ini."
- **Lanjutkan / tolak:** "Aku akan menandai lokasimu untuk guild." → "Terima kasih. Aku tunggu Tobin."

**Side objective jika diterima:** Inspect 2 rambu dan satu jejak; jawab simbol cap asli. Jika jalur terhalang, lawan satu Roadbarrow/Dustling; puzzle memiliki hint. Kurir berjalan ke marker aman.

**Selesai:** "Aku pikir aku tak cocok menjadi kurir. Sekarang aku tahu kapan harus mempercayai bukti."

**Reward/callback:** Koin kecil atau supply tag; Tobin dapat menyebut kurir yang kembali.

### RE06 — A Meal for the Road

**Lokasi/prasyarat:** Crossroads Bridge — setelah M07  
**Kategori:** resource choice / kindness  

Seorang pekerja kembali setelah hari panjang, duduk di dekat jalur dan lapar. Ia menawarkan barter koin kecil, bukan memaksa pemain memberi.

**Tawaran:** Pekerja: "Pedagang sudah mulai kembali. Aku lupa membawa bekal hari ini. Apa kau punya makanan lebih?"

- **Bantu:** "Ambil makanan ini." → "Serius? Terima kasih. Aku bisa lanjut bekerja."
- **Lanjutkan / tolak:** "Aku sedang tidak punya / harus menyimpan bekalku." → "Tidak apa-apa. Pippa akan punya makanan saat aku kembali."

**Side objective jika diterima:** Opsional beri 1 food common dengan preview biaya dan konfirmasi; jika tak punya, tunjukkan papan Pantry tanpa konsumsi item. Tidak perlu membeli dengan Robux.

**Selesai:** "Hari ini ada orang yang mengingat bahwa pekerja juga perlu makan."

**Reward/callback:** Jika memberi: surat terima kasih + koin simbolis atau recipe scrap non-eksklusif; menunjuk pantry: ucapan saja.

## W03

### RE07 — The Faded Trail

**Lokasi/prasyarat:** Moonfern Wood — setelah M08  
**Kategori:** rescue / tracking  

Seorang pengumpul herbal meninggalkan pita di pohon, tersesat dekat Spore Sprite. Suaranya terdengar dari jalur yang masih terbaca (subtitle).

**Tawaran:** Herbalist: "Aku tidak melihat tanda desa lagi. Aku takut melangkah ke arah yang salah."

- **Bantu:** "Tetap di sana, aku akan mencari jalan." → "Baik. Aku akan mengikuti penanda yang kau buat."
- **Lanjutkan / tolak:** "Aku tidak bisa berhenti sekarang." → "Aku akan kembali ke pita terakhir dan menunggu ranger."

**Side objective jika diterima:** Ikuti dua pita/jejak, lawan 1 Thornback + 1 Spore Sprite, tandai jalan aman. NPC bergerak singkat ke safe marker.

**Selesai:** "Aku datang untuk mencari obat, malah hampir membutuhkan obat sendiri. Terima kasih."

**Reward/callback:** Moonfern bundle + small EXP; Meli kemudian menyebut pemasok kembali.

### RE08 — A Frightened Spirit

**Lokasi/prasyarat:** Singing Stones — setelah M09  
**Kategori:** observe / gentle combat  

Roh kecil lain (reuse Oru rig warna berbeda, bukan Oru utama) tersangkut resonansi akar, Mossling gelisah di dekatnya.

**Tawaran:** Roh memberi gesture takut; journal: "Roh itu ingin mencapai batu yang tenang."

- **Bantu:** [Bantu membersihkan jalurnya.] → Roh menunjuk Mossling lalu batu tanda aman.
- **Lanjutkan / tolak:** [Biarkan roh dan laporkan ke Fenrick.] → Roh bersembunyi di balik akar; journal: "Ranger bisa memeriksa nanti."

**Side objective jika diterima:** Kalahkan dua Mossling; setelah combat, align 1 rune berbentuk daun. Roh menuju cahaya, tidak escort AI.

**Selesai:** Roh melompat mengitari karakter; cahaya kecil menyebar pada tanaman.

**Reward/callback:** Spirit token/cosmetic dye common atau journal vignette; tidak ada companion unlock wajib.

### RE09 — Medicines for Two

**Lokasi/prasyarat:** Moonfern Falls — setelah M08  
**Kategori:** gather / choice  

Dua ranger berusaha membawa peti ramuan, satu kehilangan kantongnya. Meli menandai sampel cadangan di jalur.

**Tawaran:** Ranger: "Kami punya cukup untuk satu pos, tapi pos lain menunggu. Bisa bantu mengambil kantong di dekat air terjun?"

- **Bantu:** "Aku akan mengambilnya." → "Pilih jalur akar yang aman. Jangan panen lebih dari yang diperlukan."
- **Lanjutkan / tolak:** "Aku harus melanjutkan perjalanan." → "Baik. Kami akan mengirim pesan ke Meli."

**Side objective jika diterima:** Ambil dua herb quest/1 bag dari node statis, lawan encounter kecil bila dekat, return sekali. Pilih bagi ke pos atau serahkan ke Meli; tidak mengurangi heal player.

**Selesai:** "Kedua pos sekarang punya persediaan. Kau membawa lebih dari sekadar bantuan tempur."

**Reward/callback:** Potion + gathering material; if Meli unavailable selalu ranger turn-in.

## W04

### RE10 — The Stalled Ore Sled

**Lokasi/prasyarat:** Ore Shelf — setelah M11  
**Kategori:** defense / repair  

Pekerja tambang menunggu di samping sled yang macet; Rusted Hauler salah mengira muatan mereka sebagai target.

**Tawaran:** Miner: "Kalau aku mendekati pegangan ini sekarang, guardian akan menyerang. Bantu alihkan perhatiannya!"

- **Bantu:** "Aku bersihkan area. Perbaiki sled ketika aman." → "Baik. Aku tunggu aba-abamu."
- **Lanjutkan / tolak:** "Aku tidak bisa mengambil risiko sekarang." → "Aku berlindung di pos. Korr akan mengirim penjaga."

**Side objective jika diterima:** Lawan Rusted Hauler + Cinder Wisp, interact latch fiksi setelah clear. Tidak ada instruksi mekanis nyata; sled bergerak ke marker.

**Selesai:** "Kami bisa membawa ore pulang tanpa memaksa siapa pun. Itu sudah cukup."

**Reward/callback:** Iron ore/forge material + small koin, Korr callback.

### RE11 — A Lamp in the Snow

**Lokasi/prasyarat:** Cinderstep Pass — setelah M12  
**Kategori:** rescue / navigation  

Di salju, petualang menyerah mencari jalur setelah lampunya padam. Ia menunjuk shelter yang terlihat dari marker.

**Tawaran:** Petualang: "Aku sudah mencoba membaca jalan, tapi angin menutupnya. Bisa nyalakan penanda itu?"

- **Bantu:** "Aku akan membuka jalur ke shelter." → "Aku ikuti penanda begitu kau bilang aman."
- **Lanjutkan / tolak:** "Aku akan memberi kabar ke pos." → "Baik. Aku tetap dekat batu ini."

**Side objective jika diterima:** Kalahkan satu Slatecrawler atau Emberhide variant ringan (elite hanya optional setelah shipped), aktifkan dua marker lampu. Safe pocket dengan fade ke shelter.

**Selesai:** "Aku akhirnya bisa turun. Jangan tertawa, ya. Pegunungan tidak sebaik peta."

**Reward/callback:** Warm supply/potion + EXP kecil; setelah ending Isolde menyebut adventurer selamat.

### RE12 — The Missing Shift Ledger

**Lokasi/prasyarat:** Tram Station — setelah M13  
**Kategori:** investigation / delivery  

Sebuah buku shift terjatuh dari kereta, sebagian halaman terkena embun. Daftar kru menunjukkan catatan kedatangan yang belum ditandai.

**Tawaran:** Isolde (kompas): "Cari cap shift, bukan data pribadi. Kami perlu memastikan siapa yang sudah kembali."

- **Bantu:** "Aku akan mengembalikan catatannya." → "Terima kasih. Bawa ke klinik, kami urus sisanya."
- **Lanjutkan / tolak:** "Aku tandai agar kru dapat mengambilnya." → "Baik, aku kirim petugas saat jalur aman."

**Side objective jika diterima:** Inspect 2 label kereta, recover buku, return ke Isolde. Bisa hindari patrol lewat shortcut yang sudah terbuka; tidak ada combat paksa setelah boss.

**Selesai:** "Kini tidak ada pekerja yang keliru tercatat sebagai hilang. Itu penting bagi keluarga mereka."

**Reward/callback:** No gear reward; journal vignette + optional meal; emotional closure.

## W06

### RE13 — A Light in the Fog

**Lokasi/prasyarat:** Duskfen Causeway — setelah M18  
**Kategori:** rescue / combat  

Seorang musafir bersembunyi dekat lentera padam. Ia mendengar suara dari kabut tetapi takut bergerak; Mourning Hound dan Ash Mote mengelilingi marker.

**Tawaran:** Musafir: "Aku dengar seseorang memanggil namaku. Tapi Dacre bilang jangan mengikuti suara tanpa tanda. Kau bisa membantu?"

- **Bantu:** "Ikuti lentera, bukan suara itu. Aku bersihkan jalurnya." → "Baik. Aku tetap di sini."
- **Lanjutkan / tolak:** "Aku harus melanjutkan misi." → "Aku akan menunggu patroli di dekat batu."

**Side objective jika diterima:** Defeat 2 Hound/Mote, nyalakan satu lentera sesuai simbol. Tidak ada jumpscare atau hukuman karena menolak; NPC bergerak ke safe marker.

**Selesai:** "Kupikir aku harus menjawab suara itu. Terima kasih sudah mengingatkanku bahwa jalan pulang masih ada."

**Reward/callback:** Echo quartz/consumable + koin kecil; Dacre callback.

### RE14 — The Unclaimed Lantern

**Lokasi/prasyarat:** Mourner's Walk — setelah M19  
**Kategori:** investigation / memorial  

Satu lentera tanpa nama berkedip di makam simbolik. Di ledger ada izin keluarga untuk menulis inisial, bukan membuka surat pribadi.

**Tawaran:** Tavin (kompas): "Ada lentera yang belum cocok dengan daftar. Kita tidak perlu membuka semua ceritanya, cukup cocokkan tanda."

- **Bantu:** "Aku bantu menempatkannya." → "Cocokkan simbol dengan daftar, jangan menebak nama."
- **Lanjutkan / tolak:** "Aku akan menghormati tempat ini dan pergi." → "Tentu. Keeper akan memeriksanya."

**Side objective jika diterima:** Cocokkan dua glyph/tanda kecil, place lentera dalam slot; satu Husk Lantern patrol dapat dilewati. Tidak ada bukti kritis Vesper di encounter.

**Selesai:** Tavin: "Tidak semua orang ingin cerita mereka dibaca. Tetapi setiap orang layak dikenang dengan benar."

**Reward/callback:** Journal memorial vignette atau candle charm cosmetic first clear. Tidak wajib untuk memorial ending.

### RE15 — The Watchman's Last Round

**Lokasi/prasyarat:** Cairnback Basin — setelah M20  
**Kategori:** defense / escort substitute  

Dacre mengirim kabar: satu penjaga memorial tertahan di pos setelah guardian lama tenang. Ia ingin memeriksa area, bukan menantang giant skeleton.

**Tawaran:** Penjaga: "Aku punya daftar pemeriksaan, tapi dua lampion di depan masih bermasalah. Temani aku sampai keduanya aman?"

- **Bantu:** "Aku bersihkan jalan, kau tetap di pos." → "Baik. Aku akan menuju marker setelah kau memberi isyarat."
- **Lanjutkan / tolak:** "Aku tidak bisa ikut." → "Aku akan menunggu pergantian jaga."

**Side objective jika diterima:** Dua pocket singkat Ash Mote + Husk/Hound, inspect kedua lampion. NPC baru bergerak pendek setelah clear; tidak ada escort rapuh.

**Selesai:** "Hari ini aku bisa kembali ke hall tepat waktu. Orang-orang tidak perlu menungguku."

**Reward/callback:** Fossil resin + reward koin kecil; Tavin menyebut penjaga pulang.

## W07

### RE16 — The Ferry That Wouldn't Start

**Lokasi/prasyarat:** Cloudrunner Causeway — setelah M21  
**Kategori:** repair / combat  

Ferry suplai tertahan di dock karena Gale Sprite mengganggu anchor ringan. Penumpang tetap berada di safe platform.

**Tawaran:** Awak ferry: "Daya cukup, tapi pemberatnya macet. Kau bisa menjaga platform sementara kami menyiapkan kapal?"

- **Bantu:** "Aku akan membersihkan gangguannya." → "Terima kasih. Penumpang tetap di balik pagar."
- **Lanjutkan / tolak:** "Aku harus ke kebun dulu." → "Kami akan menunggu teknisi."

**Side objective jika diterima:** Defeat Gale Sprite + Anchor Crablet, align satu weight dengan shape. Ferry bergerak hanya setelah safe. Tidak ada flight/free physics.

**Selesai:** "Sekarang mereka bisa tiba sebelum sore. Ternyata bantuan kecil bisa membuat satu pulau terasa dekat."

**Reward/callback:** Cloud cotton + koin kecil/food, Neris callback.

### RE17 — The Missing Sunfruit

**Lokasi/prasyarat:** Sunmeadow Isle — setelah M21  
**Kategori:** investigation / unexpected encounter  

Petani menemukan tiga jejak kecil di sekitar kotak panen. Beberapa buah dibawa ke sarang Cloudray muda di balik bebatuan. Ia mengira pencuri, tetapi jejak mengarah ke makhluk yang kelaparan, bukan bandit.

**Tawaran:** Petani: "Aku tidak keberatan berbagi sedikit. Aku cuma ingin tahu siapa yang mengambilnya."

- **Bantu:** "Aku akan mengikuti jejaknya." → "Periksa tiga tanda di rumput. Jangan langsung menyerang."
- **Lanjutkan / tolak:** "Aku tidak sempat menyelidiki." → "Tak masalah. Aku akan menutup kotak dan minta Neris memeriksa."

**Side objective jika diterima:** Cocokkan 2 jejak dan satu buah jatuh. Setelah menemukan Cloudray, pilih "Letakkan buah quest cadangan di dekat sarang" (interaksi tanpa biaya, Cloudray tenang) atau "Bantu petani memindahkan kotak ke luar sarang" (dua interaksi). Apabila common predator mendekat, kalahkan 1 Vineglider; Cloudray tidak wajib dilukai.

**Selesai:** Petani: "Ternyata bukan pencuri. Ia hanya tidak tahu tempat mencari makan setelah jalurnya rusak. Kita bisa menyiapkan tempat yang tidak mengganggu panen."

**Reward/callback:** Sunfruit common atau ucapan + journal fauna; tidak menambah pet companion. Berbeda dari S17/S18.

### RE18 — A Race with the Courier

**Lokasi/prasyarat:** Cloudrunner Causeway — setelah M23  
**Kategori:** friendly challenge / exploration  

Seorang kurir guild baru ingin menguji rute yang baru dibuka. Ia mengajak pemain berlari melewati marker ferry, bukan balapan di atas jurang.

**Tawaran:** Kurir: "Aku ingin tahu apakah rute baru ini cukup cepat digunakan. Mau menemaniku? Bukan lomba resmi, hanya latihan."

- **Bantu:** "Ayo, aku ingin mencoba jalurnya." → "Tiga marker, dari dock ke teras. Waktu latihan terlihat di layar, tidak ada taruhan."
- **Lanjutkan / tolak:** "Aku akan melanjutkan misi." → "Baik. Aku bisa melakukan latihan sendiri."

**Side objective jika diterima:** Reach 3 marker dalam jalur berpagar; ghost pace sederhana, bukan AI runner wajib. Timer eksplisit hanya untuk challenge opsional; jika waktunya lewat, pemain tetap bisa finis. Tidak ada combat wajib atau free flight; safe respawn jika jatuh. Pilih menyelesaikan jalur santai atau mengejar waktu latihan opsional.

**Selesai:** Kurir: "Sekarang aku tahu jalannya. Besok ketika membawa kiriman asli, aku tidak harus terburu-buru."

**Reward/callback:** Koin kecil/food dan waktu terbaik personal tanpa reward tambahan untuk replay. Jika tidak mencapai target waktu, ucapan dan catatan jalur tetap didapat. Eren menyebut kurir sedang berlatih.

## W08

### RE19 — Shelter Before the Storm

**Lokasi/prasyarat:** Rainveil Steps — setelah M24  
**Kategori:** rescue / hazard  

Seorang teknisi tertahan di belakang marker kilat. Shelter terlihat tetapi rute harus dibersihkan. Ring hazard tertelegraph.

**Tawaran:** Teknisi: "Aku bisa berjalan, tapi relay menembak setiap kali penanda menyala. Bisa bantu buka koridor?"

- **Bantu:** "Tunggu di marker aman. Aku akan menghadapinya." → "Baik. Jangan mengejar hingga ke tepi."
- **Lanjutkan / tolak:** "Aku akan memanggil patroli." → "Baik, aku tetap di balik penutup."

**Side objective jika diterima:** Defeat one relay golem + Static Mote, interact safe beacon. Rute terbuka dan technician pindah aman; tidak ada kilat tak terbaca.

**Selesai:** "Aku akan kembali bekerja setelah hangat. Terima kasih karena tidak memaksaku berlari melewati bahaya."

**Reward/callback:** Storm silk/copper coil + consumable; Juno/Rin callback.

### RE20 — Signal from the Other Side

**Lokasi/prasyarat:** Thunderwalk Ridges — setelah M25  
**Kategori:** defense / rescue signal  

Satu signal room menerima tanda darurat dari patrol di balik ridge. Relay penjaga overload menutup jalur komunikasi; Rin ingin mengirim beacon singkat agar kru mengetahui rute pulang, bukan sekadar memperbarui prakiraan.

**Tawaran:** Rin (kompas): "Ada patrol di marker sebelah. Mereka masih aman, tapi belum bisa menerima sinyal kembali. Bisa bantu menjaga beacon sebentar?"

- **Bantu:** "Aku akan menjaga titik sinyal." → "Nyalakan beacon ketika area aman. Aku akan meneruskan pesannya."
- **Lanjutkan / tolak:** "Aku harus meneruskan perjalanan." → "Baik. Aku beritahu patrol untuk tetap di shelter sampai kru lain datang."

**Side objective jika diterima:** Kalahkan dua wave pendek (Static Mote + Rainveil Strider, lalu Shielded Relay Golem). Aktifkan satu beacon saat combat clear; signal response muncul sebagai subtitle. Tidak perlu escort panjang.

**Selesai:** Patrol (kompas): "Sinyal diterima. Kami tahu rute mana yang aman. Kami akan pulang." Rin: "Kadang, satu pesan yang sampai tepat waktu lebih penting daripada semua alat di ruangan ini."

**Reward/callback:** Copper coil/consumable + small EXP; Juno menyebut patrol kembali. Bukan S19 prakiraan cuaca.

### RE21 — A Moment Between Storms

**Lokasi/prasyarat:** Rainveil Steps, sheltered overlook — setelah M26  
**Kategori:** social / optional kindness  

Seorang kru veteran duduk di pos terlindung mengamati awan terbuka. Ia baru menyelesaikan shift panjang, dan belum terbiasa dengan suasana tenang. Tidak ada monster yang mengganggu ruangan aman.

**Tawaran:** Kru: "Biasanya aku menghitung setiap kilat sebelum tidur. Hari ini langit tenang. Kau mau duduk sebentar?"

- **Bantu:** "[Duduk dan dengarkan.]" → "Terima kasih. Aku hanya ingin menceritakannya pada seseorang."
- **Lanjutkan / tolak:** "Aku harus berangkat ke Skyglass." → "Pergilah. Semoga kau membawa kabar baik."

**Side objective jika diterima:** Pilih satu dari dua respons: "Apa yang ingin kau lakukan saat perjalanan kembali aman?" → "Aku ingin melihat laut dari pelabuhan, bukan dari peta."; "Apakah kau baik-baik saja sekarang?" → "Aku masih terbiasa menunggu badai. Rasanya aneh, tapi aku senang." Interaksi 10–20 detik, langsung bisa selesai, tidak ada item cost.

**Selesai:** Kru: "Kami mencoba menjaga orang lain tetap aman. Kadang kami juga perlu berhenti sebentar. Hati-hati di jalanmu."

**Reward/callback:** Ucapan tulus, journal vignette (tanpa koin/gear); setelah M17 ia dapat mengirim kartu pos Luminara kalau RE21 sukses. Tidak mengulang S20 suplai shelter.

## W05

### RE22 — A Guardian at the Bridge

**Lokasi/prasyarat:** Echo Bridge approach — setelah M15  
**Kategori:** rescue / combat  

Penjelajah dari refuge berusaha mempelajari lensa, tapi Lost Atlas Construct dan Prism Mote menghalangi jalur pulang.

**Tawaran:** Penjelajah: "Aku sudah mencatat lensa itu, tetapi tidak bisa kembali. Aku bisa berlindung di sini, bisa bantu buka jalan?"

- **Bantu:** "Aku akan membersihkan jalurnya." → "Baik. Aku tidak ikut bertarung sampai aman."
- **Lanjutkan / tolak:** "Aku harus menuju Atlas." → "Aku akan menghubungi Arielle dari marker."

**Side objective jika diterima:** Defeat guard + ranged, interact signal tag; NPC pindah ke safe annex. Tidak wajib sebelum M16.

**Selesai:** "Aku pikir menemukan sesuatu adalah bagian tersulit. Ternyata pulang juga butuh bantuan."

**Reward/callback:** Star quartz/small EXP + note; Arielle callback.

### RE23 — The Unfinished Testimony

**Lokasi/prasyarat:** Echo Terraces — setelah M14  
**Kategori:** investigation / delivery  

Sebuah slip kesaksian terjatuh dari crate arsip. Hanya cap izin publik dan nama lembaga terbaca; pesan pribadi tetap tersegel.

**Tawaran:** Edda (kompas): "Cap di luar surat itu cukup untuk mencocokkannya. Tolong kembalikan tanpa membuka isinya."

- **Bantu:** "Aku akan menjaga suratnya." → "Terima kasih. Memulihkan perjalanan juga berarti menjaga kepercayaan."
- **Lanjutkan / tolak:** "Aku tandai lokasinya saja." → "Baik. Aku kirim penjaga saat jalur aman."

**Side objective jika diterima:** Inspect cap, recover slip, return Edda. Optional fight satu Echo Sentry jika memilih shortcut. Tidak berisi clue C08 atau finale yang bisa terlewat.

**Selesai:** Edda: "Nama ini sekarang kembali pada arsip yang tepat. Tak perlu semua orang membaca pesannya."

**Reward/callback:** Journal/cosmetic paper bookmark atau gratitude only; S13 terpisah.

### RE24 — The First Journey Back

**Lokasi/prasyarat:** Refuge Gate / Echo Terraces — setelah M17  
**Kategori:** postgame escort substitute / combat  

Setelah jalur pulih, seorang pengungsi menyiapkan keberangkatan pertamanya ke hub yang masih ia kenal. Ia cemas karena terakhir kali jalur hilang. Guardian archive residual menghalangi marker luar.

**Tawaran:** Pengungsi: "Aku tidak yakin siap berjalan lagi. Kau sudah melalui banyak jalur, bisa bantu membuka jalur pertama ini?"

- **Bantu:** "Aku akan berjalan sampai penanda bersamamu." → "Terima kasih. Aku hanya perlu tahu bahwa rute ini aman."
- **Lanjutkan / tolak:** "Aku harus pergi ke tempat lain." → "Tidak apa-apa. Arielle berkata aku boleh menunggu sampai siap."

**Side objective jika diterima:** Bersihkan satu Echo Sentry/Prism Mote dari penanda luar, inspect beacon stabil, kembali ke gate. NPC bergerak pendek ke travel marker setelah fight; tidak memerlukan teleport antarserver.

**Selesai:** "Aku tahu tidak semua tempat bisa dikembalikan. Tapi hari ini aku bisa memilih ke mana akan pergi."

**Reward/callback:** Surat terima kasih, koin kecil atau travel journal vignette; callback epilog ulang baca jurnal, bukan ending kedua.

## P1 — Vertical slice implementation scope

Hanya RE01 (rescue combat), RE02 (resource/repair) yang diusulkan pertama setelah M01–M04 playable. RE03 (investigasi sederhana) boleh ditambah jika sistem interact/journal sudah bekerja. W01 tidak membutuhkan Skimfin pada P1; gunakan Sandscuttler/Wisp existing. Tidak ada mesh, animation, actor-specific AI, atau portal baru yang wajib. RE04–24 backlog tiap region; jangan bangun seluruh 24 sebelum combat lab stabil.

## State shape (draft)

EncounterDef = id, regionId, anchors, requiredQuestFlag, stageVariant, offerSpeakerRole, offerText, choiceIds, responseText, objectives[], enemySet, safeMarker, rewardProfile, firstClearFlag, callbackNpcId, postgamePolicy, cooldown. Player state: currentEncounterId, attemptId, progress, decision, claimedFlags, lastOfferTime. Server memvalidasi ownership, accepted state, combat objective, inventory cost, safe marker, dan grant once. Visual marker/subtitle client dapat dikonfigurasi tanpa mengubah otoritas reward.

Test acceptance: no auto quest, clear accept/decline, ghost spawns tidak menghalangi main combat, reward tidak terulang akibat reconnect, quest marker hilang setelah resolve, story main tetap selesai tanpa satu pun RE, dan callback satu baris tercatat di journal.