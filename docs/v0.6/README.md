# Arcane Vale v0.6 — One Weapon, Many Runes
**Revisi desain pemilik, 30 Desember 2026.** Ini menggantikan katalog weapon/rune dan progression v0.5. Belum implementasi Roblox atau playtest.

## Keputusan utama
- **13 senjata dasar, tanpa rarity, tanpa level/tier item, satu model dasar dan satu moveset per keluarga.** Semua base power P=100 (unit tuning; bukan angka final). Katana menggantikan Longblade yang overlapping; Sword tanpa shield ditambah, Sword & Shield tetap keluarga sendiri; Staff dihapus. Grimoire/Tome satu-satunya senjata magic. **Fist (Waywind Gloves) menggantikan Gauntlets**, serta Revolver (Copper Meridian) ditambahkan sebagai ranged fisik jarak menengah.
- **24 rune, masing-masing satu afinitas dan satu rarity tetap:** 8 Rare, 6 Epic, 6 Legendary, 4 Mythic. Tidak ada Fire Rare/Epic/Legendary/Mythic terpisah, rune upgrade ladder, fusion, maupun tier senjata. Rarity rune menunjukkan kelangkaan, unlock, motif VFX dan efek khas, bukan multiplier damage.
- Setiap weapon punya satu Element Socket yang bisa diisi semua rune. Mesh, grip, hitbox, moveset, timing dan skill tidak diganti oleh rune. Rune memberi aura/trail/proc, efek mekanis dan keputusan build. 13 × 24 = 312 kombinasi ber-rune yang dihasilkan dari data, plus 13 neutral. **Bukan 312 model, animasi, atau item terpisah.**
- 12 sayap, 45 armor, 16 aksesori, 18 consumable tetap. 61 material aktif; bekas 12 essence ladder dikeluarkan dari katalog aktif, tidak diperlukan. 189 total item ID aktif. Rarity selain weapon/rune tidak berubah.
- Misi dan boss v0.3/v0.4 tetap; nama blueprint hadiah sebelumnya tetap, tetapi tidak lagi membuat weapon bertier (lihat integrasi).
- P0/P1: Sword tanpa shield + Grimoire, W01 M01–04, E101–103, D01 B01. Fire dan Water first rune prototype setelah combat dasar. Sisanya roadmap. Ini mengganti Staff/SS baseline lama agar scope tetap dua, bukan memperbesar pekerjaan.

## Dokumen
| Dokumen | Isi |
|---|---|
| [Weapon Catalog](WEAPON_CATALOG.md) | 13 gaya bertarung, moveset, skill, kelemahan dan target balance |
| [Rune System](RUNE_SYSTEM.md) | 24 rune fixed rarity dan mekanik, source, cooldown, VFX |
| [Grimoire](GRIMOIRE.md) | Satu senjata magic, spell library modular, shared resource, batas loadout |
| [Modular Integration](MODULAR_INTEGRATION.md) | Cara kerja modul dan testing supaya tidak perlu rework setiap kombinasi |
| [Rune reuse audit untuk Indra](../builder-handbook/08-RUNE-REUSE-DAN-AUDIT.md) | Cara memastikan Codex memakai satu sumber logic dan VFX, dengan uji perubahan satu kali. |
| [Data](data/README.md) | JSON canonical baru, ID migration dan referensi |
| [Wings & Flight v0.5](../v0.5/WINGS_AND_FLIGHT.md) | Aturan flight yang tidak berubah (weapon lama di dokumen v0.5 tidak berlaku) |
| [Perlengkapan lain v0.5](../v0.5/EQUIPMENT_AND_LOOT.md) | Armor, aksesori, consumable; bagian weapon/rune/essence lama superseded |
| [Combat v0.3](../v0.3/README.md) & [Narrative v0.4](../v0.4/README.md) | Canon world, boss, story. |

Semua desain baru original; referensi game adalah prinsip, bukan asset/animasi/moveset yang disalin.
