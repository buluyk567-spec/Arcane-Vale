# Continuity, Production & Reference Log — v0.3 Combat-first Draft

## Scope discipline

P0/P1 unchanged from v0.1: arena prototype → RPG foundation → W01 Luminara Harbor, Saltwind Shore, one 3-room Sunken Archive dungeon, 6 NPC, M01–M04, 3 common enemy E101–E103 dan B01 dungeon boss (E104/EL101/FB01 backlog) and optional S01–S04, 2 weapons, fishing/forge. Full game eight regions is a roadmap, **not a first build requirement**. Art, combat feel, visual effects, AI, save, quests and UI require playtests; no estimate of hours or release dates is asserted.

Suggested expansion if W01 complete: W02, W03, W04, W06, W07, W08, W05, one region/chapter at a time. Delay housing, full trading, raid, free flight and giant open-world streaming until proven. First build avoid skeletal asset complexity: W06 giant Cairnback is modular scenic shell/ribs made once, background prop, collision only where players walk. Sky regions have fixed ferry/lifts/bridges and safe respawns rather than complicated flight system. Towers are one landmark kit per region, not eight extra boss dungeons.

## Data continuity

- Keep W01–W05, N01–N22, M01–M17, S01–S14, J01–J05, D01–D05. Add W06–08, N23–35 (N35 villain final), M18–26, S15–20, J06–08, D06–08; encounter ID E*, EL*, B*, FB* added v0.3. W05 remains final; W06–08 are inserted before it. No code or live data exists yet, but stable IDs help later implementation.
- M13 unlocks W06 instead of directly W05; M26 unlocks W05; M14 requires M26. M15 requires F01–04 and R06–08. M16 final duel AVARN (B05), bukan Atlas Engine; engine tetap perangkat lingkungan. M17 replaces simple verdict with emotional epilogue, Caelen remains accountable; M17 choices affect tone and memorial, world outcome convergent.
- Story_order 1–26 computed by list: M01..M13 → M18..M26 → M14..M17. For side jobs, display by region, not ID number. Zone registry uses town/district, zone type, unlock and travel anchor; do not treat region itself as one safety type.
- Existing v0.1 docs in parent folder are retained as approved/unmodified base. Folder v0.2 juga dipertahankan sebagai draft historis; v0.3 adalah proposal terbaru untuk review, bukan game implementation. On acceptance, reconcile old GDD, atlas, NPC, quest and scope docs into canonical v0.3 (or link here as canonical).
- Regions discussed early may be teased if not shipped. Quest dialogue should not promise that a currently unavailable travel portal is playable.
- D01–D08 replayable as postgame challenge once story clear; safe hubs remain accessible. Do not duplicate boss reward guaranteed quest items during rematch.

## Combat-first correction v0.3

Pertarungan dan eksplorasi menjadi pilar; target contoh 60/20/12/8 combat/explore/puzzle/story dari sesi petualangan, diuji saat playtest. 32 common, 8 elite, 8 field boss, 8 dungeon boss = 56 profil encounter desain. Baca [Bestiary](BESTIARY.md), [Boss Encounters](BOSS_ENCOUNTERS.md), [Combat & Exploration](COMBAT_EXPLORATION.md). Tidak perlu implementasi seluruh daftar sebelum P1; jangan pusatkan gameplay pada narasi panjang atau puzzle repetitif. Avarn hidup tersegel, bukan rekaman orang mati, sehingga tidak kontradiktif dengan tema menerima kehilangan.

## Narrative and dialogue runtime

NPCConfig fields npc_id, region_id, safe_anchor, routine_anchor, profession, appearance_key, services, available_quest_ids, dialogue_menu_id. DialogueNode fields speaker_id, state_predicate, text, options[] (id, player_text, response_node_id, optional flag/effect), return_to_menu/close. QuestConfig uses previous_quest_id, story_order, region_id, objective_steps, server-completion events, dialogue_event_ids, reward table. Flags per-player persist, server validates reward effects; dialogue choice is never a client-side grant.

- Active main/side quest, progress hint and turn-in override greeting; NPC cannot become unavailable because schedule moved. If no quest is available, lore menu still works. Offer choices only if they make sense in the current state. Options answer differently; no "choice" that leads to identical response.
- Critical information in main quest, optional quests add personal context and dialogue callbacks only. Choices give equal-strength rewards, no forced moral min-max; ending remains emotionally coherent.
- Minimal cutscenes: opening, arrival vistas (max one per region), M16 confrontation, finale montage, return to pier. Other dialogue can use normal text box with idle animations and restrained camera. Skip scenes; journal stores necessary information.
- Elin and Alia are already lost before story, not active companion NPCs. Their echo is a recorded message, not ghost personhood. Do not imply choices can resurrect them. No gore or jumpscare-dependent storytelling.
- M17 replay viewer can show previous choice in journal; no reward duplication. Player and party progress independent, no forced cinematic on shared city server.
- Local postgame lights and dialog states, not destructive server-wide changes. NPC merchant/travel/services stay reachable. 
- Art design original and provisional; use sources only as principles, not distinctive maps, characters, dialogue, lore, weapons, creatures, copied assets, soundtracks or interfaces.

## Research notes (accessed 29 Dec 2026)

The user asked for references from well-known Steam games. Official store/product descriptions were reviewed; the applications below are design proposals and are not factual claims of exact feature matching. No third-party game assets copied.

| Source | Verified design-level characteristic | Original application in Arcane Vale |
|---|---|---|
| [Elden Ring — Steam](https://store.steampowered.com/app/1245620/ELDEN_RING/) and [Bandai Namco official](https://en.bandainamcoent.eu/elden-ring/elden-ring) | Broad landscapes, diverse biomes, connected complex dungeons, exploration rewarding secrets. | Distinct tower silhouette per region, vistas that signal routes, atmospheric Mournbone and short dungeons. No map, boss, major monument or recognizable art recreated. |
| [Lies of P — Steam](https://store.steampowered.com/app/1627720/Lies_of_P/) | Dark, elegant Belle Époque-inspired atmosphere in a soulslike. | Use warm shelter against gloomy landscape, architectural silhouette and lighting contrast in Hollowrest, without copying city designs, characters or story. |
| [Granblue Fantasy: Relink — Steam](https://store.steampowered.com/app/881020/Granblue_Fantasy_Relink/) | Sky realm of floating islands, sky travel, action RPG and co-op quests. | Windwake Haven and Tempest Crown have two opposing sky moods, fixed ferry and conductor structures; original world, lore and mechanics. |
| [Baldur's Gate 3 — Steam](https://store.steampowered.com/app/1086940/Baldurs_Gate_3/) | Emphasis on interaction, trust, choices and narrative consequence. | NPC choices with distinct responses, later callbacks and local consequences rather than large costly diverging maps. |
| [Outer Wilds — Steam](https://store.steampowered.com/app/753640/Outer_Wilds/) and [Mobius Digital official](https://www.mobiusdigitalgames.com/outer-wilds.html) | Exploration-driven mystery in a dynamic environment and discoveries as progress. | Evidence ladder where knowledge changes the ability to stabilize Starway; no time loop or plot/setting copied. |
| [FINAL FANTASY XIV Online — Steam](https://store.steampowered.com/app/39210/FINAL_FANTASY_XIV_Online/) | Story-oriented MMORPG with varied environments and battles. | Episodic regions that revisit characters and culminate in a narrative finale while remaining a solo/co-op-friendly adventure. |

## Review questions before merging concept

- Apakah urutan tonal (hangat → misterius → kelam → langit cerah → badai → finale) sudah sesuai?
- Apakah ending bittersweet tentang menerima kehilangan terasa pas, atau pemilik ingin tragedi/harapan lebih dominan?
- Apakah 8 region sebagai visi penuh masih sesuai scope? Jika tidak, W07–W08 bisa digabung menjadi sky region dengan dua biome, tanpa kehilangan arc.
- Apakah ingin karakter tambahan sebagai companion aktif? Default tidak, untuk menjaga biaya animasi/AI. Rowan/Ilyas sudah menjadi recurring emotional anchors melalui surat dan dialog.

No release commitment. Review branch before changing canonical main.
