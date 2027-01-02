# Equipment & Rune — One Weapon, Many Runes

[Beranda](../../README.md) · [Data item](../../data/items/README.md)

**13 base weapons tanpa rarity/tier/level item.** Sword, Sword & Shield, Greatsword, Dual Daggers, Katana, Spear, Warhammer, Fist, Chain Blade, War Scythe, Bow, Revolver, Grimoire. Tidak ada Staff; Grimoire satu-satunya magic weapon. Semua P=100 sebagai acuan tuning. Fist memakai glove ringan, pukulan dan tendangan.

**24 afinitas rune, 4 rarity tetap** (8 Rare, 6 Epic, 6 Legendary, 4 Mythic). Satu model/moveset per weapon dan satu socket; RuneResolver dan VFX template reusable. Efek/visual berbeda per afinitas, bukan mesh baru per kombinasi; 312 ber-rune + 13 neutral = 325 state, bukan 325 item/asset. Rarity memengaruhi kelangkaan/efek khas/spektakel, bukan multiplier damage otomatis. Rare tetap bisa dipakai hingga akhir.

| Dokumen | Isi |
|---|---|
| [Weapon catalog](WEAPON_CATALOG.md) | 13 gaya, basic/heavy/skill/ultimate/kelemahan |
| [Runes](RUNE_SYSTEM.md) | Affinity, cooldown, source, mechanic, VFX |
| [Grimoire](GRIMOIRE.md) | 8 spell, 3 aktif, shared Focus, satu ultimate |
| [Modular integration](MODULAR_INTEGRATION.md) | One architecture, adapter, resolver, testing |
| [Equipment & loot](EQUIPMENT_AND_LOOT.md) | 9 set armor (45 item), 16 accessory, 18 consumable, 61 material |
| [Wings and flight](WINGS_AND_FLIGHT.md) | 12 sayap, kebolehan terbang, energi, kontrol, safeguards |
| [Panduan audit rune](../builder-handbook/08-RUNE-REUSE-DAN-AUDIT.md) | Cara owner menguji satu sumber logic dan VFX |

189 ID item aktif. Main story/boss/reward entitlement dipertahankan; tidak ada senjata bertier. P0 [Silverfang R6](../combat/SILVERFANG.md), Grimoire untuk target P1; Fire/Water setelah combat dasar stabil, prototype wings opsional setelah M04 dan persetujuan. Semua item data desain, bukan runtime.
