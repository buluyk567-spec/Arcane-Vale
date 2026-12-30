# 05 — Blender, animasi dan visual game
[Kembali ke daftar isi](README.md)

## Alur kerja yang perlu dipahami
Konsep visual → model 3D → UV/material → rig → animasi → export dan import test → atur marker/asset ID di Roblox → integrasi dengan movement, combat dan VFX → playtest. Codex dapat membantu membuat script, automation atau mengarahkan alat yang tersedia; kemampuan memanipulasi Blender/Studio bergantung pada akses yang memang terpasang. Jangan anggap sudah ada koneksi MCP atau akses ke proyek Blender hanya karena menyebutkannya dalam prompt.

## Model
| Keyword | Arti dan kegunaan |
|---|---|
| Mesh / geometry | Bentuk 3D yang dibangun dari vertex, edge, face. |
| Topology | Susunan sambungan mesh; penting agar sendi bisa menekuk tanpa rusak. |
| Low-poly / optimized mesh | Model ringan dengan detail yang efektif; bukan berarti bentuk kasar. |
| Silhouette | Bentuk luar yang mudah dikenali dari jauh. Monster melee/ranged dan boss sebaiknya berbeda siluet. |
| UV unwrap | Membuka permukaan model ke bidang 2D untuk texture. |
| Texture / texture atlas | Gambar permukaan / penggabungan beberapa area texture untuk efisiensi. |
| Material | Cara permukaan merespons cahaya: warna, kasar, metalik dan sebagainya. |
| PBR | Pendekatan material fisik (base color, roughness, metallic, normal). Periksa dukungan dan import Roblox. |
| Normal map | Memberi ilusi detail permukaan tanpa seluruh detail menjadi geometri. |
| Emissive / glow | Kesan permukaan bercahaya; tentukan implementasi di Roblox lewat material/lighting/efek yang tersedia, tidak otomatis semua shader Blender berpindah. |
| Pivot / origin | Titik referensi rotasi dan posisi; penting untuk senjata, pintu, mount. |
| Scale / axis / apply transforms | Menjaga ukuran, arah depan dan rotasi aset konsisten sebelum export. |
| Collision mesh / proxy | Bentuk collider sederhana bagi model kompleks. |
| R15 / custom rig | R15 adalah rig karakter Roblox 15 bagian; custom rig bisa memakai struktur khusus. Tentukan sejak awal untuk kompatibilitas animasi. |

## Rigging
| Keyword | Arti |
|---|---|
| Armature / skeleton | Kerangka tulang penggerak model. |
| Bone / joint | Sendi atau bagian kerangka yang bergerak. |
| Rigging | Membuat sistem tulang dan kontrol. |
| Skinning | Menghubungkan mesh ke kerangka agar mengikuti gerak. |
| Weight painting | Menentukan seberapa besar pengaruh tulang terhadap vertex; buruknya weight bisa membuat siku atau bahu penyok. |
| FK (forward kinematics) | Memutar tulang berurutan, misalnya bahu → siku → tangan. |
| IK (inverse kinematics) | Menentukan target tangan/kaki, lalu rantai tulang mengikuti. Berguna untuk foot contact atau genggam senjata; kontrol Blender biasanya perlu dibake. |
| Retargeting | Menyesuaikan gerak animasi ke rig yang berbeda; perlu bone mapping dan pose awal. |
| Attachment / socket | Titik tempat senjata, efek, rider atau aksesori menempel. |
| Grip / orientation | Posisi dan sudut senjata di tangan. Tetapkan skala dan arah supaya tidak mengambang. |
| Deformation test | Uji tekuk siku, lutut, bahu dan pose ekstrem sebelum produksi banyak animasi. |

## Animasi
| Keyword | Arti dan penggunaan |
|---|---|
| Keyframe | Pose/nilai pada titik waktu tertentu. |
| Timeline / FPS | Waktu animasi dan frekuensi sampel. FPS animasi tidak sama dengan FPS game. |
| Interpolation / easing | Perubahan antarkeyframe, termasuk percepatan dan perlambatan. |
| Pose-to-pose | Membuat pose kunci dulu: persiapan, kontak, follow-through, recovery. |
| Anticipation | Gerakan awal yang memberi tanda dan membangun tenaga. |
| Follow-through / secondary motion | Kelanjutan gerak dan reaksi bagian tambahan seperti kain/rambut. |
| Locomotion | Animasi gerak sehari-hari (idle, walk, run, sprint, strafe, jump, landing). |
| Animation blending / fade | Transisi antartrack supaya gerakan tidak tiba-tiba kaku. |
| Animation priority | Prioritas track di Roblox, misalnya action menimpa idle pada sendi yang dianimasikan. |
| Animation marker | Penanda audio/hit/footstep pada timeline Roblox. |
| In-place animation | Animasi kaki/tubuh bergerak di tempat; controller menggerakkan root. Cocok untuk baseline locomotion dan combat terkontrol. |
| Root motion | Perpindahan root berasal dari gerak animasi. Perlu sistem yang menginterpretasikan/menyinkronkan perpindahan; jangan berharap otomatis identik setelah export. |
| Foot sliding | Kaki seperti meluncur karena stride/speed animasi tidak cocok dengan gerakan karakter. |
| Stride length | Panjang langkah. Cocokkan dengan kecepatan kontrol dan skala rig. |
| Loop / seamless loop | Gerak berulang yang awal/akhirnya menyatu. |
| Bake animation | Menyimpan hasil akhir gerakan menjadi keyframe yang bisa dibawa keluar dari Blender, bukan hanya kontrol/constraint yang mungkin tidak ikut. |
| Export FBX / glTF | Format pertukaran aset. Periksa format/model/rig dan workflow import Roblox yang didukung; uji satu aset terlebih dahulu. |
| Animation ID / Animator | Aset animasi yang telah diunggah dengan izin benar dan pemutar track yang digunakan karakter Roblox. |

Contoh perintah revisi: “Animasi sword heavy kurang berbobot. Perpanjang anticipation sedikit, buat pose kontak dengan perpindahan berat badan dan follow-through jelas. Sesuaikan pivot/grip, jangan merusak kaki. Tampilkan side/front preview dan durasi masing-masing bagian; cocokkan marker damage setelah import.” Tidak perlu memasukkan koreografi game yang sudah ada secara identik.

## Visual lingkungan / VFX
| Keyword | Arti |
|---|---|
| Lighting / ambient | Cahaya utama dan cahaya lingkungan. Prioritaskan jalur, siluet musuh dan objek interactable. |
| Color grading | Menyetel warna/kontras global agar biome memiliki suasana. |
| Atmosphere / fog | Kedalaman dan kabut; jangan menyembunyikan area bahaya tanpa alasan. |
| Bloom | Efek cahaya menyebar di area terang; berlebihan mengganggu keterbacaan. |
| Depth of field | Blur fokus dekat/jauh, lebih cocok untuk cinematic singkat daripada pertarungan terus menerus. |
| ParticleEmitter / Trail / Beam | Komponen Roblox untuk partikel, jejak dan garis/energi. |
| Burst / lifetime / rate | Ledakan sekali, lama efek hidup, jumlah emisi per waktu. |
| Attachment-based VFX | Efek ditempel pada titik senjata/monster/dunia dengan orientasi yang jelas. |
| Local-space / world-space | Efek ikut objek atau tetap berada di dunia. |
| Impact decal / ground marker | Tanda visual pada area hit/impact; pisahkan dari hitbox dan bersihkan setelah selesai. |
| Effect budget | Batas efek serentak setelah profiling agar pertarungan ramai tidak berat. |
| Sound cue / spatial audio | Bunyi informasi dan audio berlokasi; atur volume, jarak dan variasi. |

## Pipeline produksi satu senjata
1. Tentukan identitas senjata, bentuk, ukuran, grip, target rig.
2. Buat model original, material seperlunya, pivot/snapping ke tangan benar.
3. Buat idle/hold, walk, run, 4 light, heavy, dodge/guard yang diperlukan; skill menyusul setelah fondasi.
4. Uji deformation, eksport satu animasi/rig, cek skala dan orientasi Roblox Studio.
5. Setelah import, pastikan permission animation dan playback benar; atur marker, timing logika, hitbox debug.
6. Buat trail, audio dan reaksi setelah kontak benar; jangan menutup bug dengan efek.

## Referensi video untuk Codex
Tulis timestamp dan hal yang dipelajari: “0:02–0:03 ada anticipation kuat dan jeda kontak pendek; buat gerak original dengan timing serupa secara umum, bukan menyalin pose, karakter atau aset persis.” Jelaskan kamera, arah, target rig dan apa yang harus diubah. Bila Codex tidak dapat membaca video, berikan deskripsi atau frame yang memang tersedia. Mintalah preview dan revisi berdasarkan bukti, bukan hanya klaim sudah mirip.

Rujukan: [Blender Manual](https://docs.blender.org/manual/en/latest/), [Roblox 3D art](https://create.roblox.com/docs/art), [Animation events](https://create.roblox.com/docs/animation/events).
