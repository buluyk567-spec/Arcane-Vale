# 07 — Cara mengarahkan Codex, testing dan debugging
[Kembali ke daftar isi](README.md)

Kamu tidak perlu menghafal semua istilah. Yang penting bisa menyampaikan tujuan, kondisi aturan, apa yang boleh/tidak boleh dilakukan, dan cara mengetahui fitur sudah berhasil. Codex bisa menulis banyak kode, tetapi kamu tetap pengarah desain dan penguji kualitas.

## Template prompt master (salin dan isi)
```text
Tujuan fitur:
Pengalaman pemain yang kuinginkan:
Rujukan desain di repo + ID:
Reference video/visual (apa yang dipelajari, timestamp):
Scope pekerjaan sekarang:
Jenis aksi / state / aturan:
Input dan kapan diperbolehkan:
Timing / range / cooldown / biaya (contoh, dapat dituning):
Batasan dan cara menangani kondisi gagal:
Interaksi dengan sistem lain:
Aset/rig/animasi yang sudah tersedia:
Kriteria sukses yang bisa diuji:
Hal yang tidak boleh diubah:
Laporan yang harus diberikan:

Baca struktur proyek dulu. Jelaskan pendekatan dan risiko singkat.
Gunakan modul yang sudah ada, config reusable, dan jangan hardcode
konten yang dapat menjadi data. Simpan perubahan dalam commit terpisah.
Jangan mengaku sudah menguji di Studio bila belum benar-benar dijalankan.
```

**Contoh:** bukan “buat boss yang pintar”. Tulis “boss dapat memilih melee/gap closer/defense melalui state legal, reaction delay, recovery wajib, maksimum 3 combo. Player perfect parry menghentikan jurus parryable dan membuka punish window. Sertakan debug state, reason, cooldown dan hitbox. Uji terlebih dahulu di satu arena.”

## Cara memberi arahan menurut tahap
| Tahap | Contoh prompt |
|---|---|
| Perencanaan | “Jelaskan secara sederhana alur fitur, dependensi, risiko, sistem yang sudah tersedia dan kriteria sukses. Jangan implementasi dulu.” |
| Implementasi kecil | “Bangun hanya P0 pada test place; gunakan dummy rig jika perlu. Sediakan config dan debug. Jangan mengubah desain lain.” |
| Visual | “Perbaiki silhouette dan pose kontak; rapikan grip dan timing. Buat preview before/after dari sudut sama. Tidak mengubah damage.” |
| Tuning | “Ubah reaction delay dan recovery boss melalui config, pertahankan algoritma. Laporkan angka lama dan baru, uji dampak ke punish window.” |
| Bug fix | “Reproduksi bug ini, cari root cause, perbaiki minimal, tambahkan test, uji regression. Jangan rewrite total.” |
| Review | “Periksa keamanan, lifecycle cleanup, state transition dan performa. Pisahkan temuan nyata dari kemungkinan. Jangan langsung mengubah semuanya.” |
| Integrasi | “Hubungkan sistem yang sudah lolos test menggunakan interface. Jelaskan perubahan data/asset ID, uji skenario gabungan.” |

## Cara memberi feedback dengan istilah tepat
| Kamu merasakan | Keyword / yang perlu diminta |
|---|---|
| “Pedangnya lemas, tidak berasa” | anticipation, impact, hitstop visual, hit reaction, audio cue, follow-through |
| “Pedang kena tetapi damage telat” | active window, animation marker, hitbox, latency/server validation |
| “Pemain terlalu kaku setelah menyerang” | recovery, cancel window, animation blend, input buffer |
| “Boss ngikutin arah dodge terus” | limited tracking, commitment point, hitbox debug |
| “Boss susah karena terlalu tebal” | damage/HP curve, posture, punish window, move variety |
| “Boss curang, langsung parry tiap klik” | observable action, reaction delay, valid states, cooldown, facing check |
| “Monster nyangkut” | navigation/waypoint, path blocked, separation, stuck detection |
| “Gerakan karakter seperti meluncur” | foot sliding, stride/speed, in-place, blend |
| “Kota terlalu kosong” | landmark, POI, visual hierarchy, set dressing, encounter density |
| “Map rame tetapi FPS jatuh” | profiler, active NPC count, streaming, render/effect budget, cleanup |
| “Pemain tidak tahu kenapa harus melawan boss” | environmental clue, boss intro, dialogue node, journal/recap |
| “Misi bisa diambil dua kali” | quest state, idempotency, server validation |

## Testing dan debugging
| Keyword | Arti |
|---|---|
| Acceptance criteria | Daftar hasil yang harus terbukti supaya tugas dianggap selesai. |
| Smoke test | Pengujian cepat bahwa alur utama masih berjalan. |
| Unit test | Menguji satu aturan/fungsi kecil, seperti damage calculation. |
| Integration test | Menguji beberapa sistem bersama, misalnya parry → stagger → reward quest. |
| Playtest | Memainkan game untuk merasakan kontrol, tantangan, cerita dan suasana. |
| Regression test | Menguji fitur lama setelah perubahan agar tidak rusak. |
| Edge case | Kondisi khusus: mati saat cutscene, target keluar saat attack, spam tombol. |
| Reproduction steps / repro | Langkah berurutan yang membuat bug muncul. |
| Expected vs actual | Yang seharusnya terjadi dibanding hasil nyata. |
| Log / stack trace | Catatan kejadian dan lokasi error; bukan bukti seluruh fitur berhasil. |
| Debug overlay | Tampilan state, hitbox, cooldown, target, path, FPS atau informasi penting pada test place. |
| Root cause | Penyebab utama bug, bukan sekadar gejalanya. |
| Profiling | Mengukur waktu kerja script, render/physics dan penggunaan resource; tidak menebak dari jumlah part saja. |
| FPS / frame time | Laju frame dan durasi per frame. 30 FPS sekitar 33,3 ms/frame; 60 FPS sekitar 16,7 ms/frame. |
| Memory leak | Objek/koneksi terus menumpuk ketika seharusnya dibersihkan. |
| Stress test | Menguji banyak NPC/efek/pemain pada kondisi terencana. |
| Network simulation | Menguji keadaan data terlambat atau jaringan lambat; penting untuk parry dan co-op. |
| Performance budget | Target waktu frame, memori dan jumlah objek aktif sesuai perangkat dan sesi yang diukur. |

## Form catatan bug
```text
Build/commit:
Place / lokasi:
Perangkat, FPS, mode solo/co-op, kondisi jaringan:
Langkah 1:
Langkah 2:
Expected:
Actual:
Frekuensi:
Bukti (video/screenshot/log):
Apakah sebelumnya berhasil:
Batas perbaikan (jangan mengubah ...):
Syarat lulus ulang:
```
Contoh: “Saat B01 recovery setelah combo, aku tekan heavy. Boss terlihat menangkis tanpa wind-up. Terjadi 4 dari 5 kali. Expected: recovery melarang parry sampai 1 s. Actual: defense dipilih segera. Cek legal-state filter dan log transisi; jangan menurunkan HP untuk menyelesaikan masalah.”

## Matrix uji awal
| Kasus | Hasil yang diharapkan |
|---|---|
| Basic attack hit dan miss | Damage hanya saat hit sah; efek impact tidak muncul saat miss. |
| Spam combo/dash/parry | Tidak bypass stamina/cooldown/state; input buffer tidak mengunci. |
| Perfect parry | Timing sah memicu hasil tepat, boss stagger hanya jika jurus parryable. |
| Boss recovery | Player dapat menyerang balik; boss tidak menangkis ilegal. |
| Boss phase change | Satu transisi, tidak ada hitbox atau timer fase lama tertinggal. |
| Monster kehilangan target | Kembali/reset atau cari target valid, bukan menyerang posisi lama tanpa aturan. |
| Kematian / respawn | State, kamera, FX, hitbox, controls dan target reset aman. |
| Co-op dua pemain | Damage/reward konsisten; tidak terjadi double claim. |
| Mount / kapal (jika diuji) | Naik, turun, gagal, reset dan boarding tidak softlock. |
| Cutscene skip | Kontrol pulih; objective/journal sah. |
| Quest/event opsional ditolak | Misi utama tetap bisa dilanjutkan. |
| Save/load dengan data uji | Progress terjaga; kegagalan API tidak menyebabkan overwrite data yang valid. |
| FPS target | Ukur frame time, memory dan aktivitas AI/FX pada arena ramai; laporkan perangkat/detail. |

## Urutan yang paling efisien untuk Arcane Vale
1. P0 test arena: gunakan rig/debug yang sederhana, 1 senjata dulu. Uji dasar movement, input, hit, parry, state dan reaction. Tambah senjata kedua setelah fondasi stabil.
2. P0 combat vs dummy/monster: satu AI melee dan satu prototype boss untuk membuktikan combo, respons, recovery, phase. Bukan implementasi semua boss.
3. P1 W01: Luminara, 2 senjata, tiga enemy E101–103, D01 B01, main quest M01–M04, save dan satu loop reward. Gunakan scope desain resmi.
4. Sisipkan story delivery  dan optional RE01/RE02 setelah vertical slice stabil. Uji journal, clue dan cutscene.
5. Setelah lolos review baru ekspansi region, archetype, boss, mount dan transportasi. Daftar fitur handbook bukan backlog wajib.

## Definition of done milik owner
- Fitur bisa dijalankan dan dites di tempat yang disebutkan.
- Perilaku sesuai brief, ada contoh config dan cara tuning tanpa edit logika utama.
- Ada hasil test nyata dan daftar yang belum dapat diuji; jika akses Studio tidak tersedia, langkah reproducible disiapkan.
- Tidak merusak desain mekanik dan cerita atau fitur lama.
- Perubahan tercatat di Git; jangan menggabungkan eksperimen besar tanpa review.
- Frame rate dan kualitas dievaluasi langsung; jangan menyamakan “script selesai” dengan “game feel selesai”.

## Troubleshooting Roblox
Gunakan Output, debugger, Performance Stats dan MicroProfiler untuk menemukan tugas yang berat (script, animasi, render, physics). Uji local server dengan beberapa client jika co-op tersedia, dan published test untuk alur teleport/DataStore dalam lingkungan yang aman. Ingat: hasil di perangkat pembuat belum otomatis sama dengan perangkat pemain.

Rujukan: [MicroProfiler](https://create.roblox.com/docs/performance-optimization/microprofiler), [Roblox testing modes](https://create.roblox.com/docs/studio/testing-modes), [Creator Hub](https://create.roblox.com/docs).
