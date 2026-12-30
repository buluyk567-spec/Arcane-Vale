# v0.5 catalog data — design-only

> **ARCHIVE ONLY.** Do not import v0.5 weapon/rune or equipment JSON into new work. Use [v0.6 canonical dataset](../../v0.6/data/README.md); old files retained for history and migration mapping.

[Return to equipment design](../README.md)

These JSON files complement the human-readable design; they do not contain executable Luau or implemented gameplay. Treat values as provisional sandbox tuning, not a claim of tested balance.

| File | Contents |
|---|---|
| [rarities.json](rarities.json) | 6 rarity codes, UI color, reference powers and chapter gates; region names |
| [weapons.json](weapons.json) | 12 families with combat behaviors and 72 equipment IDs |
| [runes.json](runes.json) | 12 element archetypes, 72 items; effects, cooldown, source and fusion recipe |
| [wings.json](wings.json) | 12 wing IDs and global flight rules |
| [equipment.json](equipment.json) | 9 set definitions, 45 armor items, 16 accessories, 18 consumables, 73 materials |

308 item records in total (families/sets/rarities not counted). Stable ID prefixes WP-, RUN-, WING-, ARM-, ACC-, CON-, MAT-. Rarity codes C/U/R/E/L/M. Use existing W/M/E/B/FB quest, region and encounter IDs. Element-specific fields in `effect` are described in [Rune System](../RUNE_SYSTEM.md). Percent values are numeric percentage points; timing seconds; speed/range studs or studs/s. The item-specific `unlockAfter`, `sourceGate` and `tierGate` must all be respected where applicable; no bypass by craft or equipment swap. Ingredients reference material IDs; previous rune is consumed when upgrading. Equip at most one rune per weapon and one wing per character. Descriptions such as source/skills/accessory effects remain design text, so implementation needs explicit behavior definitions and tests before runtime import. Consumable recipes still require tuning. Validate every migration against unique IDs and existing quest flags. Never implement the entire catalog ahead of the approved vertical slice.
