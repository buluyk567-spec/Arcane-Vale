# Equipment, consumables and materials

> **Superseded oleh [v0.6 — One Weapon, Many Runes](../v0.6/README.md) untuk weapon/rune dan progression senjata.** Bagian ini adalah arsip desain v0.5; jangan implementasi rarity/tier weapon, rune per tier, Staff atau P1 weapon lama. Wings, armor, accessories, consumables yang tidak konflik tetap berlaku. Data canonical ada di [v0.6/data](../v0.6/data/README.md).

[Return to v0.5](README.md) | [Weapons](WEAPON_CATALOG.md) | [Runes](RUNE_SYSTEM.md)

## Slots and economy
One main weapon set (paired weapon or shield bundled), Head, Chest, Hands, Legs, Feet, Accessory 1 & 2 (unique item IDs), Necklace/Amulet (matching slot), Wing. One elemental socket on weapon only. No secondary rune in armor initially; no arbitrary stack of proc triggers. Inventory data: definition ID, owned instance ID where relevant, rarity, bound state, quantity for stackables, socketRuneId ref, skin unlock; equipped state server authoritative. Nonconsumable gear stack=1, stack materials 99/consumables 20 test limits. Separate quest/key items, journal and reward flags. 
- Forge upgrades via unlocked recipes, **deterministic** no failure/durability RNG. Favor lower-cost recast/transmog within same family; preserving runes via safe unsocket before dismantle. Vendor sell/dismantle duplicates for Trace Dust/material; no infinite buy/craft/sell or free conversion loop. No mandatory life-skill grind; quest bundle and merchant alternative materials support main progression.
- Currency Gold from normal quests/encounters; exact price curves after vertical slice economy tested. No premium currency advantage, no player trading until exploit/economy review.
- Combat math hypothesis: P base weapon power × move coefficient; effective defense damage = pre-defense × max(0.45,100/(100+Defense)); separate guard/parry/ward rule with damage cap and event logic, no percentage-of-boss-HP procs. Full set tier armor budgets 40/50/65/80/98/120, maxHP bonus 50/65/85/110/140/180, shares Head 17%, Chest 32%, Hands 14%, Legs 23%, Feet 14%; family modifiers as set table. Item stats round. Reference stats for prototype only; region enemy curves tuned from P1 tests.
- Set bonuses activate at 2 and 4 pieces; both when 4 pieces. 5 pieces still available for fashion/role but no forced full set. Mixed 2+2 allowed. Aggregate passive stat caps from equipment bonuses and food: ground speed +12%, skill damage/posture +15% independently, resource cost reduction max 20%, recovery/healing bonus max 20%; define actual additive stacking in config. Do not apply these to i-frames, rune cooldown, animation speed or wing flight energy/speed. Accessory lower-tier can compete via distinctive utility; no exclusive mandatory reward.
- No auto-heal in combat from food besides stated consumable effect. Consumables categorized by shared cooldown independent of slots; potion heal and resource distinct, one food buff active, no stack food. Buff/debuff clear rules on death and scene loads defined server-side; avoid granting unintended in-combat cure of scripted puzzle/boss mechanics.

## Armor set catalog — 9 sets, 45 parts
| Code | Set | Tier / region / unlock | Source and look | Role | 2-piece | 4-piece |
| --- | --- | --- | --- | --- | --- | --- |
| GI | Guild Issue | Common / W01 / M01 | starter merchant / Guild; gear awal gratis yang tidak mensyaratkan quest opsional; kain krem, kulit cokelat, trim teal | starter | none | none |
| TW | Tideforged | Common / W01 / M04 | B01 Tidebound Sentinel blueprint; basic gear sebelum M04 dari merchant; sandstone blue bronze dan kain teal | balanced | stamina regen +3% | guard stamina cost -5% |
| RW | Roadwarden | Uncommon / W02 / M07 | B02 Hollow Tollkeeper blueprint; kain marun, plate kuningan ringan, motif rambu | mobility | ground run +2% | dodge stamina cost -5% |
| HR | Heartroot | Rare / W03 / M10 | B03 Verdant Colossus blueprint; kayu hidup, lumut, kain lavender | sustain | max HP +3% | healing received +5% |
| ES | Embersteel | Epic / W04 / M13 | B04 Furnace Warden blueprint; forge metal abu gelap, orange glow kecil, insulating fabric | posture | posture damage +3% | heavy stamina cost -5% |
| MG | Mournguard | Epic / W06 / M20 | B06 Bell-Eater blueprint; obsidian bronze dengan amber memorial | defensive | stagger resistance +4% pada hit ringan | damage saat guard sah -3% relatif |
| WW | Windweave | Legendary / W07 / M23 | B07 Windkeeper blueprint; kain layar biru putih, windglass | caster/mobile | focus regeneration +4% jika punya Focus | dodge stamina cost -6% |
| SL | Stormlink | Legendary / W08 / M26 | B08 Tempest Conductor blueprint; copper conductors dan plate isolasi putih navy | skill | basic direct skill damage +3% | normal skill resource cost -5% |
| WR | Remnant of the Free Way | Mythic / W05 / M16 | tambahan recipe armor setelah B05 via archive, tidak mengganti Warden's Remnant weapon blueprint; kaca putih matte dan kompas terbuka, tidak memakai armor Avarn yang sama | endgame balanced | max HP +4% | stamina regen +5% |


| ID | Name | Slot | Rarity | Defense | Max HP bonus |
| --- | --- | --- | --- | --- | --- |
| ARM-GI-HD | Guild Issue Cap | head | Common | 5 | 7 |
| ARM-GI-CH | Guild Issue Tunic | chest | Common | 10 | 13 |
| ARM-GI-HN | Guild Issue Gloves | hands | Common | 4 | 6 |
| ARM-GI-LG | Guild Issue Trousers | legs | Common | 7 | 9 |
| ARM-GI-FT | Guild Issue Shoes | feet | Common | 4 | 6 |
| ARM-TW-HD | Tideforged Helm | head | Common | 7 | 9 |
| ARM-TW-CH | Tideforged Coat | chest | Common | 13 | 16 |
| ARM-TW-HN | Tideforged Bracers | hands | Common | 6 | 7 |
| ARM-TW-LG | Tideforged Greaves | legs | Common | 9 | 12 |
| ARM-TW-FT | Tideforged Boots | feet | Common | 6 | 7 |
| ARM-RW-HD | Roadwarden Hood | head | Uncommon | 8 | 11 |
| ARM-RW-CH | Roadwarden Jacket | chest | Uncommon | 15 | 21 |
| ARM-RW-HN | Roadwarden Gloves | hands | Uncommon | 7 | 9 |
| ARM-RW-LG | Roadwarden Trousers | legs | Uncommon | 11 | 15 |
| ARM-RW-FT | Roadwarden Boots | feet | Uncommon | 7 | 9 |
| ARM-HR-HD | Heartroot Crown | head | Rare | 10 | 16 |
| ARM-HR-CH | Heartroot Mantle | chest | Rare | 20 | 30 |
| ARM-HR-HN | Heartroot Wraps | hands | Rare | 9 | 13 |
| ARM-HR-LG | Heartroot Legguards | legs | Rare | 14 | 22 |
| ARM-HR-FT | Heartroot Sandals | feet | Rare | 9 | 13 |
| ARM-ES-HD | Embersteel Visor | head | Epic | 15 | 20 |
| ARM-ES-CH | Embersteel Cuirass | chest | Epic | 29 | 37 |
| ARM-ES-HN | Embersteel Gauntlets | hands | Epic | 13 | 16 |
| ARM-ES-LG | Embersteel Legplates | legs | Epic | 21 | 27 |
| ARM-ES-FT | Embersteel Sabatons | feet | Epic | 13 | 16 |
| ARM-MG-HD | Mournguard Hood | head | Epic | 15 | 20 |
| ARM-MG-CH | Mournguard Vestment | chest | Epic | 28 | 37 |
| ARM-MG-HN | Mournguard Cuffs | hands | Epic | 12 | 16 |
| ARM-MG-LG | Mournguard Legguards | legs | Epic | 20 | 27 |
| ARM-MG-FT | Mournguard Boots | feet | Epic | 12 | 16 |
| ARM-WW-HD | Windweave Circlet | head | Legendary | 15 | 24 |
| ARM-WW-CH | Windweave Robe | chest | Legendary | 29 | 45 |
| ARM-WW-HN | Windweave Sleeves | hands | Legendary | 13 | 20 |
| ARM-WW-LG | Windweave Legwraps | legs | Legendary | 21 | 32 |
| ARM-WW-FT | Windweave Shoes | feet | Legendary | 13 | 20 |
| ARM-SL-HD | Stormlink Helm | head | Legendary | 17 | 24 |
| ARM-SL-CH | Stormlink Vest | chest | Legendary | 31 | 45 |
| ARM-SL-HN | Stormlink Grips | hands | Legendary | 14 | 20 |
| ARM-SL-LG | Stormlink Guards | legs | Legendary | 23 | 32 |
| ARM-SL-FT | Stormlink Boots | feet | Legendary | 14 | 20 |
| ARM-WR-HD | Freeway Circlet | head | Mythic | 20 | 31 |
| ARM-WR-CH | Freeway Mantle | chest | Mythic | 38 | 58 |
| ARM-WR-HN | Freeway Bracers | hands | Mythic | 17 | 25 |
| ARM-WR-LG | Freeway Legguards | legs | Mythic | 28 | 41 |
| ARM-WR-FT | Freeway Boots | feet | Mythic | 17 | 25 |


All new pieces craft from ordinary regional material recipe in JSON; basic Guild Issue obtainable at M01; Tideforged retains B01 first clear blueprint. Main rewards guarantee sufficient material to craft chosen starter/regional pieces; no need for full set to continue. Armor silhouettes original and simplified collider. Do not redesign boss armor or reuse boss exact look as player costume.

## Accessory catalog — 16
| ID | Name | Rarity | Region / source | Slot | Effect |
| --- | --- | --- | --- | --- | --- |
| ACC-01 | Saltwind Carapace | Uncommon | W01 / FB01 | accessory | charm tampilan shell; guard stamina -2%; sidegrade setara dengan crafted charm |
| ACC-02 | Lantern Token | Common | W01 / merchant/forge | accessory | stamina max +3% |
| ACC-03 | Harvest Wheel | Uncommon | W02 / FB02 | accessory | stamina regen +3% |
| ACC-04 | Courier Ring | Uncommon | W02 / merchant craft | accessory | ground move +2% |
| ACC-05 | Thorncrown Ornament | Rare | W03 / FB03 | accessory | healing received +3% |
| ACC-06 | Moonfern Necklace | Rare | W03 / alchemy craft | necklace | max HP +3% |
| ACC-07 | Rimehorn Charm | Epic | W04 / FB04 | accessory | posture damage +3%; Rimehorn plate tetap material |
| ACC-08 | Warm Hearth Ring | Epic | W04 / forge craft | accessory | max HP +4% |
| ACC-09 | Vigil Ornament | Epic | W06 / FB06 | accessory | stagger resistance +3% pada common hit ringan |
| ACC-10 | Echo Locket | Epic | W06 / keeper archive craft | necklace | skill cooldown -3% (bukan rune) |
| ACC-11 | Aurora Kite Pin | Legendary | W07 / FB07 cosmetic reward tambahan sidegrade | accessory | ground stamina cost -3%; Aurora cloth tetap kosmetik |
| ACC-12 | Sailmaker Band | Legendary | W07 / workshop craft | accessory | max HP +4% |
| ACC-13 | Stormwake Charm | Legendary | W08 / FB08 | accessory | normal skill damage +3% |
| ACC-14 | Copper Signal Ring | Legendary | W08 / workshop craft | accessory | stamina regen +4% |
| ACC-15 | Marshal Sigil | Mythic | W05 / FB05 setelah M16 untuk stat tier M; cosmetic sebelumnya | accessory | posture damage +4%; Marshal sigil cosmetic existing tetap |
| ACC-16 | Free Way Amulet | Mythic | W05 / craft archive setelah M16 | necklace | max HP +5% |

The optional field boss reward existing name/cosmetic/material remains. New listed charms are optional **sidegrades** with guaranteed ordinary-workshop counterparts of comparable effect at same local rank, never mandatory. For FB05 tier M accessory stat variant unlocks only after M16; earlier FB05 sigil stays cosmetic. FB01 U accessory after W01/M04 has stats sidegrade no need to grind. Avoid duplicate claim.

## Consumables — 18
| ID | Name | Rarity | Region | Usage |
| --- | --- | --- | --- | --- |
| CON-01 | Salve of the Harbor | Common | W01 | heal 20% max HP selama 3s; 25s healing-category cooldown |
| CON-02 | Seabreeze Tonic | Common | W01 | restore 15% max stamina selama 3s; 25s resource-category cooldown |
| CON-03 | Saltwind Meal | Common | W01 | max stamina +3% 10min; food slot |
| CON-04 | Courier's Stew | Uncommon | W02 | max HP +3% 10min; food slot |
| CON-05 | Orchard Infusion | Uncommon | W02 | ground run +3% 8min; travel effect, tidak combat/flight |
| CON-06 | Moonfern Salve | Rare | W03 | heal 25% max HP selama 4s; 25s healing-category cooldown |
| CON-07 | Spore Antidote | Rare | W03 | hapus 1 poison common/elite non-scripted; 30s cleanse category |
| CON-08 | Briar Focus Tea | Rare | W03 | recover focus 15% jika punya Focus; 25s resource category |
| CON-09 | Forge Broth | Epic | W04 | posture damage +4% 10min; food slot |
| CON-10 | Cinder Balm | Epic | W04 | hapus burn non-scripted; 30s cleanse category |
| CON-11 | Memorial Tea | Epic | W06 | healing received +4% 10min; food slot |
| CON-12 | Echo Salve | Epic | W06 | heal 30% max HP selama 5s; 25s healing-category cooldown |
| CON-13 | Cloud Orchard Tart | Legendary | W07 | ground stamina regen +5% 10min; food slot |
| CON-14 | Signal Tonic | Legendary | W08 | restore 20% stamina selama 4s; 25s resource category |
| CON-15 | Stormward Oil | Legendary | W08 | absorb 5% max HP selama 4s; 35s ward-category cooldown |
| CON-16 | Refuge Elixir | Mythic | W05 | heal 32% max HP selama 5s; 25s healing-category cooldown |
| CON-17 | Homeward Feast | Mythic | W05 | max HP +5% 10min; food slot |
| CON-18 | Wayfinder Chalk | Common | W01 | marker personal di discovery map, tidak buka locked region; 10s UI cooldown |

All local recipes use ordinary gathering/common materials, not required field boss drops. For P1 only first 3 consumables recommended after combat baseline; exact crafting quantities for consumables set after economy playtest (not encoded as executable recipes). In prototype allow quest bundle and merchant refill. Healing has interruptible use animation, cooldown category persists across swap. Ground buffs cannot extend flight.

## Material registry — 73
Existing enemy material sources preserved and new rune catalysts added. Material rarity indicates regional availability, not necessarily drop chance. Existing E202 cargo tag remains separate quest/evidence; coin pouch is reward currency, not crafting stock. Do not rename existing quest IDs or story keys (F01–04, R06–08, Core Seal).
| ID | Name | Rarity | Region | Source / alternative |
| --- | --- | --- | --- | --- |
| MAT-001 | shell chip | Common | W01 | E101 |
| MAT-002 | copper trace | Common | W01 | E101 |
| MAT-003 | brine mote | Common | W01 | E102 |
| MAT-004 | tideglass dust | Common | W01 | E102 |
| MAT-005 | coral plate | Common | W01 | E103 |
| MAT-006 | driftwood core | Common | W01 | E103 |
| MAT-007 | fin fiber | Common | W01 | E104 |
| MAT-008 | dried salt | Common | W01 | E104 |
| MAT-009 | Breakwater seal | Common | W01 | EL101 |
| MAT-010 | coastal fish | Common | W01 | fishing shore |
| MAT-011 | copper | Common | W01 | ore |
| MAT-012 | driftwood | Common | W01 | gather |
| MAT-013 | thistle fiber | Uncommon | W02 | E201 |
| MAT-014 | dustglass | Uncommon | W02 | E203 |
| MAT-015 | iron scrap | Uncommon | W02 | E204 |
| MAT-016 | road guard seal | Uncommon | W02 | EL201 |
| MAT-017 | wheat alloy | Uncommon | W02 | FB02 or craft with wheat + common metal |
| MAT-018 | wheat | Uncommon | W02 | gather |
| MAT-019 | orchard fruit | Uncommon | W02 | gather |
| MAT-020 | moss fiber | Rare | W03 | E301 |
| MAT-021 | thorn bristle | Rare | W03 | E302 |
| MAT-022 | spore pearl | Rare | W03 | E303 |
| MAT-023 | leaf silk | Rare | W03 | E304 |
| MAT-024 | root seal | Rare | W03 | EL301 |
| MAT-025 | heartbark | Rare | W03 | EL301/FB03 or gathering alternative |
| MAT-026 | moonfern | Rare | W03 | gather |
| MAT-027 | mushroom | Rare | W03 | gather |
| MAT-028 | slate scale | Epic | W04 | E401 |
| MAT-029 | cinder dust | Epic | W04 | E402 |
| MAT-030 | rusted cog | Epic | W04 | E403 |
| MAT-031 | iron ore | Epic | W04 | E403/mining |
| MAT-032 | frost scale | Epic | W04 | E404 |
| MAT-033 | ember seal | Epic | W04 | EL401 |
| MAT-034 | Rimehorn plate | Epic | W04 | FB04 or ordinary craft alternative same function |
| MAT-035 | embersteel | Epic | W04 | mining/smelting after unlock |
| MAT-036 | ashmoss | Epic | W06 | E601/gather |
| MAT-037 | echo dust | Epic | W06 | E601 |
| MAT-038 | fossil resin | Epic | W06 | E602/FB06 |
| MAT-039 | lantern glass | Epic | W06 | E603 |
| MAT-040 | Cairn shard | Epic | W06 | E604 |
| MAT-041 | echo seal | Epic | W06 | EL601 |
| MAT-042 | echo quartz | Epic | W06 | gather |
| MAT-043 | cloud cotton | Legendary | W07 | E701/gather |
| MAT-044 | windglass | Legendary | W07 | E702/FB07 |
| MAT-045 | sunleaf fiber | Legendary | W07 | E703 |
| MAT-046 | anchor pin | Legendary | W07 | E704 |
| MAT-047 | drift seal | Legendary | W07 | EL701 |
| MAT-048 | sunfruit | Legendary | W07 | gather |
| MAT-049 | static dust | Legendary | W08 | E801 |
| MAT-050 | storm silk | Legendary | W08 | E802/FB08 |
| MAT-051 | copper coil | Legendary | W08 | E803 |
| MAT-052 | rainstone | Legendary | W08 | E804 |
| MAT-053 | tempest seal | Legendary | W08 | EL801 |
| MAT-054 | fulgurite fantasy | Legendary | W08 | gather |
| MAT-055 | echo alloy | Legendary | W05 | E501 |
| MAT-056 | skyglass shard | Legendary | W05 | E502/gather |
| MAT-057 | Atlas cog | Legendary | W05 | E503 |
| MAT-058 | star quartz | Legendary | W05 | E504/gather |
| MAT-059 | mirror seal | Legendary | W05 | EL501 |
| MAT-060 | Trace Dust | Common | ANY | dismantle duplicate unlocked gear or guaranteed quest/craft bundle |
| MAT-061 | Remnant Core | Mythic | W05 | guaranteed first B05 unlock recipe, subsequent optional Atlas Trial exchange or crafted with ordinary W05 materials |
| MAT-062 | Fire Essence | Common | W01 | Rune workbench: convert displayed local ordinary materials after element unlock; deterministic |
| MAT-063 | Ice Essence | Common | W01 | Rune workbench: convert displayed local ordinary materials after element unlock; deterministic |
| MAT-064 | Lightning Essence | Common | W02 | Rune workbench: convert displayed local ordinary materials after element unlock; deterministic |
| MAT-065 | Water Essence | Common | W01 | Rune workbench: convert displayed local ordinary materials after element unlock; deterministic |
| MAT-066 | Wind Essence | Common | W02 | Rune workbench: convert displayed local ordinary materials after element unlock; deterministic |
| MAT-067 | Earth Essence | Common | W02 | Rune workbench: convert displayed local ordinary materials after element unlock; deterministic |
| MAT-068 | Nature Essence | Common | W03 | Rune workbench: convert displayed local ordinary materials after element unlock; deterministic |
| MAT-069 | Poison Essence | Common | W03 | Rune workbench: convert displayed local ordinary materials after element unlock; deterministic |
| MAT-070 | Light Essence | Common | W02 | Rune workbench: convert displayed local ordinary materials after element unlock; deterministic |
| MAT-071 | Shadow Essence | Common | W06 | Rune workbench: convert displayed local ordinary materials after element unlock; deterministic |
| MAT-072 | Arcane Essence | Common | W03 | Rune workbench: convert displayed local ordinary materials after element unlock; deterministic |
| MAT-073 | Void Essence | Common | W06 | Rune workbench: convert displayed local ordinary materials after element unlock; deterministic |


## Reward mapping / recipe unlock
| Region | Main blueprint remains | New gear direction | Craft route & notes |
|---|---|---|---|
| W01 | B01 Tideforged; F01 story | Guild Issue, Tideforged, Common weapons; rune starter Fire/Ice, Water; wing after M04 | Merchant/guild starter; S02 optional free bundle stays. Common drops and guaranteed quest packets. |
| W02 | B02 Roadwarden; F02 | Roadwarden, U weapon recipes; Lightning/Wind/Earth, Light from M07 | Thistle fiber, dustglass, iron scrap; no forced FB02. |
| W03 | B03 Heartroot; F03 | Heartroot, R weapons; Nature, Poison, Arcane | Moss fiber, spore pearl, heartbark incl craft alternative. |
| W04 | B04 Embersteel; F04 | Embersteel, E weapons, Fire/Ice/earth alternate catalysts | Cinder dust, iron ore, slate scale. |
| W06 | B06 Mournguard; R06 | Mournguard, E alternate moveset visuals, Shadow/Void | Ashmoss, echo dust, fossil resin; no disturbing actual Cairnback skeleton; material ordinary. |
| W07 | B07 Windweave; R07 | Windweave, L weapons, Aurora Sail recipe | Windglass, cloud cotton, sunleaf fiber; no mandatory airship physics. |
| W08 | B08 Stormlink; R08 | Stormlink, L roster variants, Stormglass Raptor | Storm silk, copper coil, static dust. |
| W05 | B05 Warden's Remnant + Core Seal, journal, Wayfarer title M17 | Mythic weapon family variants/equipment, two wings epilogue | One Remnant Core guaranteed first clear; subsequent cores via ordinary high-region materials or optional Atlas Trial exchange, no mandatory boss repeat. |

Blueprints are recipe access flags, not consumable duplicate gear; use player-specific guaranteed choice, optional repeatable loot capped by economy design. Equipment item IDs in data do not replace old quests/NPC/boss IDs. Cosmetic rewards and journal lore stay unchanged.
