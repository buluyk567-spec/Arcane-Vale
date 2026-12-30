# 04 — Pembangunan dunia dan transportasi
[Kembali ke daftar isi](README.md)

## Cara berpikir sebagai world builder
Dunia yang indah belum tentu nyaman dimainkan. Sebuah wilayah harus mempunyai identitas visual, cara pemain menemukan tujuan, variasi aktivitas, dan jalur yang bisa dilalui. Susun layout kasar dahulu, baru lighting, dekorasi, detail dan efek. Contoh Luminara: kota sebagai pusat aman, jalan pantai untuk eksplorasi, reruntuhan sebagai landmark, dungeon sebagai klimaks.

## Bahasa desain world
| Keyword | Arti dan kapan dipakai |
|---|---|
| Biome | Lingkungan khas dengan flora, material, cuaca dan suasana tertentu. |
| Region / zone / subzone | Wilayah besar, bagian dengan fungsi/tingkat bahaya, area kecil. Arcane Vale: SAFE, ADVENTURE, CHALLENGE. |
| Hub / safe zone | Pusat aman untuk NPC, forge, quest, tempat istirahat; tentukan combat disable dan aturan masuk/keluar. |
| POI (point of interest) | Lokasi menarik atau berguna, seperti shrine, tower, camp, ruins. |
| Landmark | Ciri besar yang mudah dikenali dari jauh dan membantu orientasi, misalnya menara unik atau tulang raksasa. |
| Skyline / silhouette | Bentuk garis besar bangunan/landscape dari jauh; bedakan menara tiap biome. |
| Sightline / vista | Jalur pandang menuju objek atau pemandangan penting. Gunakan pembuka/penutup pandangan sebagai momen penemuan. |
| Visual hierarchy | Mengarahkan perhatian lewat ukuran, cahaya, warna dan bentuk. |
| Composition / framing | Menyusun objek utama/sekunder agar pemandangan jelas dan estetis. |
| Foreground / midground / background | Lapisan dekat, menengah, jauh yang memberi kedalaman. |
| Color palette / value contrast | Warna khas dan kontras terang-gelap; sisakan kontras untuk jalur, musuh dan telegraph. |
| Environmental storytelling | Cerita melalui bekas pertempuran, surat, bangunan rusak, benda dan susunan lingkungan. |
| World scale / traversal time | Ukuran dunia dan waktu tempuh nyata. Uji dengan speed pemain; map besar kosong bukan target. |
| Critical path | Jalur utama menuju tujuan cerita. |
| Optional route / shortcut | Jalur tambahan untuk eksplor/reward atau mempercepat perjalanan kembali. |
| Chokepoint / gate | Titik sempit atau pembatas yang mengatur arus pemain; harus sesuai arena dan akses. |
| Backtracking | Kembali ke lokasi sebelumnya dengan tujuan baru atau shortcut, hindari perjalanan kosong. |
| Verticality | Perbedaan tinggi yang bisa dieksplorasi: tebing, jembatan, pulau terapung, tower. |
| Traversal | Gerakan melintasi dunia, termasuk jalan, mendaki, lompat, naik kapal dan mount. |
| Discovery / reward loop | Melihat POI → menjelajah → menemukan cerita/treasure/encounter → mendapat hasil. |
| Encounter density / pacing | Jarak/frekuensi pertempuran. Sisipkan jeda eksplorasi, clue atau pemandangan agar tidak monoton. |
| Dungeon layout | Urutan pintu masuk, ruang ancaman, puzzle, shortcut/checkpoint, arena boss, exit. |
| Arena readability | Ruang pertempuran terbaca; tidak terlalu gelap, kamera tidak tersangkut, batas jelas, cue terlihat. |
| Spawn point / checkpoint | Titik muncul atau kembali yang aman dan sesuai progress. |
| Greybox / blockout | Layout dengan part sederhana sebelum aset detail. |
| Modular kit | Komponen bangunan berulang: dinding, pintu, pilar, tangga, atap. |
| Set dressing / prop | Detail lingkungan yang membangun suasana tanpa menghalangi gameplay. |
| Collision proxy / collision groups | Bentuk collision sederhana dan aturan objek mana bisa bertabrakan. Model detail tidak selalu harus punya collision detail. |
| Navigation mesh / walkable path | Area yang dapat dijelajahi AI; periksa ramp, jembatan, lorong dan rintangan. |
| Trigger volume | Area yang memicu event saat syarat terpenuhi: cutscene, zona baru, encounter. |

## Contoh arahan visual yang jelas
Bukan: “Buat dark fantasy region yang keren.”
Lebih jelas: “Buat greybox wilayah mencekam berpusat pada kerangka raksasa original di lembah. Menara berbentuk pilar retak menjadi landmark, terbaca dari pintu masuk; jalur utama zig-zag dengan dua jalur opsional. Palette batu abu-abu, biru kusam, cahaya amber pada titik aman. Kabut cukup tipis supaya musuh dan jalur masih terbaca. Buat satu hub aman, satu jalur adventure, satu kantong challenge serta arena. Uji durasi tempuh dan pathfinding dulu.”

Untuk dunia langit, gunakan lapisan pulau dengan jarak visual; bayangkan jauh/dalam lewat background awan dan pulau dekoratif non-collision. Tidak harus setiap pulau terlihat dan aktif secara fisik bersamaan. Pastikan jalur legal terlihat, batas jatuh jelas dan respawn dapat diprediksi.

## Asset dan performa dunia Roblox
| Keyword | Arti |
|---|---|
| Terrain / voxel | Sistem medan Roblox untuk tanah, gunung, air dan sebagainya; voxel adalah unit volumetrik medan. |
| MeshPart | Objek dengan mesh bentuk custom. Dapat lebih cocok daripada menyusun banyak part kecil, tetapi tetap perlu anggaran material dan collision. |
| Instance streaming | Memuat sebagian isi Workspace sesuai area relevan ke client; bukan jaminan server AI otomatis tidur. |
| LOD (level of detail) | Tingkat detail berbeda sesuai jarak/kebutuhan; cek fitur yang tersedia, jangan asumsikan semua model custom otomatis optimal. |
| Draw call | Pekerjaan render untuk menggambar objek/material; banyak variasi dan efek dapat menambah beban. |
| Culling | Menghindari kerja visual objek yang tidak relevan/terlihat sesuai engine dan implementasi. |
| Object pooling | Menggunakan ulang objek berulang seperti VFX/projectile bila bermanfaat; cleanup state penting. |
| Asset budget | Batas berdasarkan pengukuran CPU/GPU/memori, jumlah material/partikel dan objek aktif; bukan angka polygon universal. |
| Multi-place | Memisahkan region/dungeon ke place dalam satu experience. |
| Teleport / loading transition | Perpindahan place dengan transisi; persiapkan data progres, failure/retry dan loading UI. Studio playtest biasa tidak membuktikan semua perpindahan published berjalan. |

## Mount: istilah dan cara kerja
| Keyword | Arti |
|---|---|
| Mount / dismount / summon / dismiss | Naik, turun, memanggil dan menghilangkan kendaraan/hewan. |
| Rider attachment / seat / weld | Titik/penghubung posisi pemain pada mount. Sesuaikan pose dan posisi; jangan membuat attachment bertabrakan sendiri. |
| Locomotion controller | Sistem membaca gerak dan mengatur speed, turn, idle/walk/sprint (tanpa mode run normal). |
| Ground check / slope limit | Memeriksa tanah dan lereng agar mount tidak mendaki dinding. |
| Rider animation | Animasi posisi duduk, gerak tubuh pemain sesuai mount. |
| Safe dismount | Turun di lokasi valid, tidak menembus batu/jatuh; jika tidak ada tempat aman, tolak dengan jelas. |
| Mounted state / restriction | Aturan combat, interaksi, safe zone dan dungeon ketika sedang naik mount. |
| Network ownership | Simulasi fisik client/server; perlu pengujian stabilitas multipemain dan validasi gerak. |
| Flight controller | Gerakan udara, ketinggian, arah, landing, no-fly area; jauh lebih kompleks daripada mount darat. |

Prompt contoh: “Buat mount darat transportasi saja. Gunakan MountController reusable, config speed/animasi, summon/dismiss, mounted state, peralihan kamera/controls, rider attachment, safe dismount dan reset setelah mati/teleport. Nonaktifkan combat sambil berkendara untuk prototype. Uji lereng, rintangan, tempat sempit, spam naik/turun dan respawn.”

## Kapal udara
| Keyword | Arti |
|---|---|
| Fixed route / waypoint route | Kapal melewati jalur tetap; bukan kendaraan yang bebas dikendalikan pemain. |
| Spline / easing | Kurva jalur atau penghalusan perpindahan sehingga gerak kapal tidak patah. |
| Kinematic / scripted motion | Gerakan yang diatur lewat script, tidak mengandalkan simulasi fisika kendaraan sepenuhnya. |
| Tween / CFrame | Perpindahan properti halus atau posisi+orientasi objek; moving model perlu pendekatan transformasi yang tepat. |
| Moving platform / passenger sync | Tantangan pemain tetap bergerak bersama kapal, bahkan ketika berjalan di dek; uji slip, collision dan jaringan. |
| Boarding / docking / transit / arrival | Fase naik, bersandar, perjalanan, tiba; tetapkan trigger, aturan dan fail-safe. |
| Cinematic transition | Kapal tampak bepergian lewat scene singkat; sebenarnya dapat diakhiri dengan teleport/loading ke tempat tujuan. |

Prompt bertahap: “Prototipe kapal dengan fixed route memakai jalur script, boarding terkontrol dan cutscene. Jangan buat free flight dulu. Fase boarding/ride/arrival harus bisa selesai dan dibatalkan aman. Uji dua pemain jika co-op. Jika ingin dek bebas berjalan, buat eksperimen moving platform terpisah; jika belum stabil, gunakan cinematic transportasi dahulu.”

## Checklist map
- Ada landmark dari pintu masuk? Jalur utama mudah dibaca tanpa UI penuh?
- Kota aman benar-benar punya fungsi; zona combat tidak bocor ke safe hub?
- Collision tidak membuat pemain/mount tersangkut; monster mencapai area relevan?
- PvE cue terbaca dalam kegelapan/kabut; kamera tidak tertutup dinding?
- Ukur FPS, memori, waktu perjalanan dan navigasi di perangkat target, termasuk GTX 1650/16 GB milik owner. 30 FPS stabil adalah target uji, bukan jaminan.
- Coba sesi Published untuk teleport dan lingkungan co-op bila diperlukan.

Rujukan: [Instance streaming](https://create.roblox.com/docs/workspace/streaming), [Teleporting](https://create.roblox.com/docs/projects/teleporting), [Network ownership](https://create.roblox.com/docs/physics/network-ownership), [Physics](https://create.roblox.com/docs/physics).
