# Canonical item data — design-only

WP-SW is [Silverfang](../../docs/combat/SILVERFANG.md). Read skills by available count (two for SW). Null coefficients, timing and range mean unmeasured. Skip derived DPS until measured. The charge is part of M1 hit five.
[Return](../../docs/items/README.md). JSON is provisional configuration; not runtime scripts.

- [weapons.json](weapons.json): 13 types, 13 active weapon IDs without rarity, all basePower=100, 1 active rune slot; 8 Grimoire spells (3 slots, default 3), original family animation spec.
- [runes.json](runes.json): 24 fixed affinity rune IDs, R/E/L/M, single definition per element, shared proc fields. 8 R, 6 E, 6 L, 4 M. No tier ladders.
- [rarities.json](rarities.json): colors/categories for nonweapon gear and rune UI; no P or generic weapon gate. Rune gate per recipe; regional progression unchanged.
- [equipment.json](equipment.json): 45 armor, 16 accessories, 18 consumables, 61 active materials (removed old rune essences, no other changes).
- [wings.json](wings.json): 12 wings, same controller permission rules in Wings and Flight.
- 189 active items (13+24+45+16+18+61+12). Definitions, spell library and family configs not counted as items. **312 combinations are derived display/equipment states, not item IDs.**

## Legacy mapping / first import
No gameplay or saves exist as far as current design repo documents. Do not import historical tiered weapons/runes into the current active catalog. If a test save exists, back it up, obtain owner approval, deterministic map WP-[family]-[tier] → WP-[family] for retained families; WP-LB-* → WP-KT, WP-ST-* → WP-TM, WP-GF-* and previous WP-GF → WP-FI; grant neutral basic Sword if needed. WP-SW and WP-RV are new; WP-FI replaces WP-GF. No Gauntlets active. 325 total equipped states including 13 neutral. Legacy rune code mapping, strip tier suffix: FL→FL, IC→IC, LT→LI (Lightning), WA→WA, WN→WI, ER→EA, NT→NA, PS→PO, LI→HO (Light to Holy; **not Lightning**), SH→DA, AR→AR, VD→VO. No power carried forward. Use semantic mapping, not string truncation for changed IDs. Respect new recipe/equip gate if testing migrated data. Duplicate legacy variants become one ownership, optionally refund ordinary ingredients once, no tier duplicates. MAT-062–073 old essence -> ordinary Trace Dust or test migration refund with owner approval only; these materials retired and not used. Preserve all other existing item IDs. Recipe gates are historical quest flags, not numeric comparison (M16 occurs after M26). Existing code must resolve active data path and reject unknown IDs without deleting saves. 
No code or Studio testing performed; validate schema, ID references, gate keys, unique affinity and absence of weapon rarity. Keep draft stats and spell strings separate from runtime behaviors.
