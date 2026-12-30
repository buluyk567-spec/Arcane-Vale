# World Atlas — Region, Town & Zone Registry

**Draft untuk ditinjau.** Klasifikasi: **SAFE** = kota/sanctuary (tidak ada damage/PvP; fasilitas); **ADVENTURE** = eksplorasi, gathering, common/elite, field encounter; **CHALLENGE** = dungeon/boss/puzzle yang diakses secara terstruktur. Menara landmark adalah simbol tiap region; tidak semua harus berupa dungeon terpisah. Nama seluruh kota dicatat eksplisit. Tipe zona mengikuti fungsi, bukan suasana (kota gothic dapat aman; pulau langit dapat berbahaya).

## Peta perjalanan

```mermaid
flowchart LR
 W01["1 Luminara Coast"] --> W02["2 Eldermarch"]
 W02 --> W03["3 Sylvanreach"]
 W03 --> W04["4 Ironpeak"]
 W04 --> W06["5 Mournbone Reach"]
 W06 --> W07["6 Aeralis Archipelago"]
 W07 --> W08["7 Tempest Crown"]
 W08 --> W05["8 Skyglass Vale"]
```

| Region / ID | Kota utama (SAFE) | Area ADVENTURE | Area CHALLENGE | Menara ikonik / lokasi |
|---|---|---|---|---|
| 1 W01 Luminara Coast | Luminara Harbor | Saltwind Shore, Fishing Cove, Broken Pier | D01 Sunken Archive | T01 Lanternspire, SAFE di kompleks mercusuar |
| 2 W02 Eldermarch | Crossroads Market (nama kota) | Goldleaf Fields, Roadmarker Camp, Crossroads Bridge | D02 Broken Waystation | T02 Triplewind Tower, SAFE di alun-alun mill |
| 3 W03 Sylvanreach | Heartroot Village | Moonfern Wood, Moonfern Falls, Singing Stones | D03 Rootbound Hollow | T03 The Living Belfry, SAFE di plaza akar |
| 4 W04 Ironpeak | Hammerhold | Cinderstep Pass, Ore Shelf, Tram Station | D04 Emberdeep Mine | T04 Cinder Crown, ADVENTURE di punggung gunung |
| 5 W06 Mournbone Reach | Hollowrest | Duskfen Causeway, Cairnback Basin, Mourner's Walk | D06 The Ossuary Below | T06 Ossuary Spire, ADVENTURE di dalam lengkung tulang |
| 6 W07 Aeralis Archipelago | Windwake Haven | Sunmeadow Isle, Driftgarden, Cloudrunner Causeway | D07 The Unmoored Garden | T07 Sailspire, SAFE di tengah pelabuhan udara |
| 7 W08 Tempest Crown | Galeshield Station | Thunderwalk Ridges, Rainveil Steps, Broken Conductor | D08 Thunderline Vault | T08 Stormneedle, ADVENTURE di tebing terlindung |
| 8 W05 Skyglass Vale | Astral Refuge | Echo Terraces, Echo Bridge, Lens Station | D05 Skyglass Observatory | T05 Atlas Spire, CHALLENGE (puncak observatorium) |

Setiap region memiliki **satu kota/pemukiman utama** untuk produksi awal, dengan beberapa distrik di dalamnya, bukan kota tambahan yang mahal. Tidak ada kota tanpa klasifikasi. Safe Zone termasuk fasilitas dan zona perlindungan di sekeliling landmark safe; jika menara berada di adventure/challenge, tidak dianggap safe meskipun vista-nya indah. Kode zoning/marker dapat digunakan di RegionConfig.

## Combat encounter registry

Setiap adventure region memiliki 4 common archetype dalam visi penuh, 1 elite, 1 optional field boss, dan 1 boss dungeon utama. Field boss tidak merupakan syarat story dan boleh ditunda. P1 hanya W01 E101–E103 dan Tidebound Sentinel; full bestiary [BESTIARY](../combat/BESTIARY.md), semua fisik/kekuatan/lore boss [BOSS_ENCOUNTERS](../combat/BOSS_ENCOUNTERS.md), encounter/puzzle [COMBAT_EXPLORATION](../combat/COMBAT_EXPLORATION.md).

| Region | Common roster | Elite | Field boss opsional (ADVENTURE encounter) | Dungeon boss utama (CHALLENGE) |
|---|---|---|---|---|
| W01 | Sandscuttler, Brine Wisp, Reefbound Marauder, Skimfin | Breakwater Brute | Saltwind Behemoth | Tidebound Sentinel |
| W02 | Thistle Hare, Waylost Bandit, Dustling, Roadbarrow Automaton | Misguided Caravan Guard | Thresh, the Runaway Harvester | Hollow Tollkeeper |
| W03 | Mossling, Thornback Boar, Spore Sprite, Canopy Weaver | Rootbound Stalker | Thorncrown Stag | Verdant Colossus |
| W04 | Slatecrawler, Cinder Wisp, Rusted Hauler, Frostmantle Skater | Emberhide Ram | Rimehorn, the Ironclad Ram | Furnace Warden |
| W06 | Ash Mote, Mourning Hound, Husk Lantern, Cairnwing | Bonewake Custodian | Cairnback's Last Vigil | The Bell-Eater |
| W07 | Cloudray, Gale Sprite, Vineglider, Anchor Crablet | Drift Sentinel | Aurora Kite | Windkeeper |
| W08 | Static Mote, Boltwing, Shielded Relay Golem, Rainveil Strider | Thunderclad | Stormwake Wyvern | Tempest Conductor |
| W05 | Echo Sentry, Prism Mote, Lost Atlas Construct, Horizon Lancer | Mirror Keeper | Unwritten Marshal | Avarn, the First Warden |

## Visual direction

Arah: stylized 3D adventure fantasy yang makin kontras secara emosional. Buat langit, siluet menara dan landmark terbaca dari jalur kedatangan. Setiap region memakai motif Starway ring kompas empat arah dengan material lokal. Tingkat horror bersifat atmosferik, makhluk fantasi dan skeleton kuno tanpa gore, tetap sesuai target Roblox. Jangan menyalin bentuk, layout, musuh, karakter atau prop khas game referensi; desain berikut orisinal.

### W01 Luminara Coast — Luminara Harbor

SAFE district: Arrival Pier, Guild Plaza, Market Row, Lantern Inn, Training Yard, Lanternspire Courtyard.
- **Visual:** biru laut, sandstone krem, genteng terakota, pagar kayu dan bendera kain. Laut berkilau di cahaya pagi. Palet #E4C998 / #397D85 / #AD6652 / #F4E5CD. Siluet pelabuhan dari dermaga.
- **Menara T01 Lanternspire:** mercusuar ramping batu krem, atap tembaga, tiga jendela prisma dan proyeksi bintang ke laut. Cahaya berkedip salah pada pembukaan; setelah M04 stabil. Menjadi simbol orang yang menunggu pulang.
- **Adventure:** Saltwind Shore berupa pantai dangkal dan tebing ringan; Fishing Cove damai tapi bukan zona aman penuh; Broken Pier pecah dengan cargo dan marker. Jalur kembali pendek.
- **Challenge D01:** Sunken Archive, perpustakaan terendam; pilar mosaik dan katup, air biru gelap, Tidebound Sentinel. Tidak ada berenang menjadi syarat.
- **Fasilitas:** guild, forge, merchant, fish market, storage/inn. NPC N01–N06. Resources coastal fish, copper, driftwood; 3 monster common untuk P1, common keempat dan elite/field boss ditunda.
- **Setpiece:** papan mercusuar bertuliskan nama kapal yang belum kembali, satu nama menjadi kunci epilog.

### W02 Eldermarch — Crossroads Market

SAFE district: Starway Pavilion, Courier Post, Market Square, Triplewind Mill, Hearth Pantry, Market Office.
- **Visual:** ladang gandum, jalan batu, lumbung timber-frame, jembatan tua, bendera marun. #D4B45A / #77834B / #B7ADA0 / #8A444A.
- **T02 Triplewind Tower:** menara lonceng-kincir bertingkat dengan tiga kipas kain berbeda arah; jam jalan raya menandai keberangkatan setiap kurir, simbol komunitas.
- **Adventure:** Goldleaf Fields, Crossroads Bridge di luar gate, Roadmarker Camp. Jalan berulang diwujudkan dengan signage/rute buntu yang jelas, bukan labirin panjang.
- **D02 Broken Waystation:** terminal tua rusak, puzzle rambu dan Hollow Tollkeeper yang berpindah antar pintu tertelegraph.
- **Fasilitas:** guild branch, cooking, general merchant, storage, map desk. NPC N07–10; wheat, orchard fruit, iron scrap. Highlight: pasar kosong kembali ramai secara visual/epilog personal.

### W03 Sylvanreach — Heartroot Village

SAFE district: plaza Heartroot, Spirit Shrine, Alchemy Cottage, Nursery Walk.
- **Visual:** kanopi hijau tua, tanah keemasan, rumah bundar kayu, jembatan akar, lampion, jamur bercahaya #376B50 / #82A36D / #A78ACA / #E6C470.
- **T03 The Living Belfry:** menara tumbuh dari batang pohon hidup, ruang lonceng akar dan bunga emas menggantung; sinyal melemah ketika akar kehilangan daya, mekar setelah M10.
- **Adventure:** Moonfern Wood, Moonfern Falls, Singing Stones; petunjuk bentuk + warna/nada. Tidak wajib parkour.
- **D03 Rootbound Hollow:** ruang akar dan batu melingkar, puzzle resonansi, Verdant Colossus.
- **Fasilitas:** gathering/alchemy, potion, ranger board; N11–14. Moonfern, mushroom, heartbark. Highlight: Oru membawa pemain ke ukiran kuno yang membedakan ingatan dari kehidupan.

### W04 Ironpeak — Hammerhold

SAFE district: Forge Court, Supply Hall, Warm Hearth Clinic, lift entrance.
- **Visual:** slate blue dan salju di puncak, bara oranye di bengkel, kaca kuning, rel dan tungku. #626F81 / #464D56 / #E6EDF0 / #E39B53.
- **T04 Cinder Crown:** menara tungku dari batu gelap dan cincin besi tembaga, mengeluarkan uap hangat di antara salju. Menjadi penanda rute di adventure pass; tidak perlu boss tersendiri.
- **Adventure:** Cinderstep Pass, Ore Shelf, Tram Station; jalur elevasi dengan guardrail.
- **D04 Emberdeep Mine:** pendingin, rel, ventilasi, Furnace Warden; bahan embersteel.
- **Fasilitas:** forge lanjutan, mining, supply, clinic; N15–18. Highlight: kontrak kristal Atlas Engine dan koordinat jaringan relay kuno.

### W06 Mournbone Reach — Hollowrest (zona mencekam)

SAFE district: Shelter Gate, Mourning Hall, Candlemarket, Watch Barracks. Kota kecil berlapis batu gelap, rumah rendah beratap slate, lentera amber, segel pelindung. Penduduk hidup dan hangat meski dunia luar meresahkan.
- **Visual:** hamparan abu, rumput hitam-ungu, air rawa seperti kaca, tebing dan hutan mati. Di tengah lembah terbaring **kerangka Cairnback**, makhluk penjaga langit purba berukuran pegunungan dengan bentuk campuran kura-kura purba dan pari bersayap, rusuk melengkung seperti jembatan dan pelat cangkang tulang. Bukan tengkorak manusia atau tiruan monster dari game lain. Kabut tipis, jatuhan debu emas, cahaya biru pudar. #2B303C / #656575 / #B3AE91 / #E4AF69 / #7860A1.
- **T06 Ossuary Spire:** menara memorial obsidian dan perunggu yang didirikan di antara rusuk, tidak meniru struktur tulang; cincin nama berputar perlahan, lonceng berbunyi ketika gema mengulang ucapan. Terlihat dari safe gate.
- **Adventure:** Duskfen Causeway (jembatan rawa), Cairnback Basin (vista kerangka), Mourner's Walk (makam simbolik dan lampion). Enemy: Ash Mote (slow projectile), Mourning Hound (telegraph lunge), Husk Lantern (construct dengan shield), elite Bonewake Custodian. Ancaman atmosferik, tanpa jumpscare keras.
- **D06 The Ossuary Below:** tiga ruang bawah pelat cangkang: memorial, puzzle gema asli vs proyeksi berdasarkan timestamp/jejak cahaya, boss **The Bell-Eater** (construct yang menelan resonansi; bell pulse dengan zona aman dan core terbuka). Reward relay key R06, blueprint Mournguard.
- **Fasilitas:** candlemarket, storage, keeper archive, watch board; N23–26. Resources ashmoss, fossil resin, echo quartz.
- **Setpiece cerita:** nama permukiman **Vesper Quay** tercatat di memorial, dengan rekaman lama Elin dan Alia. Disadari bahwa suara bukan pesan hidup. Setelah arc, kabut berkurang di jalur utama, bukan berubah menjadi wilayah cerah.

### W07 Aeralis Archipelago — Windwake Haven (langit cerah)

SAFE district: Airship Dock, Windwake Square, Sailmaker Workshop, Sky Orchard Terrace.
- **Visual:** pulau batu berumput mengambang di lautan awan, air terjun turun ke kabut, jembatan kayu, turbin kain, pertanian bunga dan rumah atap biru. Palet #8BC9DD / #79A97B / #F2DFAB / #7388B7 / #F8F6E9. Kapal udara dipakai sebagai transisi/cutscene pendek; tidak mengharuskan simulasi terbang bebas.
- **T07 Sailspire:** menara putih bersegi dengan tiga layar kain raksasa yang mengembang berbeda arah, compass ring di tengah. Tiang-tiang kecil mengarah ke pulau tetangga; siluet mudah dikenali dari dock.
- **Adventure:** Sunmeadow Isle, Driftgarden, Cloudrunner Causeway; rute fix bridge/lift/boat interaksi, checkpoint di pulau agar jatuh tidak menghukum berat. Common: Cloudray, Gale Sprite, Vineglider; elite Drift Sentinel. Fleksibilitas jalur lewat pilihan ferry, bukan physics flight.
- **D07 The Unmoored Garden:** rumah kaca pulau terapung, puzzle 3 counterweight/rune; boss **The Windkeeper** (construct kebun, push telegraph, core setelah anchor aktif). Reward R07, blueprint Windweave.
- **Fasilitas:** airship travel, gardening (opsional), merchant, map/kite workshop; N27–30. Resources cloud cotton, sunfruit, windglass.
- **Setpiece:** pemain menyalakan anchor pulau, menyaksikan boat kecil kembali tanpa kehilangan kota lain. Konsep relay tersebar dibuktikan secara fisik.

### W08 Tempest Crown — Galeshield Station (langit badai)

SAFE district: Sheltered Dock, Workshop Hall, Signal Room, Weather Shelter. Menara grounding dan kanopi logam melindungi penduduk, badai tampak di luar. 
- **Visual:** pulau batu tinggi terapung di lautan awan kelabu, hujan miring, kilat jauh, air mengalir, teknik tembaga dan marmer, lampu amber. #33475E / #777F9B / #B77A4D / #F3C66E / #8ED8F0; kontras dengan langit Aeralis yang cerah. Hindari flash layar cepat; gunakan cahaya lokal dan mode efek rendah.
- **T08 Stormneedle:** menara bilah tembaga dengan empat penangkal petir seperti tuning fork di puncak, cincin isolator putih; mengarahkan energi cuaca ke jaringan. Terlihat saat awan sesekali terbuka.
- **Adventure:** Thunderwalk Ridges, Rainveil Steps, Broken Conductor. Zona hazard kilat ditandai simbol lingkaran cukup lama, jalan aman tetap ada; tidak menjatuhkan pemain dari map berulang kali. Common: Static Mote, Boltwing, Shielded Relay Golem; elite Thunderclad.
- **D08 Thunderline Vault:** ruang konduktor, puzzle arah aliran, boss **Tempest Conductor** (core bersirkulasi di 3 pilar, pemain menonaktifkan satu per kesempatan). Reward R08, blueprint Stormlink.
- **Fasilitas:** weather workshop, relay board, supply shop/storage; N31–34. Resources fulgurite fantasy, storm silk, copper coil.
- **Setpiece:** badai terpisah menjadi koridor awan yang menunjukkan Skyglass Vale. Pemain memperoleh prosedur memulihkan jaringan tanpa membawa kembali gema palsu.

### W05 Skyglass Vale — Astral Refuge (langit senja, final)

SAFE district: Refuge Gate, Archive Shelter, Memorial Plaza, Safe Observatory Annex. Lens Station dan Echo Bridge di luar pelindung = ADVENTURE.
- **Visual:** lembah batu putih di atas awan, matahari senja, rasi bintang, menara prisma, refleksi cahaya. #797DAA / #E1DEED / #D9BD76 / #7FD5DF / #25344F.
- **T05 Atlas Spire:** menara observatorium berongga dengan cincin kompas mengambang, lens vault di bawahnya; landmark final dan arena interior, tidak perlu dungeon tambahan.
- **Adventure:** Echo Terraces, Lens Station, Echo Bridge; enemy Echo Sentry, Prism Mote, Lost Atlas Construct, Horizon Lancer, elite Mirror Keeper; optional Unwritten Marshal.
- **D05 Skyglass Observatory:** log, puzzle relay singkat, pertarungan langsung tiga fase melawan **Avarn, the First Warden**, pencipta Starway yang menjadi tiran. Atlas Engine hanya perangkat arena, bukan final boss. Epilog di ruangan aman setelah Avarn benar-benar kalah.
- **Fasilitas:** archive, refuge, supply, lens repair, memorial; N19–22, N35 villain (boss, non-service). Materials skyglass shard, star quartz.
- **Setpiece epilog:** semua delapan menara memancarkan cahaya stabil; proyeksi kota yang hilang memudar tetapi daftar nama kembali ke dunia fisik.

## Navigasi, ukuran, dan produksi

- Scope penuh adalah visi, bukan MVP. W01 saja yang ditargetkan P1; wilayah berikut dirilis per chapter.
- Satu menara per region merupakan prop landmark modular yang dibangun setelah greybox jalur. Tinggi dan skala diukur saat blockout, tidak perlu wilayah super luas. Satu establishing shot singkat saat kedatangan (opsional skip).
- Regional map terhubung lewat Starway. Kota dan adventure lokal satu map sesuai uji, dungeon via entry/checkpoint; tidak perlu satu seamless map raksasa. Gerbang terkunci sampai prasyarat cerita; setelah ending fast travel bebas untuk region yang sudah dikunjungi.
- Untuk dunia langit gunakan mesh pulau statis modular, scenery awan sederhana, lift/bridge/ferry yang deterministik; ground collision/respawn teruji. Horror cukup lighting, tata ruang dan suara lingkungan orisinal; bukan detail ekstrem.
- Referensi visual eksternal hanya sebagai inspirasi abstrak; bentuk dan arsitektur konsep di sini merupakan usulan orisinal.
