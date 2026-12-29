# Arcane Vale — World Atlas v0.1

Status: usulan desain, bukan map yang telah dibangun. Lima wilayah merupakan target jangka panjang; P1 hanya W01. Level dan jarak adalah target playtest, bukan balancing final.

## 1. Geografi dan hukum dunia

Arcane Vale adalah cekungan benua yang dikelilingi laut di barat dan pegunungan di timur. Starway bukan sekadar portal: jaringan kuno memindahkan energi dan menyelaraskan jalur fisik. Setiap wilayah punya **Waystone**, yang memancarkan pola garis-kilatan menuju wilayah berikutnya. Jika simpul terganggu, jalan lokal masih terlihat tetapi ujung jalan berulang, peta kehilangan detail, dan gerbang tidak dapat dibuka. Gameplay memakai batas area yang tampak alami; tidak perlu mensimulasikan perubahan geometri dunia secara real-time.

```mermaid
flowchart LR
  W01["W01 Luminara Coast<br/>Luminara Harbor"] --> W02["W02 Eldermarch<br/>Crossroads Market"]
  W02 --> W03["W03 Sylvanreach<br/>Heartroot Village"]
  W03 --> W04["W04 Ironpeak<br/>Hammerhold"]
  W04 --> W05["W05 Skyglass Vale<br/>Astral Refuge"]
  W02 -. "Starway dipulihkan" .-> W01
  W03 -. "Starway dipulihkan" .-> W02
  W04 -. "Starway dipulihkan" .-> W03
  W05 -. "Starway dipulihkan" .-> W04
```

- Alur cerita bertahap. Setelah Waystone dipulihkan, pemain dapat kembali ke hub yang sudah terbuka.
- Kota dan wilderness wilayah yang sama sebaiknya ada dalam satu regional map; dungeon berupa instance/ruang terpisah. Perjalanan antardaerah terasa lewat gerbang, kapal, jembatan, atau lift dengan perpindahan terlindung loading.
- Peta wilayah menampilkan siluet landmark terpenting sejak pintu masuk. Selalu ada jalur jelas dari kota ke adventure zone dan jalan pulang.
- Safe zone bebas PvP dan monster. Challenge zone memiliki pintu/interaksi masuk yang jelas, loot personal dan opsi solo.
- Zona tidak dikunci oleh grind level; main quest dan progres cerita menjadi syarat utama. Rentang level merupakan rekomendasi draft.

| ID | Wilayah / level draft | Hub aman | Adventure zone | Dungeon / boss | Spesialisasi |
|---|---|---|---|---|---|
| W01 | Luminara Coast / 1–8 | Luminara Harbor | Saltwind Shore | D01 Sunken Archive / Tidebound Sentinel | Fishing, ore dasar |
| W02 | Eldermarch / 8–15 | Crossroads Market | Goldleaf Fields | D02 Broken Waystation / Hollow Tollkeeper | Cooking, perdagangan NPC |
| W03 | Sylvanreach / 15–22 | Heartroot Village | Moonfern Wood | D03 Rootbound Hollow / Verdant Colossus | Gathering, alchemy |
| W04 | Ironpeak / 22–30 | Hammerhold | Cinderstep Pass | D04 Emberdeep Mine / Furnace Warden | Mining, smithing |
| W05 | Skyglass Vale / 30–38 | Astral Refuge | Echo Terraces | D05 Skyglass Observatory / Atlas Engine | Eksplorasi, lore, kristal |

## 2. Art direction global

**Stylized adventure fantasy**, bentuk arsitektur sederhana namun siluet kuat, warna kaya, tekstur kayu/batu ringkas, lighting lembut. Favoritkan lanskap yang terasa hangat dan layak dikunjungi, bukan realisme mahal. Skala avatar tetap konsisten. Landmark besar memberi orientasi; detail kecil hanya ditempatkan di area yang dilihat dekat. Gunakan kit modular berulang: dinding, atap, tangga, tiang, jembatan, batu dan vegetasi. Motif Starway sama di seluruh region: cincin batu dengan tiga lengkung, simbol kompas bintang empat arah dan garis cyan berpendar, diberi variasi material lokal.

- Normal gameplay: cahaya natural, kabut berlapis sederhana, sedikit VFX; ketika memasuki dungeon kontras ditingkatkan untuk membaca telegraph.
- Semua titik interaksi memakai ikon/outline konsisten. Cahaya rute tidak boleh disalahartikan sebagai serangan. Monster dibedakan siluet dan animasi, bukan warna saja.
- SFX/ambience: ombak, pasar, dedaunan, palu, angin. Musik orisinal tiap wilayah, adaptif ketika combat bila produksi memungkinkan.
- Tiga sudut konsep per wilayah untuk tahap art: establishing panorama dari pintu masuk, street-level di hub, gameplay view adventure/dungeon. Tidak ada art final pada dokumen ini.

## 3. W01 — Luminara Coast (vertical slice)

**Kesan:** awal perjalanan yang nyaman, pelabuhan sibuk dan laut biru keemasan; misteri terlihat melalui mercusuar yang tidak lagi sinkron.

| Aspek | Arahan |
|---|---|
| Palet | Pasir #E4C998, teal laut #397D85, atap terakota #AD6652, krem #F4E5CD, cyan Starway #79DCE6 |
| Bentuk | Rumah batu putih 1–2 lantai, atap genteng miring, balkon kayu; tenda kain pasar, dermaga melengkung, mercusuar ramping |
| Lighting | Pagi cerah hingga senja emas; di gua arsip, biru-hijau dengan lampu hangat, minim kabut |
| Landmark | Lanternspire Lighthouse tampak dari dermaga dan Saltwind Cove; Waystone di ujung guild plaza |
| Kehidupan | Nelayan, magang guild, tukang besi, awak kapal; festival lampion adalah backlog |
| Suara | Debur air, camar, tali kapal, obrolan pasar, lonceng mercusuar |

**Layout:** pemain datang di Arrival Pier → Guild Plaza dan aula guild → Market Row (fasilitas inti) → Lanternspire bermenara di sisi barat → gerbang Coast Gate ke Saltwind Shore. Dari gate, satu jalur pantai bercabang ke Fishing Cove dan wreck camp; jalur setapak naik ke pintu Sunken Archive. Buat shortcut kembali ke kota setelah dungeon.

- Hub: guild desk, blacksmith/merchant dasar, storage, fishmonger, tavern kecil, Waystone. N01–N06.
- POI: Arrival Pier tutorial, Training Yard, Lanternspire Lighthouse, Saltwind Cove, Broken Pier, Sunken Archive.
- Resources: coastal fish, driftwood, copper ore, tideglass; hanya fishing dan forge sederhana di P1.
- Common: Sandscuttler (crab, telegraph capit), Brine Wisp (projektil), Reefbound Marauder (melee). Elite: Breakwater Brute (shielded).
- D01 Sunken Archive: 3 ruang (entry combat, valve/rune routing, arena). Tidebound Sentinel memutar cincin air; pukulan berat diawali telegraph; setelah energi turun 50% muncul dua pilar yang perlu dinonaktifkan. Arena tetap memiliki ruang aman. Reward blueprint Tideforged dan Route Fragment 1.
- Konflik: kapal dan surat dagang hilang ketika mercusuar berdetak dalam pola salah. Mira mencatat jadwal, Ilyas menemukan nada yang tidak alami. Arc pembuka berakhir dengan Waystone stabil dan Eldermarch terbuka.
- Secret opsional: rongga karang dengan diary navigator dan dekorasi kompas.
- P1 target: hub 5 POI fungsional, wilderness 3 encounter pocket, 1 fishing spot, 1 dungeon. Jangan memperluas pantai sebelum loop selesai.

## 4. W02 — Eldermarch

**Kesan:** pusat dagang berumput emas, bengkel, jembatan lengkung dan pasar; kemakmuran sedang terancam akibat rute perdagangan putus.

| Aspek | Arahan |
|---|---|
| Palet | Gandum #D4B45A, hijau zaitun #77834B, batu abu hangat #B7ADA0, marun #8A444A |
| Bentuk | Rumah timber-frame, atap slate gelap, gapura granit, lumbung tinggi, kincir angin, trotoar batu |
| Lighting | Siang hangat, bayangan tegas; debu tipis dekat ladang; malam lentera amber |
| Landmark | Triplewind Mill, bendera guild pedagang dan jembatan Crossroads Bridge |
| Kehidupan | Pedagang, koki, juru peta, kurir, petani; tawar-menawar dan pengiriman |
| Suara | Kincir, lonceng gerobak, api tungku, pasar |

**Layout:** Starway Pavilion → Crossroads Market/inn → mill/pantry → gate Goldleaf Fields → Roadmarker Camp → Broken Waystation. Jalur paralel di ladang memberi alternatif menghindari encounter.
- Hub: guild branch, general merchant, inn/cooking, map desk, storage; auction house hanya backlog.
- POI: Crossroads Bridge, Triplewind Mill, Courier Post, Goldleaf Fields, Broken Waystation.
- Resources: golden wheat, orchard fruit, iron scrap, roadstone.
- Common: Thistle Hare yang terdistorsi, Waylost Bandit (stun tertelegraf), Dustling. Elite: Misguided Caravan Guard.
- D02: susun tiga rambu sesuai log kurir, lawan Hollow Tollkeeper. Boss berpindah antar gerbang dengan tanda tujuan sebelum serangan, lalu terbuka untuk counter. Reward Route Fragment 2 dan blueprint Roadwarden.
- Konflik: salah satu pihak pasar memanfaatkan krisis; pemain menemukan bukti bukan monster yang pertama memutus jalan. Perdagangan NPC serta cooking baru dikenalkan; tidak perlu ekonomi pemain kompleks.
- Secret: bagasi kurir di bawah jembatan, membuka surat hadiah dekorasi.

## 5. W03 — Sylvanreach

**Kesan:** hutan penuh kehidupan, cahaya menembus kanopi, rumah melingkari akar raksasa; bukan hutan horor.

| Aspek | Arahan |
|---|---|
| Palet | Forest green #376B50, lumut #82A36D, ungu bunga #A78ACA, madu #E6C470 |
| Bentuk | Cottage kayu bulat, jembatan akar, gazebo daun, rune alami, jamur bercahaya sebagai penanda |
| Lighting | Dappled sunlight, hijau lembut; pada dusk bioluminesensi terkendali |
| Landmark | Heartroot Tree dengan pita dan lampion, Moonfern Falls |
| Kehidupan | Herbalist, spirit keeper, ranger, alchemist, anak pembuat lentera |
| Suara | Burung, gemericik air, daun, bunyi kecil roh |

**Layout:** Waystone di Heartroot Village → plaza pohon → jalur air terjun → Moonfern Wood → Singing Stones → Rootbound Hollow. Jalur kayu pendek dan cabang di bawah kanopi; tidak perlu memanjat pohon bebas.
- Resources: moonfern, spiral mushroom, heartbark, nectar.
- Common: Mossling, Thornback Boar, Spore Sprite. Elite: Rootbound Stalker.
- D03: cocokkan resonansi 3 rune akar dengan petunjuk visual; Verdant Colossus mengayun akar dan memunculkan zona spora. Pemain mematahkan akar pengikat saat telegraph selesai. Reward Route Fragment 3 dan blueprint Heartroot.
- Konflik: akar Starway tersumbat karena energi dialihkan. Konflik penduduk memilih apakah menyelamatkan akar tua atau memperluas desa; side quest memberi pilihan lokal, main arc konvergen.
- Secret: clearing kecil dengan Spirit Lantern cosmetic setelah puzzle dedaunan.
- Gathering/alchemy dimasukkan setelah W01 loop stabil; skill tidak wajib untuk main quest.

## 6. W04 — Ironpeak

**Kesan:** kota bengkel hangat di pegunungan dingin; salju tipis di luar, bara di dalam.

| Aspek | Arahan |
|---|---|
| Palet | Batu biru #626F81, besi #464D56, salju #E6EDF0, tembaga #B66C43, bara #E39B53 |
| Bentuk | Dinding batu masif, rangka kayu/besi, cerobong, rel angkut dangkal, lift, lampu tambang |
| Lighting | Langit dingin dan permukaan salju, kontras interior forge hangat; asap ringan |
| Landmark | Hammerhold Grand Forge, lift pengangkut ore, puncak Cinder Crown |
| Kehidupan | Smith, miner, mandor, engineer rel, tabib |
| Suara | Ketukan hammer, roda rel, hembus angin, gemeretak api |

**Layout:** Waystone di Hammerhold → forge court → supply hall → lift menuju Cinderstep Pass → ore shelf/tram station → Emberdeep Mine. Gunakan pergantian elevasi yang jelas dan guard rail, bukan jurang mematikan di jalur utama.
- Resources: iron ore, ember crystal, froststone, coal.
- Common: Slatecrawler, Cinder Wisp, Rusted Hauler. Elite: Emberhide Ram.
- D04: nyalakan pendingin dan alihkan rel/pasokan; Furnace Warden memiliki armor panas, ventilasi terbuka setelah knock/stagger, serta jalur panas bertanda jelas. Reward Route Fragment 4 dan blueprint Embersteel.
- Konflik: kontrak pengiriman kristal berlogo observatorium membuktikan seseorang mengambil inti Starway untuk mesin besar.
- Secret: helm penambang kuno di alcove off-route, koleksi.
- Pengenalan mining/upgrade lanjutan, satu kit tambang dapat dipakai ulang di dungeon.

## 7. W05 — Skyglass Vale

**Kesan:** puncak perjalanan, lembah batu pucat di atas lautan awan dengan kaca bercahaya, aurora halus dan langit malam penuh rasi.

| Aspek | Arahan |
|---|---|
| Palet | Slate violet #797DAA, putih batu #E1DEED, gold #D9BD76, cyan #7FD5DF, midnight blue #25344F |
| Bentuk | Menara observatorium bundar, jembatan melengkung, kaca prisma, teras batu, instrumen astronomi |
| Lighting | Fajar di atas awan; dungeon twilight biru-ungu dengan cahaya level rendah; efek tidak menyilaukan |
| Landmark | Skyglass Observatory dengan cincin langit yang bergerak perlahan, Atlas Spire |
| Kehidupan | Peneliti, mekanik lensa, penjaga perbatasan, pengungsi jalur hilang |
| Suara | Angin tinggi, chime kaca, resonansi mesin Starway |

**Layout:** Astral Refuge → stasiun lensa → Echo Terraces → broken bridge diperbaiki lewat quest → Skyglass Observatory. Awan dibatasi visual; perjalanan vertikal memakai lereng/lift, bukan parkour wajib.
- Resources: skyglass shard, star quartz, echo relic; bahan akhir bukan syarat grind.
- Common: Echo Sentry, Prism Mote, Lost Atlas Construct. Elite: Mirror Keeper.
- D05: gunakan empat fragment untuk orientasi pola, hadapi Atlas Engine; fase 1 telegraph sinar dan core terbuka; fase 2 rotasi cincin dengan safe gaps dan nonaktifkan junction, diakhiri pilihan naratif (tidak menciptakan dua dungeon).
- Konflik: Caelen mencoba mencegah runtuhnya suatu wilayah yang pernah hilang dari peta, dengan menarik energi semua simpul menuju satu jangkar. Ia sadar dampak ke wilayah lain tetapi yakin pengorbanan ini sementara.
- Ending konvergen: stabilkan Atlas Engine dengan empat simpul dan kembalikan jalur. Pemain memilih mengawasi penelitian Caelen atau memintanya menghadapi guild; percakapan akhir, memorial, reputasi lokal, dan kosmetik bervariasi, map utama tetap sama.
- Secret: pantulan Starway lama mengisyaratkan benua lain sebagai potensi ekspansi, tanpa menjanjikan konten.

## 8. Cara dunia terasa hidup dengan biaya kecil

Gunakan 2–3 titik rutinitas NPC per hub; karakter quest penting selalu dapat ditemukan melalui ikon/map meski aktivitasnya berpindah. Setiap quest penting menyimpan flag per pemain dan perubahan kecil seperti lampu Waystone menyala, dialog atau papan pengumuman baru. Hindari perubahan kota global yang merusak progres pemain lain. Variasi terlihat melalui background props, dialog, dan encounter reusable, bukan ratusan NPC aktif.

Detail tokoh: [NPC Directory](NPC_DIRECTORY.md). Alur quest: [Quest Catalog](QUEST_CATALOG.md). Batas implementasi: [Production Scope](PRODUCTION_SCOPE.md).
