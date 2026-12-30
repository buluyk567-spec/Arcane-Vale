# Arcane Vale v0.5 — Arms, Runes & Skybound

> **Superseded oleh [v0.6 — One Weapon, Many Runes](../v0.6/README.md) untuk weapon/rune dan progression senjata.** Bagian ini adalah arsip desain v0.5; jangan implementasi rarity/tier weapon, rune per tier, Staff atau P1 weapon lama. Wings, armor, accessories, consumables yang tidak konflik tetap berlaku. Data canonical ada di [v0.6/data](../v0.6/data/README.md).

**Draft review · 30 Desember 2026.** Equipment design expansion, original to Arcane Vale. This is design/data only; no Studio implementation, imported assets, animation or balance tests yet.

Owner direction: many weapon archetypes with distinct gameplay; elemental weapon runes with rarity, effects, proc cooldown and escalating VFX; wings enabling real adventure flight but not SAFE zones. Combat-first and story remain the identity.

## Isi paket
| Dokumen | Fungsi |
|---|---|
| [Weapon Catalog](WEAPON_CATALOG.md) | 12 weapon families, 72 named weapon variants; light/heavy, defense, resource, skills, ultimate, visual, recipe source. |
| [Rune System](RUNE_SYSTEM.md) | 12 elements × 6 rarity = 72 rune items; numbers, timing, variants, weapon VFX and fair boss rules. |
| [Wings & Flight](WINGS_AND_FLIGHT.md) | 12 original wearable wings, flight controls, progression, allowed/prohibited areas and fall/landing safeguards. |
| [Equipment & Loot](EQUIPMENT_AND_LOOT.md) | 45 armor pieces (9 sets), 16 accessories, 18 consumables, 73 materials; recipes and reward mapping. |
| [Integration & Roadmap](INTEGRATION_AND_ROADMAP.md) | Canon, region chapter unlock, test plan, suggested production priority, references. |
| [Data manifest](data/README.md) | Compact JSON definitions with stable IDs and validation notes; 308 item records. |

## Core stats
| Rarity | Color (UI border, not elemental VFX) | Power P (weapon reference) | Tier cap after | Availability direction |
| --- | --- | --- | --- | --- |
| Common | #B9C1C7 | 100 | M01 | W01 |
| Uncommon | #68C58A | 120 | M04 | W02 |
| Rare | #5CAAF4 | 145 | M07 | W03 |
| Epic | #AD76DC | 175 | M10 | W04/W06 |
| Legendary | #F5C45C | 210 | M20 | W07/W08 |
| Mythic | #E981BD | 250 | M16 | W05 |

No automatic double element, paid power, upgrade RNG, permanent durability penalty or loot gate. The rarity levels retain the six from GDD v0.1. Rarity increases rune effectiveness, resource values and VFX polish; gear rarity is not a replacement for player skill. The numbers are first pass for playtest only.

## Canon & implementation scope
- v0.5 supplements [combat v0.3](../v0.3/README.md) and [narrative v0.4](../v0.4/README.md). P0 remains arena; P1 W01: Sword & Shield and Staff, E101–103, D01 B01, M01–M04. Fire and Ice prototypes can be implemented after core, wing flight after M04 as an optional post-slice prototype when approved.
- 8 existing regions, main story, Avarn, all 26 quest IDs, 16 bosses, 24 optional random encounters unchanged. Region order W01→02→03→04→06→07→08→05. Existing quest progress flags and reward blueprint names kept; new equipment rewards are **additive draft**.
- The atlas's no-required-flight/grounded boss principles stay. This draft explicitly introduces optional wearable flight; no free-flight requirement, no required aerial combat, no region-gate skip, no replacing ferry/bridge/story routes.
- Weapon rune & wing catalogs are roadmap; do not implement all 308 records up front. Add any new prototype tasks only after owner approves and current core is playable.
- Names/assets/movesets are original; references are design inspiration, not recreations.

See [AGENTS.md](../../AGENTS.md) and [Codex Development Guide](../codex-development/README.md) for agent workflow. See [Integration & Roadmap](INTEGRATION_AND_ROADMAP.md) for research sources and validation.
