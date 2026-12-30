# Arcane Vale v0.4 — Story Inside the Game

**Draft review · 30 Desember 2026.** v0.4 menambahkan screenplay naratif yang dapat diimplementasikan di gameplay, kisah setiap boss, side-story scenes dan random encounters. Konsep combat-first v0.3 (8 wilayah, 35 karakter bernama termasuk final antagonist, 26 main quest, 20 side quest, 8 guild jobs, 32 common, 8 elite, 16 boss) tidak diubah. **Video game tetap eksplorasi dan pertarungan**, bukan visual novel. Tidak ada aset, voice acting atau gameplay yang sudah diimplementasikan.

## Baca versi terbaru

| Dokumen v0.4 | Fungsi |
|---|---|
| [Narrative Campaign](NARRATIVE_CAMPAIGN.md) | Screenplay 8 chapter dan 26 main quest; adegan, narator, dialog, pilihan/response, gameplay, clue dan ending emosional |
| [Boss Story Scenes](BOSS_STORY_SCENES.md) | 16 boss intro, lore di lingkungan/rekaman, pilihan, combat bark, defeat, jurnal otomatis dan reward |
| [Random Encounters](RANDOM_ENCOUNTERS.md) | 24 mini-event opsional di perjalanan (3 per wilayah), choice help/decline, objective, reward/callback, lifecycle dan multiplayer |
| [Side Story Scenes](SIDE_STORY_SCENES.md) | Framing naratif untuk semua 20 side quest existing; dialog mulai/selesai dan variasi respons |
| [In-Game Narrative Delivery](IN_GAME_NARRATIVE_DELIVERY.md) | Trigger/codex, consistency, clue audit, aturan lokal, scope P1 dan acceptance tests |

## Fondasi mekanik yang tetap berlaku (v0.3)

- [World Atlas](../v0.3/WORLD_ATLAS.md) — region, zona, kota, visual dan landmark.
- [Bestiary](../v0.3/BESTIARY.md), [Boss Encounters](../v0.3/BOSS_ENCOUNTERS.md) — bentuk, stats draft, role, moveset, reward.
- [Combat & Exploration](../v0.3/COMBAT_EXPLORATION.md) — gameplay loop, action feel, puzzle/investigation.
- [Story Walkthrough](../v0.3/STORY_WALKTHROUGH.md), [NPC Dialogues](../v0.3/NPC_DIALOGUES.md), [Side Quest Catalog](../v0.3/SIDE_QUESTS.md) — objective IDs, data NPC, quest definitions dan flags; v0.4 menambah scene dialogue dan delivery, tidak mengubah progression.

Versi v0.4 adalah desain naratif canonical pada branch review historis `design/v0.2-story-review`, dengan v0.3 dan v0.2 tetap tersimpan. Branch main belum dimutasi. Target P0/P1 tetap satu arena lalu W01 Luminara, 2 senjata (Sword dan Grimoire sesuai [v0.6](../v0.6/README.md)), E101–103, D01 B01, M01–M04. Random encounters P1 hanya RE01/RE02 setelah vertical slice stabil; RE03 opsional polish. Semua yang lain roadmap.

**Prinsip:** pemain tidak harus membaca repo, tidak harus memakai narrator voiceover, tidak perlu menyelesaikan optional event, dan tidak akan kehilangan ending karena dialog skip atau menolak permintaan bantuan. Lore yang dibutuhkan diketahui melalui main gameplay dan journal otomatis.
