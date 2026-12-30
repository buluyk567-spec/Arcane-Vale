# Grimoire / Tome — one magic weapon, many spells
[Kembali](README.md) | [Katalog](WEAPON_CATALOG.md)

Grimoire adalah satu-satunya senjata magic. Secara visual satu buku terbuka melayang di tangan kiri, halaman bergerak, tangan kanan membuat glyph. Model dan pose tidak berubah antar elemen. Neutral spell tanpa rune tetap berfungsi, tanpa elemen khusus. Jika Fire dipasang, glyph bolt, trail dan seal menggunakan aura/trail Fire, serta Burn melalui RuneResolver setelah direct hit. Ice menampilkan glyph es dan Freeze; Holy glyph putih-emas; cast timing, projectile speed, hitboxes dan movement tetap. Tidak perlu membuat Staff atau grimoire untuk tiap elemen.

## Referensi
- [Guild Wars 2 — Tome](https://wiki.guildwars2.com/wiki/Tome): beberapa tipe spell dengan resource pages bersama, mendorong pemain memilih prioritas. Arcane Vale menggunakan **satu** grimoire, satu Focus pool, bukan beberapa tome/halaman/skill copy.
- [Final Fantasy XIV — Summoner job guide](https://na.finalfantasyxiv.com/jobguide/summoner/): contoh caster dengan cast/recast dan resource, trade-off damage/jarak; bukan mengambil spell/rotasi tertentu.
- [The Elder Scrolls Online — Arcanist](https://www.elderscrollsonline.com/en-us/classes): buku/rune magic dengan variasi offense/defense/restorative, inspirasi fleksibilitas, tidak menyalin desain visual atau kemampuan.
 
## Baseline combat
Light: short glyph bolt (0.65P), wide glyph flick (0.70P), concentrated bolt (1.15P), 2.6s chain. Heavy Focused Inscription (1.35P), charge, interruption risk. Dodge global; tidak punya physical parry atau shield stability. Cast lock: movement terbatas saat startup, dodge cancel jika state legal, interruption membatalkan cast; refund Focus hanya bila belum commit, cooldown mulai commit. Basic free resource and reliable; no melee compulsory puzzle. Grimoire attack range 22 studs (skills target 22 max except short move), line-of-sight/collision and telegraph.

## Spell library & loadout
P0/P1 default **Ink Lance + Seal Burst + Script Ward**; satu universal ultimate Atlas Unfolded. Later five optional spells unlock through ordinary training/story when core stable. At SAFE workbench choose 3 from library, plus fixed ultimate. One offensive spell minimum (direct hit), default always available; no mid-combat spell swapping, scroll wheel access to 8 active spells or additional rune sockets. Unlocks are breadth, not weapon tier. Every build still has basic/heavy and dodge.

| Spell | Role | Behavior | Focus | CD | Cast / recovery | Direct coefficient |
|---|---|---|---:|---:|---|---:|
| Ink Lance | damage | long single bolt at line-of-sight target | 20 | 5s | 0.45/0.6s | 1.55P |
| Seal Burst | area | ground sigil, detonation visible, max 4 targets | 30 | 9s | 0.7/0.7s | 1.25P |
| Script Ward | defense | barrier 12% maxHP for 2.5s; replaces, cannot stack | 25 | 14s | 0.35/0.45s | 0P |
| Quill Fan | crowd | cone glyphs max 3 targets, one hit each | 25 | 7s | 0.5/0.65s | 1.15P |
| Binding Script | control | short tether marker slows commons 20% 2s; boss no slow, recovery posture 3% | 30 | 12s | 0.6/0.7s | 0.8P |
| Margin Wave | space | short forward crescent, knockback commons within collision; boss no push | 25 | 10s | 0.55/0.6s | 1.2P |
| Page Step | mobility | 4-stud grounded sidestep at legal destination; no i-frames or passing walls | 20 | 10s | 0.25/0.45s | 0P |
| Mending Verse | sustain | restore own 7% maxHP over 3s; shares healing category, interrupted if cast fails | 35 | 20s | 0.8/0.6s | 0P |

Focus 100; regenerate 10/s after 1.2s without paid cast (not while active cast); basic attacks use zero Focus, heavy uses normal stamina if implemented; paid skills share same Focus pool rather than stacking per spell. No infinite chain spam. Maximum two active temporary markers, 6s lifetime; server validates ground/LOS/max radius and cleanup when owner moves map. Ward does not stack with another ward/barrier, Mending Verse shares 25s healing-category cooldown with healing consumable, no own heal trigger; max resource/HP after valid clamp; speed/cast cooldown unaffected by rune. Ult gauge earned from validated combat with equal target per-family charge duration; ultimate fixed, no rune proc. Spell library not active all at once; slot opportunity cost means melee stays competitive. Damage/control/ward choices trade single-target output, startup, recovery and resource. Tune actual after matching mixed rotation damage, posture, safety and uptime; no assumption mage stronger merely due to flexibility.

## Production
Create shared cast animation variants (short, wide, charge, ward, ground cast), data-driven projectile/area/ward modules; use 3 slots same UI as other weapons. Later reuse exact rig and cast categories for additional spells; no 24 × 8 bespoke animations. Client rune visual adapter for glyph book anchor, projectile origin and target proc. Rune only affects VFX and common proc resolver; logic of base spell independent. P0 neutral only, first active rune Fire after base combat validated. Do not implement 8 spells before 3 default and one boss feel good.
