# 03 — Monster dan boss AI
[Kembali ke daftar isi](README.md) | [Combat](02-COMBAT-DAN-GAME-FEEL.md)

## AI bukan otomatis berarti kecerdasan buatan generatif
Monster cukup punya aturan yang menentukan tindakan berdasarkan keadaan. Contoh: pemain dekat dan boss sedang idle → pilih melee. Pemain jauh → mendekat atau ranged. Pemain kena perfect parry → boss masuk stagger jika serangannya memang dapat diparry. **Boss yang bagus bukan yang selalu menang, tetapi yang menguji kemampuan dan memberi peluang untuk belajar.**

Ada tiga bagian: sensing (melihat keadaan), decision (memilih aksi), execution (gerak, animasi, hit, recovery). Pisahkan ketiganya.

## Kosakata fondasi AI
| Keyword | Arti dan kapan digunakan |
|---|---|
| AI archetype | Pola perilaku reusable, misalnya melee aggressive, defensive duelist, ranged, charger, ambush, support. |
| Finite State Machine (FSM) | Daftar state yang berpindah dengan syarat jelas (Idle → Chase → Attack → Recovery). |
| State transition / guard | Aturan kapan boleh berganti state, misal HP 0 → Dead dari state apa pun. |
| Behavior tree | Pohon kondisi dan tindakan berurutan. Alternatif/pendamping FSM jika keputusan banyak; tidak wajib. |
| Utility AI | Memberi skor berbagai aksi berdasarkan situasi kemudian memilih aksi yang sesuai. Contoh jarak dekat meningkatkan skor melee. |
| Weighted random selection | Pemilihan acak berbobot di antara aksi yang sah; menjaga variasi tanpa membuat aksi ilegal. |
| Blackboard / context | Tempat menyimpan informasi yang dibutuhkan AI: target, jarak, aksi terakhir, fase, cooldown, waktu. |
| Perception / detection radius | Cara musuh menemukan pemain, dengan jarak dan aturan yang sesuai. |
| Line of sight (LOS) | Pemeriksaan apakah ada penghalang antara monster dan target. |
| Aggro / threat | Aturan perhatian musuh. Di co-op bisa memilih target berdasarkan jarak atau kontribusi, dengan batas agar tidak ganti tiap frame. |
| Leash / home radius | Batas pengejaran. Saat keluar batas, musuh kembali dan reset sesuai aturan. |
| Pathfinding / waypoint | Mencari jalur yang dapat dilalui dan posisi-posisi perantara. |
| Steering / separation | Koreksi gerakan agar monster tidak saling menumpuk atau menghalangi. |
| Stuck detection | Mendeteksi tidak ada kemajuan; hitung ulang jalur atau kembali ke posisi aman, jangan teleport sembarangan menyerang. |
| Attack range / preferred range | Jarak serangan atau jarak ideal monster ranged. |
| Reaction time | Waktu jeda setelah aksi pemain teramati sebelum boss bisa merespons. |
| Decision tick | Seberapa sering mengevaluasi tindakan. Jangan menghitung path atau semua keputusan tiap frame bila tidak perlu. |
| Sleep / activation radius | AI jauh dapat dihentikan atau diperbarui lebih jarang sesuai aturan spawn dan area. |
| Spawn / reset / despawn | Siklus monster muncul, dikembalikan ke kondisi awal, lalu dihapus. |

## Contoh state machine yang kamu bisa jelaskan
```mermaid
flowchart TD
    A[Idle / Patrol] -->|Pemain terdeteksi| B[Chase / Position]
    B -->|Aksi legal dipilih| C[Wind-up]
    C --> D[Active Attack]
    D --> E[Recovery]
    E -->|Target masih valid| B
    C -->|Interupsi sah| F[Stagger]
    D -->|Perfect parry sah| F
    F --> B
    B -->|Target hilang atau leash| G[Return / Reset]
    G --> A
    E -->|Batas fase| H[Phase Transition]
    H --> B
```
Death/default cleanup juga dapat mengakhiri state apa pun. Diagram ini penyederhanaan; fase dan interupsi harus punya aturan prioritas yang eksplisit. Jangan membiarkan transisi saling memicu terus-menerus.

## Boss: kosa kata desain pertarungan
| Keyword | Arti dan penggunaan |
|---|---|
| Attack pattern | Pola serangan yang dipelajari pemain, dengan variasi terkontrol. |
| Moveset / move pool | Daftar semua kemampuan boss; pool dibatasi berdasarkan fase, jarak, cooldown, state. |
| Branching combo | Rangkaian serangan dengan kelanjutan berbeda sesuai kondisi. |
| Combo finisher | Serangan akhir dalam rantai, umumnya memiliki recovery jelas. |
| Action priority | Prioritas keputusan: misalnya death/reset lebih dulu, lalu stagger sah, phase transition aman, kemudian aksi biasa. |
| Action budget | Pembatas jumlah/frekuensi aksi agresif agar ada ritme dan ruang pemain bernapas. |
| Anti-repeat / repeat penalty | Mengurangi bobot aksi yang baru dipakai; tidak membuat boss tidak terprediksi sama sekali. |
| Reactive AI | Bereaksi dari state/aksi yang sudah teramati, bukan membaca input sebelum terjadi. |
| Defensive behavior | Block, parry, sidestep, retreat; hanya saat state, jarak, sudut dan cooldown mengizinkan. |
| Counter window | Jangka waktu untuk balas serangan setelah pertahanan sukses. |
| Feint / delayed attack | Pura-pura menyerang atau menunda hit; tetap memiliki petunjuk animasi yang bisa dipelajari. |
| Limited tracking | Boss boleh menyesuaikan arah selama persiapan terbatas, berhenti mengikuti setelah titik komitmen. |
| Telegraph / attack tell | Petunjuk pose, efek, audio atau arena sebelum serangan; beda jenis hit sebaiknya terbaca jelas. |
| Punish window | Celah yang cukup untuk pemain menyerang boss setelah dash keluar hitbox/parry atau boss meleset. |
| Attack commitment | Boss tidak boleh langsung membatalkan active/recovery demi parry, kecuali aturan khusus yang jelas. |
| Stagger resistance / super armor | Beberapa aksi tahan interupsi; tetap bisa terkena damage, kecuali aturan lain. |
| Posture break | Saat ambang tekanan pertahanan tercapai, boss terbuka. Atur cara posture naik, pulih, dan hasil break. |
| Phase transition | Perubahan fase melalui HP/syarat yang jelas, sekali saja; aman dari double trigger. |
| Enrage / soft enrage | Perubahan agresivitas (mis. HP rendah atau arena makin aktif), tidak selalu insta-kill. |
| Arena hazard | Ancaman dari lingkungan arena, seperti retakan yang menyala sebelum meledak. |
| Add / summon | Monster tambahan. Tetapkan batas, lifetime, dan apakah hilang saat boss mati. |
| Safe zone / safe pocket | Ruang yang tidak terkena serangan area tertentu; tidak sama dengan kategori kota SAFE. |
| Arena boundary | Batas pertarungan, mencegah target kabur/kejatuhan tanpa mengunci pemain dalam bug. |
| Encounter reset / checkpoint | Aturan reset arena ketika party gagal, termasuk HP, summons dan checkpoint. |
| Difficulty tuning | Pengaturan tekanan melalui timing, jarak, recovery, variasi dan resource, bukan HP besar saja. |

## Studi contoh: boss duelist original (angka latihan, bukan redesign Avarn)
Bayangkan boss membawa pedang panjang. Phase 1 menguji timing; phase 2 menambah teknik magic. Pertarungan tetap punya celah.
1. **Idle/position:** boss memilih jurus ketika berada dalam jangkauan; tidak memukul dari jauh.
2. **Wind-up:** bahu dan pedang ditarik 0,50 s. Boss boleh menghadap target saat persiapan, lalu berhenti tracking sebelum hit.
3. **Hit:** tebasan 0,18 s. Jika terkena perfect parry yang sah, sisa combo batal, boss stagger contoh 1,20 s.
4. **Branch:** jika serangan meleset akibat dash mundur, dan dash follow-up legal serta belum terulang, AI dapat memakai gap-closing slash. Jika block, serangan berat lanjutan mungkin dipilih. Setelah combo maksimal 3, boss recovery contoh 1,00 s.
5. **Defensive decision:** boss dapat memilih block/parry saat posisi netral. Contoh reaction delay 0,35 s, parry window 0,18 s, cooldown 5 s, skor aksi tergantung jarak dan cooldown. Jangan menjamin selalu sukses; serangan pemain bisa kena saat boss lambat, off-angle atau sedang recovery. Tidak parry di active/recovery biasa. Jangan memperpanjang window diam-diam.
6. **Phase:** saat HP di bawah 50%, catat permintaan fase baru, masuk pada titik aman, jalankan transisi sekali, tambah jurus. Bersihkan hitbox lama, jangan membunuh pemain tanpa kesempatan membaca transisi.

### Contoh keputusan Utility AI (bukan ML)
| Kandidat | Syarat sah | Skor contoh |
|---|---|---:|
| Tebas | Target dekat, tidak cooldown | 50 |
| Dash slash | Target jauh, jalur layak, belum spam | 60 |
| Parry | Netral, ada serangan yang sudah teramati, hadap benar, reaction delay terpenuhi | 45 |
| Mundur | Terlalu dekat, sedang mengatur posisi | 35 |
| Recovery | Combo maksimum tercapai | wajib, tidak diundi |

Saring semua aksi ilegal **sebelum** memberi skor. Pilih kandidat secara deterministik atau acak berbobot, dengan log alasan. Jangan membiarkan skor tinggi mengalahkan aturan recovery/phase/death.

### Ciri boss yang fair
- Sinyal benar: serangan yang tidak bisa diparry diberi cue yang berbeda.
- Batas keputusan: tidak membaca tombol pemain sebelum tindakan muncul; tidak bereaksi sempurna setiap saat.
- Recovery nyata: pemain bisa menghukum heavy yang meleset, jangan langsung parry otomatis.
- Tidak infinite combo; stamina, cooldown atau budget menghentikan tekanan.
- Serangan sesuai visual; arah tidak mendadak berputar 180 derajat setelah commitment.
- Boss tidak harus memakai semua kemampuan; setiap boss dapat punya sifat berbeda.
- Co-op: target berganti sesuai aturan tanpa serangan mendadak tanpa cue; jelas siapa terkena serangan area.
- Reset jika tidak ada pemain valid; cleanup summon, projectile, telegraph dan koneksi.

## Contoh prompt khusus boss
> Buat satu boss duelist untuk arena test, bukan boss final Avarn dulu. Gunakan FSM untuk validasi state dan utility scoring untuk memilih aksi legal. Sediakan moveset original melee + gap closer + heavy + parry/counter dan combo bercabang maksimum 3. Boss memiliki reaction delay terhadap aksi pemain yang sudah teramati, parry window, cooldown, limited tracking, attack commitment dan punish window setelah combo. Perfect parry pemain membatalkan combo yang dapat diparry dan masuk stagger. Boss tidak parry saat active atau recovery normal. Buat fase kedua setelah ambang HP, transisi sekali, telegraph jelas, reset saat party mati. Pisahkan config dari AI. Debug panel harus memperlihatkan state, target, move ID, alasan keputusan, cooldown, hitbox, posture dan fase. Uji kasus spam attack/dash/parry, target hilang, phase trigger, mati/respawn dan latensi. Pakai angka placeholder yang mudah dituning dan laporkan batasnya.

## Kalau hanya mau memperbaiki satu perilaku
| Gejala | Instruksi yang lebih tepat |
|---|---|
| Boss selalu parry | Audit legal-state gating, reaction time, facing check, cooldown dan parry success; pastikan recovery dapat dipunish. |
| Boss selalu mengejar | Tambah preferred range, movement-to-attack transition, stuck detection; jangan pathfind setiap frame. |
| Boss mengulang jurus | Tambah repeat penalty, weighted selection, move cooldown, validasi jarak. |
| Combo tidak ada celah | Batasi chain length, action budget, wajib recovery, jangan allow cancel ke defense. |
| Boss terjebak fase baru | Log phase flag dan transition lock; jalankan phase sekali di titik aman, bersihkan hitbox/timer lama. |
| Monster bertumpuk | Atur separation, collision groups dan attack turn/slot untuk kelompok. |

Rujukan: [Roblox pathfinding](https://create.roblox.com/docs/characters/pathfinding), [Animation events](https://create.roblox.com/docs/animation/events). Boss design lebih matang melalui playtest, bukan hanya kompleksitas AI.
