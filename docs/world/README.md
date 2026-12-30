# World Atlas & Visual Maps

[Beranda](../../README.md) · [World Atlas](WORLD_ATLAS.md) · [Dungeon & Transport](DUNGEONS_AND_TRANSPORT.md) · [Art & Asset Pipeline](ART_AND_ASSET_PIPELINE.md)

![Peta perjalanan](../../assets/world/maps/00_Arcane_Vale_Starway_Overview.png)

Peta lengkap dan referensi pencahayaan/lingkungan low-poly. **Peta adalah skematik top-down**, bukan skala stud/collision final. Ilustrasi visual bukan map meshes. Nama kota, menara, quest gate, dungeon dan urutan region mengikuti atlas canonical.

| Chapter / region | Safe Zone | Peta tata letak | Referensi suasana |
|---|---|---|---|
| 01 W01 Luminara Coast | Luminara Harbor | [Peta](../../assets/world/maps/01_W01_Luminara_Coast.png) | [Environment](../../assets/world/concepts/W01_Luminara_Coast.jpg) |
| 02 W02 Eldermarch | Crossroads Market | [Peta](../../assets/world/maps/02_W02_Eldermarch.png) | [Environment](../../assets/world/concepts/W02_Eldermarch.jpg) |
| 03 W03 Sylvanreach | Heartroot Village | [Peta](../../assets/world/maps/03_W03_Sylvanreach.png) | [Environment](../../assets/world/concepts/W03_Sylvanreach.jpg) |
| 04 W04 Ironpeak | Hammerhold | [Peta](../../assets/world/maps/04_W04_Ironpeak.png) | [Environment](../../assets/world/concepts/W04_Ironpeak.jpg) |
| 05 W06 Mournbone Reach | Hollowrest | [Peta](../../assets/world/maps/05_W06_Mournbone_Reach.png) | [Environment](../../assets/world/concepts/W06_Mournbone_Reach.jpg) |
| 06 W07 Aeralis Archipelago | Windwake Haven | [Peta](../../assets/world/maps/06_W07_Aeralis_Archipelago.png) | [Environment](../../assets/world/concepts/W07_Aeralis_Archipelago.jpg) |
| 07 W08 Tempest Crown | Galeshield Station | [Peta](../../assets/world/maps/07_W08_Tempest_Crown.png) | [Environment](../../assets/world/concepts/W08_Tempest_Crown.jpg) |
| 08 W05 Skyglass Vale | Astral Refuge | [Peta](../../assets/world/maps/08_W05_Skyglass_Vale.png) | [Environment](../../assets/world/concepts/W05_Skyglass_Vale.jpg) |

[Layout data](../../data/world/layout_data.json) records normalized positions, local IDs, land polygons/paths, gate requirements and art notes. [Progression data](../../data/world/progression.json) lists flags.

## Penggunaan Codex
1. W01 first; validate player walk speed, route lengths, arena and collision in greybox before detailing. Use schematic coordinates 0–1000 x 0–700; X/Z translation and Y elevation set after playtest. Geographic orientations local, not literal contiguous continents.
2. Land → hub+spawn → main route → landmark and dungeon entrance → optional loops and exploration anchors. Composite keys e.g. W01:A01 and W02:A01; IDs scope per region. Label coordinates are text placement, not actual POI.
3. Green dotted outlines indicate proposed safe boundaries; implement actual protected volumes, including airspace. Other POIs indicate functions, not finished collision boundaries. Use bridge/lift/transport if route crosses water/void. Never require wings to progress.
4. Anchor random encounters, common groups, resource nodes, optional field boss pockets away from mandatory route; validate sightline, camera, checkpoint and safe return. Interior floorplans below are gameplay sequence, not architectural blueprint.
5. Place lighting and decor after movement and combat readability tests. Peta and image are complementary: environment image for visual style, top-down map for route, written story for gate.
