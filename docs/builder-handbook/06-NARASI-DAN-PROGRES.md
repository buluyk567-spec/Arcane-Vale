# 06 — NPC, quest, cinematic dan progres
[Kembali ke daftar isi](README.md)

Konsep Arcane Vale combat-first, tetapi tiap perjalanan punya alasan emosional. Cerita disampaikan lewat gameplay. Istilah ini membantumu meminta Codex membuat sistemnya, bukan menyuruh menambah lore baru tanpa sengaja.

## NPC dan quest
| Keyword | Arti dan penggunaan |
|---|---|
| NPC interaction / proximity prompt | Pemain berinteraksi ketika dekat (tombol/interface sesuai device). |
| Dialogue tree | Percakapan dengan node dan pilihan jawaban; tiap pilihan menuju respons berbeda. |
| Dialogue node / choice / response | Bagian dialog, pilihan pemain, dan jawaban NPC. |
| Conditional dialogue | Respons bergantung pada quest, pilihan terdahulu, hubungan atau kondisi dunia. |
| Flag / quest state | Data yang mengingat keadaan, misalnya quest not started/active/completed dan clue ditemukan. |
| Quest objective | Tugas yang dapat diverifikasi, misalnya temukan arsip, lawan boss. |
| Prerequisite / dependency | Syarat untuk memulai langkah quest. |
| Quest chain / progression gate | Misi berurutan dan kondisi pembuka wilayah. Jangan gate dengan event opsional yang seharusnya bebas ditolak. |
| Quest journal / tracker | Catatan tujuan aktif, lokasi/clue, ringkasan lore. |
| Fail state / retry | Kondisi gagal dan cara melanjutkan/mengulang tanpa softlock. |
| Softlock | Permainan masih berjalan tetapi pemain tidak dapat maju karena state rusak atau syarat mustahil. |
| Idempotency | Aksi diproses aman jika terjadi dua kali; contoh memberi reward hanya sekali per penyelesaian. |
| Branch / consequence | Pilihan menghasilkan perubahan respons/flag yang disadari pemain; tidak semuanya harus mengubah ending. |
| NPC bark / ambient dialogue | Ucapan pendek saat eksplorasi atau combat, misalnya boss merespons fase tertentu. Jangan spam atau menutup cue penting. |
| Environmental clue | Bukti/narasi pada objek dunia; hubungkan dengan journal agar tidak perlu baca repo. |
| Investigation loop | Amati bukti → hubungkan clue → simpulkan/akses tujuan → lanjut gameplay. |
| Puzzle trigger / solve condition | Pemicu puzzle dan aturan solusi yang valid; beri petunjuk serta reset. |
| Companion / relationship flag | Teman perjalanan dan data hubungan; fitur lanjut, jangan dibuat jika bukan scope. |

## Cinematic dan cerita in-game
| Keyword | Arti |
|---|---|
| Cutscene trigger | Pemicu adegan berdasarkan lokasi/state/quest; tidak harus diulang tiap lewat. |
| Scripted camera / camera path | Kamera diarahkan oleh script melewati titik/target terencana; gunakan kamera lokal. |
| Establishing shot | Tampilan luas memperkenalkan lokasi, kota, menara atau arena. |
| Close-up / reaction shot | Fokus pada wajah, tangan, benda, reaksi untuk momen emosional. |
| Shot list / storyboard | Urutan bidikan, durasi, fokus, aksi, dialog; deskripsi yang bisa dieksekusi. |
| Blocking | Posisi dan pergerakan karakter/objek dalam adegan. |
| Camera blend / tween | Peralihan halus antarbidikan; hindari pusing dan kamera tembus geometri. |
| Letterbox | Bar sinematik opsional; jangan menghalangi kontrol/subtitle. |
| Subtitle / caption / narrator | Tulisan yang mudah dibaca; narator dapat teks/voiceover sesuai kebutuhan. |
| Control lock / restore | Mengunci input sewaktu perlu, mengembalikan kontrol/kamera/UI setelah selesai, skip atau gagal. |
| Skip / recap | Lewati adegan namun lore penting tetap tercatat di jurnal dan progress sah. |
| Cutscene event timeline | Urutan trigger seperti NPC bicara, pintu terbuka, camera cut, VFX, objective berubah. |
| Diegetic storytelling | Informasi muncul sebagai bagian dunia, misalnya tulisan di dinding, percakapan atau benda. |
| Boss intro / phase dialogue / defeat scene | Cerita boss hadir sebelum, saat fase, dan setelah pertempuran; gameplay tetap pusatnya. |

Contoh perintah: “Implementasikan adegan dari Narrative Campaign sesuai ID, bukan menulis ulang ceritanya. Trigger sekali per progress yang tepat; kamera wide memperkenalkan landmark lalu close-up benda penting, subtitle dan dialog sesuai screenplay. Simpan clue/journal server-side bahkan saat skip. Restore kamera/kontrol pada skip, respawn, disconnect dan kegagalan. Jangan paksa seluruh party menonton ulang cutscene personal; tentukan kebijakan co-op. Uji scene datang dari arah lain dan interaksi ulang.”

## Random encounters
| Keyword | Arti |
|---|---|
| Encounter pool / weighted spawn | Kumpulan event opsional dan bobot kemunculan berdasarkan biome. |
| Encounter trigger / eligibility | Syarat event boleh muncul: player dekat, progress sesuai, lokasi aman, tidak ada event konflik. |
| Encounter lifecycle | Available → offered → accepted/ignored → active → success/fail/expired → cleanup. |
| Cooldown / spawn cap | Batas frekuensi dan jumlah event aktif supaya dunia tidak penuh. |
| Opt-in / opt-out | Pemain memilih ikut atau mengabaikan. Tolak tidak menahan main quest. |
| Rescue / escort / defense / investigation | Variasi objective menolong, mengawal, bertahan, atau menyelidiki. |
| Callback | Respons/pertemuan kemudian yang mengingat bantuan pemain; tidak wajib bercabang ending. |
| Reward claim / attribution | Aturan siapa mendapat reward dan kapan dalam co-op. |
| Despawn / timeout | Event berakhir tanpa meninggalkan NPC, proyektil, musuh, atau marker tak berguna. |

Prompt: “Ambil RE01/RE02 dari Random Encounters ketika core W01 stabil. Buat framework encounter dengan config, eligibility, cooldown, accept/ignore, objective, success/fail/expiry, hadiah sekali jika berhasil, callback opsional dan cleanup. Pemain yang menolak tidak kehilangan main story. Uji dua pemain menerima event, gagal kemudian retry sesuai aturan, keluar zona dan spawn bertumpuk.”

## Progres, inventory dan ekonomi
| Keyword | Arti |
|---|---|
| Progression curve | Urutan peningkatan kemampuan, perlengkapan dan tantangan. |
| XP / level | Pengalaman dan tingkatan; jangan menjadi grind tanpa tujuan. |
| Loot table / drop rate | Daftar hadiah dan peluang atau jaminan; hindari bonus tak terbatas karena reset event. |
| Rarity / item tier | Kelangkaan atau tingkat kekuatan; tidak harus sama. |
| Item definition / item instance | Data umum item versus item milik pemain, misalnya stat roll atau ID unik. |
| Stack / capacity | Jumlah item sejenis yang menumpuk dan batas inventory. |
| Equip slot / loadout | Slot dan konfigurasi senjata/gear aktif. |
| Crafting recipe / resource sink | Bahan/biaya untuk membuat item atau mengurangi inflasi resource. |
| Buff / debuff / duration | Efek statistik, efek negatif, durasi; atur stacking dan reset. |
| Save schema / version migration | Bentuk data tersimpan serta cara membaca versi lama setelah sistem berubah. |
| Autosave / retry / session locking | Pola menyimpan berkala, mencoba lagi saat gagal, dan menjaga konflik sesi agar progress tidak hilang/tertindih. Implementasi perlu ditinjau berdasarkan batas API. |
| Checkpoint / respawn | Posisi dan status kembali setelah mati. |
| Pity / guaranteed reward | Jaminan hadiah dalam batas percobaan atau pertama kali clear; opsi desain untuk mengurangi grind, bukan wajib. |

## Checklist
- Dialog setiap pilihan punya respons; quest tetap valid saat menutup dialog, skip atau reconnect.
- Reward dan flag diberikan satu kali sesuai aturan; tidak bisa di-spam dari UI client.
- Boss punya kesempatan bercerita dalam permainan; info penting tersedia di main gameplay/journal.
- Cutscene tidak mengunci kamera/pemain terus-menerus.
- Puzzle menyediakan clue dan reset; event opsional tidak menahan ending.
- Uji save/load, kegagalan penyimpanan, dan progress versi sebelumnya dengan data uji, bukan data pemain sungguhan.

Rujukan: [Roblox camera](https://create.roblox.com/docs/workspace/camera), [ProximityPrompt](https://create.roblox.com/docs/reference/engine/classes/ProximityPrompt), [Data stores](https://create.roblox.com/docs/cloud-services/data-stores).
