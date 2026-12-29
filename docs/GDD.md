# ARCANE VALE — Beyond the Horizon

> **Game Design Document (GDD) v0.1**  
> Diadaptasi dari dokumen konsep Aetheria yang diberikan pemilik proyek (29 Desember 2026). Detail dunia, tokoh, quest, dan batas produksi terdapat pada [World Atlas](WORLD_ATLAS.md), [NPC Directory](NPC_DIRECTORY.md), [Quest Catalog](QUEST_CATALOG.md), dan [Production Scope](PRODUCTION_SCOPE.md). Detail spesifik dalam dokumen tersebut menjadi usulan baseline v0.1; semua tetap dapat direvisi. Jika contoh atau jumlah dalam GDD generik berbeda dari atlas/katalog/scope, gunakan atlas untuk nama wilayah, katalog untuk quest/NPC, dan Production Scope untuk prioritas dan target P0/P1.  
> Status: Draft yang bisa dikembangkan dan diubah  
> Genre: Story-driven Open-World Action RPG dengan elemen MMORPG dan Life Simulation  
> Platform target: Roblox (PC, Mobile, Console)  
> Mode: Solo-friendly, Co-op, dan Multiplayer dalam satu dunia

---

## 1. Ringkasan Konsep

**Arcane Vale** adalah game RPG petualangan fantasi yang menggabungkan cerita utama, eksplorasi dunia terbuka, combat berbasis senjata, dungeon, boss, aktivitas kehidupan, ekonomi, dan interaksi multiplayer.

Pemain berperan sebagai petualang yang tergabung dalam **Adventurer's Guild**. Mereka menjelajahi berbagai wilayah untuk mengungkap misteri yang mengganggu jalur perjalanan antardaerah. Di luar petualangan utama, pemain bebas menjalani kehidupan lain: memancing, menambang, mengumpulkan bahan, memasak, membuat senjata, berdagang, mengoleksi mount, atau membangun dan mendekorasi rumah.

Kota-kota berfungsi sebagai **safe zone** sekaligus pusat kehidupan dunia. Area liar menjadi tempat eksplorasi, pertempuran, gathering, dan penemuan. Dungeon dan raid menyediakan tantangan yang lebih terstruktur.

### Arah identitas

- **Adventure fantasy**, bukan dark fantasy yang selalu suram.
- Dunia terasa hidup, hangat, penuh tempat menarik, tetapi tetap menyimpan bahaya dan misteri.
- Cerita utama menjadi tulang punggung pengalaman, namun aktivitas sampingan tetap punya progression sendiri.
- Combat terasa responsif dan berbasis kemampuan pemain, bukan sekadar menekan tombol serangan berulang kali.
- Multiplayer memperkaya pengalaman, tetapi pemain solo tetap bisa menikmati cerita utama.
- Inspirasi boleh datang dari MMORPG dan action RPG lain, tetapi dunia, cerita, karakter, sistem, dan identitas visual Arcane Vale harus orisinal.

---

## 2. Pilar Desain Utama

### 2.1 Story-driven Adventure

Pemain memiliki tujuan cerita yang jelas: menyelidiki fenomena **The Vanishing Routes** dan mencari tahu mengapa jalur-jalur kuno yang menghubungkan wilayah Arcane Vale mulai menghilang atau berubah.

Cerita disampaikan melalui main quest, side quest, NPC, dungeon, lingkungan, penemuan, dan pilihan tertentu. Tidak semua aktivitas harus berhubungan langsung dengan cerita utama.

### 2.2 Living World & Safe Zone

Kota dan desa bukan sekadar tempat mengambil quest. Tempat tersebut menjadi pusat sosial dan ekonomi, dengan pedagang, fasilitas, NPC, aktivitas, serta pemain lain.

### 2.3 Action RPG Combat

Pertarungan menggunakan senjata dengan gaya bermain berbeda. Pemain dapat mempelajari combo, dodge, block, parry, skill, dan ultimate. Tantangan meningkat sesuai jenis konten: monster biasa, elite, dungeon boss, dan raid boss.

### 2.4 Life Skills & Player Economy

Pemain bisa berkembang tanpa harus selalu bertarung. Fishing, mining, gathering, cooking, crafting, dan trading memiliki level atau mastery serta kegunaan nyata.

### 2.5 Personal Progression

Kemajuan pemain tidak hanya diukur dari level karakter. Weapon mastery, life skill mastery, equipment, koleksi, rumah, dan hubungan dengan guild atau NPC juga menjadi jalur perkembangan.

---

## 3. Dunia dan Latar Cerita

### 3.1 Dunia Arcane Vale

Arcane Vale adalah dunia fantasi yang terdiri dari kerajaan, kota pelabuhan, desa pertanian, hutan, pegunungan, pesisir, pulau, reruntuhan, dan wilayah liar. Tiap wilayah punya budaya, sumber daya, konflik, monster, dan cerita lokal.

Dunia sebaiknya memiliki variasi suasana: kota yang ramai dan cerah, desa yang tenang, hutan yang ajaib, pegunungan yang berbahaya, reruntuhan misterius, serta dungeon yang atmosferiknya lebih intens. Tidak semua tempat perlu terasa mengancam.

### 3.2 Premis cerita: The Vanishing Routes

Sejak zaman dahulu, jalur-jalur kuno bernama **Starway** menghubungkan berbagai wilayah Arcane Vale. Starway membantu perjalanan, perdagangan, dan komunikasi antardaerah.

Dalam beberapa tahun terakhir, jalur tersebut mulai mengalami gangguan. Rute perdagangan menghilang, gerbang kuno tidak lagi berfungsi, beberapa wilayah terputus, dan peta lama menjadi tidak akurat. Fenomena ini dikenal sebagai **The Vanishing Routes**.

Pemain adalah petualang baru yang bergabung dengan **The Adventurer's Guild**. Pada awalnya, tugas pemain sederhana: membantu penduduk, memetakan jalur, mengantar barang, dan menyelidiki lokasi yang bermasalah. Seiring perjalanan, pemain menemukan bahwa fenomena tersebut bukan kejadian alam biasa.

**Tujuan cerita utama:** mencari penyebab The Vanishing Routes, memulihkan hubungan antarwilayah, dan mengungkap pihak atau kekuatan yang berada di balik perubahan tersebut.

### 3.3 Arah narasi

- Cerita memiliki misteri utama, tetapi tidak harus selalu gelap atau tragis.
- Selingi konflik besar dengan momen ringan, humor, persahabatan, festival, dan kehidupan sehari-hari.
- NPC memiliki tujuan, kebiasaan, relasi, dan perkembangan cerita.
- Side quest dapat memperkenalkan kisah lokal dan memberi konteks pada dunia.
- Pilihan pemain dapat memengaruhi hasil quest tertentu, relasi NPC, atau hadiah. Hindari membuat semua pilihan memerlukan percabangan cerita yang terlalu mahal untuk diproduksi.
- Cerita utama sebaiknya dibagi menjadi arc per wilayah agar mudah dikembangkan secara bertahap.

---

## 4. Struktur Dunia dan Zona

Dunia dibagi menjadi beberapa jenis area dengan aturan yang jelas.

### 4.1 Safe Zone

Contoh: kota besar, kota pelabuhan, desa, penginapan, dan distrik perumahan.

Aturan dasar:
- Monster tidak menyerang pemain di area aman.
- PvP tidak aktif.
- Pemain tidak dapat menyerang pemain lain.
- Pemain dapat mengakses toko, bank/storage, crafting station, housing, party, guild, dan fasilitas sosial.
- NPC menjalankan rutinitas sederhana agar kota terasa hidup.

### 4.2 Adventure Zone

Contoh: hutan, padang rumput, pantai liar, gua, jalan antarkota, dan reruntuhan terbuka.

Aktivitas:
- Main quest dan side quest.
- Pertarungan melawan monster dan elite.
- Gathering, mining, fishing, hunting, dan eksplorasi.
- Penemuan peti, lokasi rahasia, material, dan mini-boss.
- Event dunia yang dapat diikuti beberapa pemain.

### 4.3 Challenge Zone

Contoh: dungeon, raid, arena boss, dan lokasi endgame.

Aktivitas:
- Dungeon dengan objektif dan mekanik khusus.
- Boss dengan beberapa fase.
- Raid yang membutuhkan koordinasi kelompok.
- Tantangan dengan tingkat kesulitan berbeda.

### 4.4 Contoh wilayah awal

Baseline wilayah yang diusulkan: lima regional hub yang terhubung Starway, bukan satu map raksasa. Nama/detail masih dapat direvisi; lihat [World Atlas](WORLD_ATLAS.md).

| Wilayah | Identitas | Fasilitas / sumber daya | Ide konten |
|---|---|---|---|
| **Luminara Harbor** | Kota pelabuhan yang ramai dan ramah untuk pemain baru | Fishing, fish market, general merchant, guild desk | Tutorial, quest awal, pelayaran, rumor jalur hilang |
| **Eldermarch** | Kota perdagangan dan pusat aktivitas | Auction house, toko perlengkapan, layanan petualang | Quest kota, perdagangan, event sosial |
| **Ironpeak** | Kota pegunungan dan pusat pengrajin | Blacksmith, mining, material logam | Blueprint senjata, tambang, monster pegunungan |
| **Sylvanreach** | Desa di tepi hutan ajaib | Gathering, herbalism, alchemy | Cerita roh hutan, bahan potion, dungeon akar kuno |
| **Skyglass Vale** | Lembah tinggi dan pusat sumber Starway | Sanctum, arsip, kristal langit | Klimaks misteri utama, observatorium dan pilihan akhir |

Gurun, kepulauan, rawa, atau kota bawah tanah adalah kandidat ekspansi setelah lima wilayah baseline selesai, bukan komitmen rilis pertama. Setiap wilayah baru sebaiknya memperkenalkan satu identitas gameplay atau sumber daya yang berbeda.

---

## 5. Kota dan Fasilitas Safe Zone

Kota adalah tempat pemain mempersiapkan petualangan, bertemu pemain lain, mengurus ekonomi, dan beristirahat.

| Fasilitas | Fungsi utama |
|---|---|
| Adventurer's Guild | Main quest, side quest, bounty, party board, informasi wilayah |
| Blacksmith | Forge, repair, upgrade senjata dan armor |
| Armor / Weapon Merchant | Membeli perlengkapan dasar dan item tertentu |
| General Merchant | Alat, bahan umum, dan perlengkapan perjalanan |
| Potion Shop | Potion, consumable, dan bahan alchemy |
| Fish Market | Menjual ikan dan hasil tangkapan |
| Auction House / Market | Perdagangan antar pemain, jika sistem ekonomi sudah siap |
| Inn / Tavern | Interaksi NPC, rumor, quest, dan aktivitas sosial |
| Stable | Mengelola mount |
| Storage | Menyimpan item dan material |
| Housing District | Mengakses rumah atau plot milik pemain |

Setiap kota tidak harus memiliki semua fasilitas. Keunikan fasilitas dapat mendorong pemain mengunjungi kota lain dan membuka peluang perdagangan.

---

## 6. Sistem Combat

### 6.1 Prinsip combat

Combat adalah fitur penting, tetapi bukan satu-satunya alasan bermain. Pertarungan harus responsif, mudah dibaca, dan memiliki kedalaman saat pemain menghadapi musuh yang lebih kuat.

Mekanik dasar yang direncanakan:
- Light attack dan heavy attack.
- Combo berdasarkan senjata.
- Dodge / evade.
- Block dan parry untuk senjata yang mendukung.
- Lock-on target.
- Skill aktif dan ultimate.
- Stagger / poise untuk memberi bobot pada serangan.
- Stamina atau resource lain yang membatasi aksi tertentu.

### 6.2 Senjata awal yang bisa dipertimbangkan

| Senjata | Identitas gameplay |
|---|---|
| Sword & Shield | Seimbang, pertahanan, counter |
| Greatsword | Lambat, damage dan stagger tinggi |
| Dual Blades | Cepat, combo panjang, mobilitas tinggi |
| Spear | Jangkauan dan serangan presisi |
| Bow | Serangan jarak jauh dan posisi |
| Staff | Sihir dan serangan elemental |
| War Scythe | Jangkauan luas dan efek khusus |

Daftar ini bukan komitmen untuk versi pertama. Pilih beberapa senjata yang paling berbeda untuk prototipe awal.

### 6.3 Weapon mastery dan build

- Pemain meningkatkan mastery dengan menggunakan senjata.
- Mastery membuka skill, variasi combo, atau peningkatan karakteristik senjata.
- Satu jenis senjata dapat memiliki lebih dari satu gaya pengembangan.
- Pemain tidak dikunci permanen pada satu class.
- Build dibentuk melalui kombinasi senjata, skill, equipment, dan aksesori.

### 6.4 Jenis musuh

- **Common enemy:** sering ditemui, pola mudah dipelajari.
- **Elite enemy:** varian lebih kuat dengan pola atau kemampuan khusus.
- **Field boss:** muncul di wilayah terbuka dan dapat dilawan beberapa pemain.
- **Dungeon boss:** bagian dari pengalaman dungeon dengan mekanik khusus.
- **Raid boss:** tantangan kelompok dengan koordinasi dan fase pertarungan.

Tidak semua musuh perlu memiliki tingkat kesulitan Soulslike. Kesulitan tertinggi sebaiknya difokuskan pada boss, dungeon tingkat tinggi, dan raid.

---

## 7. Equipment, Loot, dan Progression Gear

### 7.1 Slot equipment

- Main weapon
- Head
- Chest
- Hands
- Legs
- Feet
- Accessory 1
- Accessory 2
- Necklace / amulet

### 7.2 Rarity

Rarity sementara:

1. Common
2. Uncommon
3. Rare
4. Epic
5. Legendary
6. Mythic

Perbedaan rarity sebaiknya tidak hanya berupa angka statistik. Gear tingkat tinggi dapat memiliki efek unik yang mendorong build tertentu.

### 7.3 Sumber equipment

- Drop dari monster dan boss.
- Hadiah quest.
- Dungeon dan raid.
- Crafting dari blueprint.
- Merchant atau event tertentu.
- Reward eksplorasi dan lokasi rahasia.

### 7.4 Upgrade dan modifikasi

Sistem yang dapat dikembangkan:
- Upgrade level equipment.
- Enchant atau imbue.
- Rune / gem slot.
- Perbaikan durability, jika sistem durability digunakan.
- Transmog atau cosmetic appearance agar pemain dapat mempertahankan tampilan favorit.

Hindari terlalu banyak lapisan upgrade pada versi pertama. Sistem harus mudah dipahami dan tidak membuat progression terasa seperti pekerjaan administratif.

---

## 8. Forge, Crafting, dan Profesi

### 8.1 Blacksmithing

Pemain mengumpulkan material, memperoleh blueprint, lalu membuat senjata atau armor di forge.

Contoh alur:
1. Mengumpulkan ore dari mining.
2. Mengolah ore menjadi ingot.
3. Mendapatkan blueprint dari quest, dungeon, boss, atau pedagang.
4. Mengumpulkan material tambahan.
5. Membuat item di blacksmith station.
6. Meng-upgrade atau memodifikasi item jika tersedia.

Forge dapat tersedia di kota dan, pada tahap pengembangan lanjutan, di rumah pemain.

### 8.2 Life Skills

| Life Skill | Kegiatan | Kegunaan hasil |
|---|---|---|
| Fishing | Memancing di laut, sungai, dan danau | Dijual, dimasak, quest, koleksi |
| Mining | Menambang ore dan kristal | Forge, crafting, perdagangan |
| Gathering | Mengumpulkan tanaman, kayu, jamur | Cooking, alchemy, crafting |
| Cooking | Memasak bahan menjadi makanan | Buff, konsumsi, pesanan NPC |
| Alchemy | Membuat potion dan bahan khusus | Combat, eksplorasi, crafting |
| Blacksmithing | Membuat dan memperbaiki gear | Equipment dan ekonomi |
| Trading | Membeli dan menjual barang antarkota | Penghasilan dan progression ekonomi |

Setiap Life Skill dapat memiliki level dan mastery sendiri. Pemain sebaiknya bisa memilih fokus tanpa merasa wajib memaksimalkan semuanya.

### 8.3 Fishing sebagai contoh sistem detail

Fishing dapat mencakup:
- Spot memancing dengan jenis ikan berbeda.
- Rod, umpan, dan perlengkapan dengan kualitas berbeda.
- Variasi ikan umum, langka, dan legendaris.
- Mini-game sederhana agar aktivitas tidak hanya menunggu timer.
- Koleksi ikan dan catatan penemuan.
- Fish market untuk menjual hasil tangkapan.
- Ikan tertentu untuk resep masakan atau quest.

---

## 9. Player Housing dan Base Decoration

Pemain dapat memiliki tempat tinggal yang menjadi ruang personal dan tempat memajang pencapaian.

### 9.1 Bentuk housing

- Rumah kecil di desa.
- Rumah kota.
- Cottage dekat hutan atau pantai.
- Workshop dengan fasilitas crafting.

Pilihan lokasi, biaya, dan kepemilikan dapat ditentukan setelah struktur dunia dan ekonomi lebih matang.

### 9.2 Dekorasi

- Meja, kursi, tempat tidur, lemari, rak, dan karpet.
- Lampu, lukisan, tanaman, dan ornamen.
- Rak senjata dan pajangan armor.
- Trophy dari boss dan dungeon.
- Aquarium untuk koleksi ikan.
- Dekorasi musiman atau hadiah event.

### 9.3 Fasilitas fungsional

| Fasilitas | Kegunaan |
|---|---|
| Storage | Penyimpanan tambahan |
| Personal Forge | Crafting atau upgrade tertentu |
| Kitchen | Memasak |
| Garden | Menanam tanaman atau bahan tertentu |
| Trophy Room | Memajang koleksi dan pencapaian |
| Aquarium | Memajang ikan hasil tangkapan |

Housing sebaiknya memberi manfaat dan ekspresi personal, tetapi tidak boleh menjadi syarat wajib untuk menyelesaikan cerita utama.

---

## 10. Dungeon, Boss, dan Aktivitas Kelompok

Dungeon merupakan konten terstruktur yang menggabungkan eksplorasi, combat, puzzle ringan, dan boss.

### 10.1 Struktur dungeon

Contoh alur:
1. Masuk melalui pintu dungeon atau party matchmaking.
2. Menjelajahi beberapa ruangan.
3. Mengalahkan musuh penjaga atau menyelesaikan objektif.
4. Mengaktifkan mekanisme atau membuka segel.
5. Menghadapi mini-boss atau elite.
6. Melawan boss utama.
7. Mendapatkan loot, material, dan kemungkinan blueprint.

### 10.2 Contoh dungeon sementara

| Dungeon | Tema | Mekanik / hadiah yang mungkin |
|---|---|---|
| Sunken Archive | Perpustakaan kuno yang terendam | Ruang tersembunyi, teka-teki air, blueprint |
| Rootbound Hollow | Terowongan akar di bawah hutan | Akar bergerak, monster tanaman, material herbal |
| Emberdeep Mine | Tambang yang ditinggalkan | Jalur runtuh, mineral langka, gear tematik |
| Skyglass Observatory | Observatorium di dataran tinggi | Puzzle cahaya, jalur Starway, akses cerita |

Nama dan mekanik dungeon masih berupa ide awal.

### 10.3 Boss design

Boss harus memiliki identitas, pola serangan yang terbaca, variasi fase, dan hadiah yang relevan. Hindari hanya menaikkan HP dan damage.

### 10.4 Multiplayer

- Party untuk dungeon standar: target awal maksimal 4 pemain.
- Raid: dapat dikembangkan untuk kelompok lebih besar, misalnya 8 pemain.
- Loot personal untuk menghindari perebutan item.
- Kesulitan dan statistik boss menyesuaikan jumlah pemain secara terukur.
- Pemain solo tetap dapat mengakses sebagian besar cerita utama.

---

## 11. Multiplayer, Sosial, dan Ekonomi

### 11.1 Fitur sosial

- Friend dan party system.
- Guild.
- Emote dan chat.
- Trading antarpemain.
- Aktivitas bersama di kota.
- Event dunia.
- Dungeon matchmaking.

### 11.2 Ekonomi

Dunia dapat menggunakan mata uang utama untuk transaksi NPC dan mata uang atau token khusus untuk fitur tertentu bila benar-benar diperlukan.

Sumber pemasukan pemain:
- Menjual loot monster.
- Menjual hasil fishing, mining, dan gathering.
- Menyelesaikan quest.
- Membuat item untuk dijual.
- Trading antarkota.
- Event dan dungeon.

Sink ekonomi:
- Membeli perlengkapan dan bahan.
- Forge dan upgrade.
- Biaya housing dan dekorasi.
- Mount dan layanan perjalanan.
- Repair atau layanan lain jika dibutuhkan.

Trading antarpemain dan auction house perlu dirancang dengan perlindungan terhadap duplikasi item, penipuan, bot, dan inflasi. Fitur ini bisa ditunda sampai ekonomi inti stabil.

---

## 12. Mount, Koleksi, dan Aktivitas Tambahan

Fitur opsional yang dapat memperkaya dunia:

- **Mount:** kuda, hewan fantasi, atau kendaraan khusus wilayah.
- **Collections:** ikan, material, catatan lokasi, monster, dan item unik.
- **Achievements:** tantangan eksplorasi, combat, crafting, dan sosial.
- **World Events:** monster menyerang pos, festival kota, pengiriman barang, atau portal terbuka.
- **Treasure Hunting:** petunjuk dan peta harta karun.
- **Player Fashion:** outfit, transmog, emote, dan kosmetik senjata.
- **Reputation:** reputasi dengan kota, guild, atau kelompok NPC.

Fitur tambahan dipilih berdasarkan prioritas dan kapasitas tim, bukan semuanya harus hadir pada rilis pertama.

---

## 13. Progression Pemain

Progression disarankan terdiri dari beberapa jalur yang saling mendukung.

| Jalur | Yang berkembang |
|---|---|
| Character Level | Statistik dasar dan akses konten |
| Weapon Mastery | Kemampuan dan spesialisasi senjata |
| Life Skill Mastery | Kualitas hasil dan akses aktivitas baru |
| Equipment Progression | Kekuatan dan variasi build |
| Exploration | Peta, lokasi, koleksi, dan rahasia |
| Reputation | Akses quest, layanan, atau hadiah tertentu |
| Housing | Ruang, fasilitas, dan dekorasi |

Pemain dapat menentukan fokus: petarung, pengrajin, nelayan, penjelajah, pedagang, atau kombinasi beberapa peran.

### 13.1 Alur pemain baru

1. Membuat karakter dan memulai di area awal.
2. Mengenal kota, safe zone, dan Adventurer's Guild.
3. Menjalani tutorial combat dan eksplorasi.
4. Menerima quest untuk menyelidiki gangguan Starway.
5. Membuka akses ke wilayah petualangan pertama.
6. Mendapatkan pengenalan singkat tentang gathering atau fishing.
7. Menemukan dungeon atau mini-boss pertama.
8. Kembali ke kota untuk menjual loot, membuat perlengkapan, dan menerima petunjuk cerita berikutnya.

---

## 14. Gameplay Loop

### Loop petualangan

1. Mengambil quest atau memilih tujuan eksplorasi.
2. Pergi ke wilayah luar kota.
3. Menjelajahi, bertarung, mengumpulkan bahan, atau menemukan rahasia.
4. Menyelesaikan objektif, dungeon, atau boss.
5. Mendapatkan loot, material, informasi, dan progression.
6. Kembali ke kota atau rumah.
7. Menjual hasil, melakukan crafting, memperbaiki gear, dan mempersiapkan perjalanan berikutnya.

### Loop Life Skill

1. Memilih aktivitas dan lokasi.
2. Membawa alat dan bahan yang diperlukan.
3. Melakukan aktivitas seperti fishing, mining, atau gathering.
4. Mengumpulkan hasil dan meningkatkan mastery.
5. Menjual, memasak, crafting, menyimpan, atau menggunakan hasilnya.
6. Membeli alat atau membuka lokasi aktivitas yang lebih baik.

Kedua loop harus saling terhubung tanpa membuat pemain merasa wajib melakukan semua aktivitas.

---

## 15. Arah Visual dan Audio

### 15.1 Visual

Arah visual yang disarankan adalah **stylized adventure fantasy**:
- Warna lebih hangat dan beragam daripada dark fantasy murni.
- Kota memiliki arsitektur dan suasana yang khas.
- Alam terlihat menarik untuk dijelajahi.
- Area berbahaya boleh lebih misterius, gelap, atau intens.
- Karakter dan equipment punya siluet yang mudah dikenali.
- VFX combat jelas dan tidak menutupi animasi atau telegraph serangan.
- UI mudah dibaca pada PC, mobile, dan console.

### 15.2 Audio

- Musik kota yang santai dan memiliki tema masing-masing.
- Musik eksplorasi yang berubah sesuai wilayah.
- Musik combat yang meningkat saat bertemu elite atau boss.
- Suara lingkungan seperti ombak, angin, burung, air, dan aktivitas pasar.
- Audio feedback yang jelas untuk serangan, parry, crafting, fishing, dan loot.

---

## 16. Rencana Pengembangan di Roblox

Game ini cukup besar. Sebaiknya dibangun melalui vertical slice dan penambahan konten bertahap, bukan membuat seluruh dunia sekaligus.

### Phase 1 — Core Prototype

Tujuan: membuktikan bahwa kontrol karakter dan combat menyenangkan.

Target:
- Satu area uji kecil.
- Satu karakter pemain.
- Dua atau tiga jenis senjata.
- Light attack, heavy attack, dodge, block/parry dasar.
- Satu monster biasa dan satu mini-boss.
- UI health, stamina, dan skill sederhana.

### Phase 2 — Core RPG Systems

Target:
- Inventory.
- Equipment slots.
- Character stats dan leveling.
- Weapon mastery awal.
- Loot drop.
- Quest sederhana.
- Save/load data yang aman.

### Phase 3 — Town & Safe Zone

Target:
- Satu kota awal.
- NPC dan toko.
- Blacksmith dan storage.
- Safe zone rules.
- Interaction system.
- Party dasar.

### Phase 4 — Life Skills & Housing Prototype

Target:
- Fishing yang memiliki mini-game sederhana.
- Satu jenis gathering atau mining.
- Crafting senjata dasar.
- Satu rumah atau plot contoh.
- Dekorasi dan penyimpanan dasar.

### Phase 5 — Dungeon & Co-op

Target:
- Satu dungeon lengkap.
- Boss dengan beberapa pola serangan.
- Party hingga 4 pemain.
- Loot personal.
- Scaling kesulitan yang diuji.

### Phase 6 — Story Region & Expansion

Target:
- Wilayah awal yang utuh.
- Main quest arc pertama.
- Side quest dan NPC penting.
- Kota dan area tambahan.
- Dungeon dan boss baru.
- Life Skill dan item tambahan.

### Target vertical slice pertama

Versi awal yang bisa dimainkan sebaiknya hanya mencakup:
- 1 safe-zone town.
- 1 area petualangan di luar kota.
- 1 dungeon.
- 1 alur quest pendek dengan awal dan akhir.
- 2–3 jenis senjata.
- 3–5 jenis monster biasa.
- 1 boss.
- Inventory dan equipment dasar.
- Fishing atau mining sebagai satu Life Skill awal.
- Forge sederhana.
- Party co-op dasar.

Jika bagian kecil ini sudah menyenangkan, sistem dan wilayah dapat diperluas dengan risiko lebih rendah.

---

## 17. Catatan Teknis Awal untuk Roblox

Poin berikut merupakan arahan awal, bukan rancangan teknis final.

- Gunakan server sebagai otoritas untuk damage, loot, transaksi, crafting, dan penyimpanan progression agar lebih sulit dieksploitasi.
- Pisahkan sistem menjadi modul yang jelas: combat, weapon, inventory, equipment, quest, NPC, dungeon, life skills, economy, housing, dan party.
- Rancang UI dengan mempertimbangkan PC, mobile, dan controller sejak awal.
- Optimalkan jumlah NPC, monster, efek, dan objek dunia untuk menjaga performa di perangkat berbeda.
- Gunakan streaming dan pembagian area secara hati-hati untuk dunia yang luas.
- Simpan data pemain dengan validasi server dan penanganan kegagalan penyimpanan.
- Uji multiplayer sejak awal; jangan menunggu semua fitur selesai.
- Pastikan transaksi, drop, dan crafting tidak dapat dijalankan hanya berdasarkan klaim dari client.

---

## 18. Batasan dan Prinsip Desain

Agar ruang lingkup tidak membesar tanpa kendali:

1. Jangan membuat semua wilayah, senjata, dan profesi sekaligus.
2. Jangan menjadikan semua aktivitas sebagai syarat main quest.
3. Jangan membuat safe zone hanya sebagai tempat teleport dan mengambil quest; kota harus punya alasan untuk dikunjungi.
4. Jangan membuat gear terbaik hanya bisa dibeli dengan Robux.
5. Hindari pay-to-win. Monetisasi lebih cocok untuk kosmetik, outfit, mount skin, emote, dan dekorasi.
6. Pastikan aktivitas Life Skill menyenangkan, bukan hanya menunggu timer panjang.
7. Pastikan pemain solo tetap dapat menikmati cerita utama.
8. Buat identitas dunia dan cerita sendiri; gunakan game lain hanya sebagai referensi genre atau kualitas pengalaman, bukan untuk menyalin lore, karakter, map, atau desain khasnya.

---

## 19. Hal yang Masih Terbuka untuk Dikembangkan

Bagian ini sengaja belum diputuskan agar konsep tetap fleksibel.

- Arcane Vale adalah judul kerja proyek; subtitle Beyond the Horizon bersifat opsional.
- Baseline v0.1 mengusulkan lima wilayah; jumlah kerajaan dan ekspansi baru masih terbuka.
- Baseline v0.1 mengusulkan regional map terhubung melalui Starway, dengan kota dan adventure zone lokal berjalan bersama; pembagian place final akan diuji.
- Detail Starway dan penyebab The Vanishing Routes diusulkan dalam World Atlas dan Quest Catalog.
- Antagonis utama yang diusulkan: Archivist Caelen; lihat NPC Directory dan Quest Catalog.
- Bagaimana classless weapon system diseimbangkan?
- Apakah semua senjata bisa digunakan semua karakter?
- Bagaimana detail statistik, rarity, upgrade, enchant, dan durability?
- Bagaimana aturan trading dan auction house agar ekonomi tidak rusak?
- Bagaimana cara pemain memperoleh rumah dan memperluasnya?
- Apakah mount hanya untuk transportasi atau juga punya fungsi lain?
- Seberapa besar dunia dan jumlah pemain per server yang realistis untuk Roblox?
- Fitur mana yang benar-benar masuk rilis pertama?

---

## 20. Ringkasan Identitas Game

**Arcane Vale** adalah dunia petualangan fantasi yang hidup. Pemain datang untuk mengikuti cerita dan menjelajahi tempat baru, tetapi mereka bisa bertahan karena banyak hal lain yang dapat dilakukan: bertarung, menyelesaikan dungeon, memancing, menambang, memasak, menempa senjata, berdagang, berkumpul di kota, dan membangun rumah.

Kota adalah tempat aman untuk hidup dan berinteraksi. Alam liar adalah tempat untuk mengambil risiko dan menemukan hal baru. Dungeon adalah tempat menguji kemampuan. Cerita utama menyatukan semuanya.

> **Prinsip inti:** Pemain seharusnya selalu punya tujuan petualangan, tetapi tidak harus selalu bertualang dengan cara yang sama.

---

*Dokumen ini adalah konsep awal. Nama, lore, wilayah, angka progression, daftar fitur, dan urutan pengembangan masih dapat diubah sesuai kebutuhan produksi.*