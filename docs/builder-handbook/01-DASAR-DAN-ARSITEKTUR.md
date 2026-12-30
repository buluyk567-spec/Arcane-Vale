# 01 — Dasar membangun game
[Kembali ke daftar isi](README.md)

## Yang perlu kamu bayangkan
Game bukan hanya map dan karakter. Ada **data** (misalnya damage pedang), **aturan** (kapan damage berlaku), **presentasi** (animasi dan suara), dan **penyimpanan** (progress pemain). Mereka harus terhubung, tetapi tidak harus menjadi satu script raksasa.

Contoh pemain menekan tombol serang: client membaca input → sistem combat memeriksa state/cooldown → animasi dan efek dimulai → server memvalidasi serangan dan menghitung hasil yang sah → pemain dan monster melihat reaksi yang sesuai. Animasi menggambarkan aksi, bukan satu-satunya bukti damage.

## Istilah dasar
| Keyword | Arti sederhana dan kapan dipakai |
|---|---|
| Game loop / core loop | Siklus kegiatan utama. Jelajah → fight → reward → upgrade → jelajah wilayah berikutnya. |
| Gameplay mechanic | Satu aturan yang bisa dimainkan, seperti dodge, crafting atau parry. |
| Prototype / proof of concept | Versi sangat kecil untuk membuktikan ide bisa berjalan; boleh menggunakan aset kotak. |
| Test place / sandbox | Tempat percobaan terpisah agar map utama tidak rusak. |
| Vertical slice | Potongan kecil dengan kualitas mendekati target akhir: eksplorasi, combat, cerita, reward dan save saling terhubung. |
| MVP | Versi minimum yang bisa dimainkan dan diuji. Tidak berarti semua fitur rancangan selesai. |
| Framework | Fondasi aturan yang dapat dipakai ulang oleh banyak konten, contohnya Boss Framework untuk beberapa boss. |
| Module / ModuleScript | Potongan kode yang punya tugas tertentu dan dapat dipanggil sistem lain. |
| Controller | Bagian yang mengelola perilaku, misalnya movement atau kamera pemain. |
| Service | Pengelola satu tanggung jawab bersama, seperti quest, damage atau inventory; dapat berupa service buatan proyek atau service bawaan Roblox. |
| Data-driven | Statistik, moveset, quest dan konfigurasi dipisah dari mesin logika. Menambah monster cukup memasukkan data dan aset jika perilakunya sudah didukung. |
| Config | Pengaturan yang dapat diubah, misalnya cooldown 3 detik, jarak 15 studs. |
| ID / identifier | Kode unik stabil, seperti E101 atau M01, bukan nama tampilan yang mungkin diubah. |
| State | Kondisi saat ini: idle, attack, mounted, dead, dan sebagainya. |
| State transition | Perpindahan state setelah syarat dipenuhi; penting agar tidak dash, parry dan ultimate sekaligus jika dilarang. |
| Dependency / interface | Ketergantungan dan kontrak antarsistem: quest meminta hasil kematian boss tanpa perlu tahu seluruh kode combat. |
| Event | Pemberitahuan sesuatu terjadi: boss defeated, NPC interacted, player died. |
| Debounce | Mencegah pemicu berulang terlalu cepat; tidak sama dengan aturan cooldown gameplay. |
| Cooldown | Waktu tunggu yang memang bagian mekanik. |
| Lifecycle / cleanup | Mengatur spawn, aktif, reset, dan penghapusan koneksi, objek, timer setelah fitur selesai. |

## Roblox Studio: istilah yang sering muncul
| Keyword | Arti dan kegunaan |
|---|---|
| Experience / Place | Experience adalah payung game; place adalah scene/map yang dapat menjadi bagian experience yang sama. |
| Explorer / Properties | Panel pohon objek dan panel pengatur nilai objek. |
| Workspace | Tempat objek dunia aktif, seperti terrain, bangunan dan karakter. |
| ServerScriptService | Tempat script server yang tidak perlu diakses client. |
| ReplicatedStorage | Penyimpanan aset atau modul yang perlu tersedia di kedua sisi; bukan tempat rahasia. |
| ServerStorage | Tempat template dan aset khusus server yang tidak langsung disalin ke client. |
| StarterPlayer / StarterGui | Template script pemain dan antarmuka yang disalin ke pemain saat masuk/respawn sesuai perilaku Roblox. |
| Script / LocalScript / ModuleScript | Kode berjalan di konteks yang sesuai; modul menyediakan fungsi/data. Konteks Script juga bergantung pada RunContext dan lokasinya. |
| Instance / Model / Part | Objek Roblox; Model adalah kelompok objek, Part adalah bagian fisik dasar. |
| Attribute / CollectionService tag | Metadata dan label objek; berguna untuk menandai zona, spawner, titik interaksi tanpa membuat script tiap objek. |
| Humanoid / HumanoidRootPart | Komponen karakter standar dan bagian pusat yang kerap dipakai untuk posisi/gerak. Custom creature tidak wajib menggunakan humanoid. |
| Luau | Bahasa scripting Roblox. |
| Stud | Satuan jarak dunia Roblox. Gunakan skala karakter sebagai patokan ukuran. |
| Client / server | Client adalah Roblox yang dijalankan pemain; server mengelola kebenaran dunia bersama. |
| Replication | Penyelarasan objek/state yang diizinkan antarsisi. Tidak semua perubahan client otomatis berlaku ke server. |
| RemoteEvent / RemoteFunction | Kanal komunikasi antarsisi; RemoteEvent untuk pesan, RemoteFunction untuk request-response yang menunggu hasil. |
| Server authoritative | Server memutuskan damage, loot, progress, biaya/reward; request client harus diperiksa. |
| Latency / ping | Waktu tunda jaringan. Aturan timing parry harus tetap konsisten dan diuji dengan lag. |
| Client prediction | Respons visual segera di client supaya input terasa cepat; server tetap mengonfirmasi hasil sah. Lanjutan, bukan syarat prototype awal. |
| Network ownership | Pembagian simulasi fisika part antara client dan server. Perlu hati-hati untuk kendaraan dan keamanan. |
| DataStore | Penyimpanan data persisten pemain; operasi bisa gagal, perlu penanganan retry dan pengamanan data. |

## Cara membaca struktur sistem
Misalnya ada 32 jenis monster. Hindari 32 script copy-paste yang seluruh isinya sama.
- EnemyConfig: profil, statistik, aset, moveset.
- EnemyController: menjalankan AI dan navigasi tiap monster.
- CombatService: menghitung hit, damage, status dan validasi.
- EncounterSpawner: spawn, reset dan cleanup.
- UI/VFX: menampilkan yang terjadi, tidak memberi damage sendiri.

Nama modul ini hanya ilustrasi. Minta Codex mengikuti konvensi repo yang sudah ada dan menjelaskan hubungan modul sebelum membuat nama/struktur baru.

## Istilah Git dan workflow
| Keyword | Artinya |
|---|---|
| Repository / repo | Tempat menyimpan source, dokumentasi, histori perubahan. |
| Branch | Jalur perubahan terpisah, cocok untuk eksperimen. |
| Commit | Catatan satu perubahan dengan pesan jelas. |
| Diff | Perbedaan sebelum/sesudah perubahan. |
| Pull request / PR | Tempat mereview perubahan sebelum digabung. |
| Merge | Menggabungkan perubahan ke branch tujuan. |
| Regression | Fitur yang sebelumnya berhasil menjadi rusak setelah perubahan. |
| Revert | Membatalkan perubahan melalui commit baru (bedakan dari reset yang menulis ulang histori). |
| Refactor | Merapikan cara kode bekerja tanpa sengaja mengubah perilaku. |
| Technical debt | Masalah yang ditunda karena membuat solusi cepat; perlu dicatat supaya tidak menumpuk. |

## Contoh instruksi ke Codex
> Baca desain mekanik dan cerita dan struktur project saat ini. Buat prototipe kecil dalam test place, bukan map utama. Pisahkan config dari logika. Gunakan framework reusable; UI/efek tidak menentukan damage. Validasi hasil penting di server. Sebelum perubahan, jelaskan modul yang terkena dampak; setelah perubahan, laporkan file yang berubah, cara menjalankan test, hasil yang benar-benar diuji, dan keterbatasan. Jangan menambah fitur di luar scope.

## Cara menilai hasil
- Bisa menjelaskan alur input sampai hasil? Bisa menambah satu variasi monster tanpa copy semua kode?
- Semua sistem berhenti atau reset dengan benar saat karakter mati, keluar area, atau respawn?
- Server memvalidasi aksi/hasil; tidak percaya angka damage atau reward dari client?
- Ada commit kecil yang dapat direview?
- Jangan menganggap kode yang sudah ditulis sudah pasti berjalan di Roblox Studio.

Rujukan resmi: [Roblox client-server](https://create.roblox.com/docs/projects/client-server), [Keamanan client-server](https://create.roblox.com/docs/scripting/security/client-server-boundary), [Data stores](https://create.roblox.com/docs/cloud-services/data-stores).
