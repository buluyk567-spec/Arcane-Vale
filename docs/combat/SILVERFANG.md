# Silverfang • Acuan gameplay R6

2 Januari 2027 · [Kontrol](CONTROL_MAP.md) · [Parameter](../../data/combat/prototype.json) · [Katalog](../items/WEAPON_CATALOG.md) · [Urutan pengerjaan](../production/ROADMAP.md)

Gunakan ID **WP-SW** dan keluarga SW. Pemuatan item, resep, slot Rune, pilihan M01 dan progres tetap memakai ID lama. Acuan terakhir yang memiliki laporan gabungan adalah ArcaneVale-Silverfang-Presence-V1.rbxlx. Periksa build lokal lebih baru sebelum membuat perubahan. Angka dari Play Solo di bawah berlaku untuk skenario dummy dalam laporan.

## Gerak dan kamera

- R6 dengan pengendali gerak Arczi. WASD kontinu, jalan 12 dan sprint 27 dengan Ctrl kiri. Space untuk lompat. Pertahankan gerak menyamping, mundur dan diagonal. Pada skrip lab, ForceStopSprint atau SwordActing tanpa BasicRate menghentikan sprint. Periksa gate aktual bila versi berbeda. Tidak perlu tap ganda, Alt, roll atau dodge terpisah.
- V mengatur SmoothShiftLock. Shift kiri untuk dash Swavi. Pertahankan arah gameplay saat kamera skill bergerak dan kembalikan posisi, FOV serta mode input saat selesai, batal atau respawn.
- Dalam Lab.rbxlx, client dan server sudah menerapkan 92 × 0,5 = 46 stud/detik. Maju dan samping 0,50 detik, mundur 0,37 + 0,15 detik. Server menolak dash yang bertumpuk, memeriksa stun dan DashAfter, serta menyaring input 0,20 detik. Ini bukan janji cooldown efektif. Arah dapat dikoreksi dan rintangan menghentikan gerak. Pertahankan pemeriksaan state saat di udara.
- **Jangan membagi dua lagi.** Secara ideal 46 × 0,50 memberi 23 stud. Laporan Presence mencatat sekitar 21,37 stud saat draw dalam satu percobaan. Ukur jarak di medan aktual. Jangan menyamakan dash ini dengan luncuran skill 2 atau memberi kebal otomatis.

## Presence V1 dan basic V4

X mencabut atau menyimpan satu pedang. Saat tersimpan, bilah diagonal di punggung dan gagang di bahu kanan. Saat siap, tangan kanan dekat paha dan ujung mengarah ke depan. Sudut ke bawah pada uji diam sekitar 28–32°, berjalan atau sprint sekitar 24–36°. Jaga napas, perpindahan berat, inspeksi setiap 8–14 detik serta koreksi bahu dekat lereng dan dinding. Jangan mengganti siklus langkah.

- Pertahankan satu SilverGrip Motor6D. Pisahkan kurva Body dan Blade di Blender. Acuan equip pada 60 fps memakai sentuh f18, perpindahan kontrol f21, tarik f23, bilah bebas f40, putar f46–66 dan siap f82. Simpan satu input M1/1/2 yang sah selama draw. Combat boleh mengambil alih sejak f40. Unequip punya lintasan tersendiri, pindah ke punggung f42 lalu lepas f44 dari 60 frame. X sendiri tidak menghasilkan damage.
- Lima klik menghasilkan lima hit dengan total sekitar 48 pada dummy. Hit 1–4 memakai tumpuan bergantian dan torso merendah serta berputar. Jaga lintasan tangan dan ujung bilah dari 4 ke 5. Putaran rendah, tahan sejenak, lalu lepas tanpa melompat. Jangan membuat charge kelima menjadi tombol RMB. Pertahankan kontrol gerak selama M1 sesuai fase.
- Ikuti lintasan bilah dengan sabit angin putih perak tebal, isi tembus pandang, tepi terang dan sisa angin. Ayunan kosong tetap punya jejak. Picu reaksi, bunyi benturan dan hitstop hanya pada kontak sah. Pisahkan volume hit dari ukuran efek.
- Pilihan audio awal M1 1–2 `129132458685715`, 3 `123240796092086`, 4 dan pelepasan 5 `96348440865044`, charge 5 `7257508422`. Pertahankan potongan suara dan transisi halus build terakhir. Selaraskan pergantian charge ke lepas dengan ayunan, hindari memutar seluruh klip secara bertumpuk.

## Dua skill yang diterima

| Aksi | Gerak dan kontak | Hasil laporan |
|---|---|---|
| 1 • Vacuum Severance V2 | 2,05 detik, cooldown 8 detik. Pressure Cut f18, Inward Spiral f48, Vacuum Collapse f98 pada 60 fps. Tahan sebelum hit 3, lepaskan tekanan angin tertebal. Tanpa cutscene. | 9,2 + 10 + 19,2 ≈ 38,4. Hitstop visual 30/40/71 ms. |
| 2 • Tempest Rush V1 | 2,10 detik. Kamera saat kuda-kuda kembali sebelum luncuran. Tusuk maksimal 11 stud, berhenti di badan atau dinding. Sapuan 360° radius 9 stud dari posisi akhir aktual. Cek halangan, batas vertikal dan registry per fase. Tanpa proyektil. | 18 + 26 = 44 jika keduanya kena. Hitstop 33/67 ms. Di ruang sempit atau ReduceMotion pertahankan kamera aman. |

Jangan menerapkan P=100 katalog sebagai damage dummy. Ukur ulang untuk balance. HUD hanya menampilkan aksi yang tersedia. Skill 3 tidak ada pada Silverfang. Parry F, guard, Q lock-on, pembatas stamina dan tombol ultimate perlu verifikasi. Parrying dan Stunned diuji lewat atribut simulasi di Presence.

## Fallen Sovereign — The Sword Execution • brief, belum diterima

Target 5,20 detik dan maksimal lima lawan. Lempar dengan seluruh tubuh, dash rendah melewati target, lalu tolak ke atas. Tentukan pose tangkap reverse grip dahulu. Rancang putaran bebas multiaksis yang kontinu menuju gagang. Putaran equip belum membuktikan tangkapan udara. Perlambat presentasi lokal saat tangkap, percepat hunjaman dan serap berat saat satu lutut turun.

Sekitar 3,30 detik, kontak ujung pedang memicu retakan bercabang mengikuti material dan normal permukaan. Serpihan sementara, tanpa perubahan terrain permanen. Urutkan tebasan tertunda menurut arah dan posisi musuh. Gunakan lintasan yang melewati tubuh dan reaksi berbeda, hindari X identik. Pulihkan grip, kamera, gerak dan bersihkan efek. Periksa input dan timing dari hasil lokal sebelum menandai selesai.

## Uji berikutnya di dunia

Pertahankan lab dan gunakan salinan Sword setelah disetujui. Usulan rute W01 mengikuti [M01–M02](../story/STORY_WALKTHROUGH.md) dan [atlas](../world/WORLD_ATLAS.md). Arrival Pier → Guild Plaza → Training Yard → Saltwind Shore → Broken Pier. Uji perpindahan SAFE ke ADVENTURE, visibilitas Lanternspire, sudut kamera di pilar, dash di tepi dermaga, kontak bilah pada pasir miring dan keterbacaan dua Sandscuttler. Cek juga respawn, pembatalan dan klien kedua.

Rig monster, mount, sayap dan boss mengikuti anatomi. Pisahkan pusat gerak, hitbox, penerima damage, titik impact dan respons. Jangan mewajibkan Torso atau Humanoid untuk setiap NPC. Uji target rendah dan boss tahan stagger secara terpisah. Server tetap memvalidasi kontak. Tambahkan Rune nanti sebagai lapisan yang mengikuti marker tanpa menggandakan damage.

## Sumber dan batas

Sumber lokal milik proyek berupa Animation-Pipeline-Test-V1/Lab.rbxlx untuk parameter dash, UJI-V2.md untuk Vacuum, UJI-Tempest-Rush-V1.md, UJI-Silverfang-Presence-V1.md, Presence.json dan preview. [Catatan keputusan](https://github.com/buluyk567-spec/Roblox-AI-Director/blob/main/CONTEXT.md) melengkapi data. Catatan ini tidak membuktikan uji multiplayer, performa perangkat, atau publikasi. File lokal tetap terpisah dari repo desain.
