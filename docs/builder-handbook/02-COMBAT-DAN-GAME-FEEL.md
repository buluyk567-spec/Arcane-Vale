# 02 — Combat dan game feel
[Kembali ke daftar isi](README.md) | [Lanjut ke monster/boss](03-MONSTER-DAN-BOSS-AI.md)

## Yang menentukan combat terasa bagus?
Bayangkan tebasan pedang yang benar-benar mengenai lawan: pose persiapan mudah dibaca, serangan memiliki bobot, damage terjadi tepat saat senjata menyentuh area target, ledakan efek/suara pendek muncul, musuh bereaksi, lalu pemain kembali dapat mengontrol karakter. Kombinasi itu disebut **game feel**. Animasi bagus saja belum cukup.

### Istilah dasar aksi dan timing
| Keyword | Arti, penggunaan |
|---|---|
| Moveset | Kumpulan aksi/motion satu senjata atau karakter; termasuk normal, heavy, skill dan pertahanan. |
| Light / heavy attack | Serangan ringan cepat versus serangan kuat yang lebih lambat atau membutuhkan resource. |
| Combo chain | Rangkaian serangan yang tersambung; contoh M1 1–4. |
| Combo window | Batas waktu agar input berikutnya bisa melanjutkan rantai. |
| Input buffer | Input yang disimpan sebentar saat aksi sebelumnya hampir selesai agar kombo responsif, bukan spam tanpa batas. |
| Input lock / action lock | Pembatasan aksi saat state tertentu. Definisikan aksi mana yang boleh dilakukan dan kapan. |
| Startup / wind-up | Persiapan sebelum hit; juga memberi kesempatan membaca serangan. |
| Active frames / hit window | Rentang waktu ketika serangan mampu mengenai target. |
| Recovery / endlag | Waktu setelah aksi sebelum aksi berikutnya. Recovery menciptakan risiko jika salah timing. |
| Cancel window | Rentang waktu aksi boleh dipotong oleh aksi lain; misalnya dodge di recovery akhir, bukan sepanjang heavy. |
| Attack commitment | Serangan yang sudah dilepas harus menyelesaikan bagian tertentu; tidak bisa selalu menghindari konsekuensinya. |
| Finisher | Serangan penutup combo atau eksekusi khusus ketika keadaan mengizinkan. |
| Animation marker | Penanda timeline seperti HitStart, HitEnd, Footstep, RecoveryEnd; tidak boleh menjadi satu-satunya sumber kebenaran damage server. |
| Telegraph | Tanda serangan sebelum hit: pose, cahaya, suara atau area peringatan. |
| Hit confirm | Konfirmasi bahwa serangan benar-benar mengenai musuh. Berbeda dengan efek mengayunkan senjata ke udara. |

### Deteksi hit dan reaksi
| Keyword | Arti, penggunaan |
|---|---|
| Hitbox | Area atau sapuan yang bisa memberikan hit; harus cocok dengan jangkauan visual. |
| Hurtbox | Area sasaran yang bisa terkena serangan. |
| Raycast / shapecast / overlap | Cara memeriksa garis, volume bergerak, atau area yang berisi objek; pilihan bergantung jenis senjata. |
| Hit registry / hit deduplication | Mencatat target yang sudah kena dalam satu strike agar tidak damage puluhan kali dalam beberapa frame. |
| Projectile | Serangan yang bergerak seperti bola sihir atau anak panah; cek lintasan dan collision. |
| AoE | Area of effect: serangan memengaruhi area, bukan hanya target tunggal. |
| Hit reaction | Respons animasi saat lawan terkena hit. Bisa ringan atau berat, tidak selalu memutus aksinya. |
| Hitstun / stagger | Kehilangan kemampuan bertindak sementara. Stagger sering berarti pertahanan terbuka/terhuyung. |
| Knockback / knockdown | Terdorong atau jatuh; batasi kekuatan dan arah untuk menjaga arena. |
| Super armor | Ketahanan terhadap interupsi tertentu selama aksi, bukan berarti kebal damage. |
| Invulnerability / i-frames | Rentang waktu kebal damage yang ditentukan dengan jelas; biasa dipakai pada bagian dodge. |
| Poise / posture | Poise: daya tahan terhadap interupsi. Posture: meter tekanan pertahanan menuju stance break. Tentukan jika game memakai keduanya atau hanya satu. |
| Guard break / stance break | Pertahanan gagal sehingga target terbuka; tentukan apakah akibat heavy, posture penuh atau stamina habis. |
| Damage calculation | Aturan damage berdasarkan weapon, skill, defense, buff, status dan hasil block; server menghitung hasil. |
| Damage over time (DoT) | Efek damage berkala seperti terbakar atau racun. |
| Crowd control (CC) | Efek menghambat aksi seperti slow, stun atau root; definisikan resistensi dan durasi. |

### Mobilitas dan defensif
| Keyword | Arti, penggunaan |
|---|---|
| Dodge | Menghindari serangan dengan gerakan dan (opsional) i-frames terbatas. |
| Dash | Perpindahan cepat untuk mobilitas; tidak otomatis kebal hit. |
| Block / guard | Menahan serangan, biasanya ada pengurangan damage, biaya stamina/posture atau sudut hadap. |
| Parry | Menangkis serangan dengan timing; hasil bisa membuka counter atau stagger. |
| Perfect parry | Timing lebih tepat dengan hasil lebih kuat. Harus punya jendela yang konsisten dan bukan ditentukan FPS. |
| Parryable / unblockable | Label aturan serangan. Unblockable tidak otomatis berarti unparryable; definisikan terpisah dan beri tanda jelas. |
| Riposte / counterattack | Serangan balasan saat peluang sah terbuka; riposte biasanya ada jendela khusus pasca-parry. |
| Lock-on / soft targeting | Target terkunci atau bantuan arah ringan; jangan mengarahkan secara liar saat input kamera berubah. |
| Strafe / backstep | Bergerak menyamping sambil menghadap target atau mengambil langkah mundur. |
| Stamina / mana / cooldown | Resource dan pembatas frekuensi aksi; jangan mengunci pemain tanpa jalan pulih. |

### Contoh satu tebasan
| Tahap | Contoh waktu relatif | Apa yang terjadi |
|---|---:|---|
| Wind-up | 0–0,24 s | Pose persiapan dan suara ayunan awal |
| Active | 0,24–0,36 s | Server mengecek sapuan dan hit registry |
| Recovery | 0,36–0,70 s | Senjata selesai bergerak; sebagian aksi dikunci |
| Buffer | 0,48–0,70 s | Input combo berikutnya dapat ditampung |

Angka hanya contoh, ubah setelah melihat animasi asli. Marker harus diatur setelah import; timing logika harus cocok dengan speed animasi yang digunakan. Gunakan waktu, bukan hitung frame rendering.

## Game feel: kata yang digunakan untuk meminta revisi
| Keyword | Arti, penggunaan |
|---|---|
| Hitstop | Jeda sangat singkat pada visual pukulan dan/atau reaksi untuk menonjolkan impact; jangan membekukan server atau semua pemain. |
| Impact / weight | Kesan pukulan punya tenaga, dicapai lewat pose, timing, recoil, suara dan respons musuh. |
| Anticipation / follow-through | Gerak persiapan dan kelanjutan momentum setelah tebasan. |
| Camera shake / impulse | Guncangan singkat lokal ketika aksi penting; sediakan pengaturan intensitas. |
| FOV kick / camera punch | Perubahan sudut pandang kamera singkat untuk aksen; tidak berlebihan. |
| Screen effect / flash / vignette | Efek visual layar; jangan menutup tanda serangan, sediakan reduced-flash. |
| VFX / SFX | Visual effect dan sound effect, masing-masing menyampaikan unsur/impact/radius atau hasil serangan. |
| Trail / slash arc | Jejak senjata dan bentuk tebasan; efek sesuai jangkauan, tidak menentukan hitbox sendiri. |
| Particle burst | Partikel singkat di titik kejadian; batasi jumlah/lifetime dan cleanup. |
| Audio cue | Bunyi pemberitahuan seperti parry sukses, unblockable, serangan berat. |
| Readability | Pemain mampu membaca apa yang terjadi walau banyak efek. |
| Juice | Polish respons kecil yang membuat aksi memuaskan tanpa mengganggu informasi. |
| Slow motion | Perlambatan presentasi; untuk perfect parry buat efek lokal/terkendali, jangan merusak timing server/multiplayer. |

## Skill dan ultimate
Definisikan tiap skill: input; animasi; startup/active/recovery; target; biaya; cooldown; damage/status; cancel; movement; VFX/SFX; kondisi gagal; reset. Ultimate cinematic perlu menjaga posisi, kamera yang bisa dipulihkan, timing server dan kondisi musuh mati/keluar. Jangan membuat pemain terkunci selamanya jika cutscene terganggu.

## Contoh prompt siap modifikasi
> Buat satu moveset pedang original dengan 4 light attack, 1 heavy, dash, dodge dan parry. Gunakan weapon config dan action state machine. Atur startup/active/recovery, input buffer, combo window, hitbox debug, hit registry, parryable flag, perfect parry window dalam detik, cooldown dan cancel rules eksplisit. Pisahkan damage sah di server dari VFX/SFX client. Parry sukses memicu stagger target yang valid, hitstop visual singkat, audio cue dan follow-up window. Pastikan dodge hanya punya i-frames pada bagian yang disebutkan. Jangan tambahkan seluruh weapon catalog. Laporkan tuning dan cara test.

## Jika hasil jelek, minta apa?
- Tebasan meleset visual: tampilkan hitbox/sapuan saat debug dan sejajarkan hit window dengan kontak senjata.
- Spam click merusak combo: audit buffer, state dan reset timing.
- Terasa ringan: cek hit confirm, reaksi, timing follow-through, SFX dan impact; jangan menambah damage hanya agar terasa kuat.
- Perfect parry tidak konsisten: log waktu server, window, state penyerang/pembela, latensi; uji 30 FPS dan laju frame lain.
- Efek menutupi musuh: kurangi opacity, skala, lifetime dan screen shake; utamakan telegraph.

Rujukan: [Animation events](https://create.roblox.com/docs/animation/events), [Raycasting](https://create.roblox.com/docs/workspace/raycasting), [keamanan client-server](https://create.roblox.com/docs/scripting/security/client-server-boundary).
