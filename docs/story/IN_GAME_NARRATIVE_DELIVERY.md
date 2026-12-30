# In-Game Narrative Delivery & Verification 

## Kenapa screenplay dipisahkan dari mechanics

Desain mekanik adalah fondasi sistem. Screenplay menuliskan alur yang benar-benar dialami pemain: scene berurutan, dialog dan respon, alasan pergi, proof, combat dan dampak. Paragraf naratif di screenplay merupakan arahan sutradara untuk event, lighting, props, actor gesture dan camera; kalimat NARATOR, NPC, ECHO, OBJECTIVE, JOURNAL merupakan string in-game yang harus tersedia. Voice acting opsional setelah text-driven prototype berhasil; narrator tidak harus menjadi actor fisik atau pendamping.

## Delivery channel registry

| Saluran | Kapan | Apa yang pemain terima |
|---|---|---|
| Arrival / chapter card | Pertama masuk region, saat safe/player masih bisa bergerak | Nama wilayah, 1–2 kalimat narator/subtitle, menara visual, tujuan pertama |
| Quest offer | Interact NPC dalam safe hub atau safe pocket | Tujuan, alasan, 2–3 pilihan player dan respons; Accept / Later |
| Environment marker | Inspeksi wajib quest, lokasi sudah clear | Log 1–3 baris, glyph/simbol dan clue, hint |
| Combat encounter | Normal exploration | Musuh dengan telegraph readable; dialog pendek di recovery atau setelah fight, bukan overlay panjang selama fight |
| Boss intro | Sebelum lock arena | Latar belakang lewat props/record/boss line atau gesture, pilihan respons (optional skip) |
| Boss phase | Threshold phase transition/recovery | 1 short bark/gesture, bukan exposition dan tanpa blok kontrol |
| Boss defeat | Server-confirmed defeat, arena aman | Outcome visual, post-line, reward & journal entry |
| Quest debrief | Kembali ke NPC / kompas | Konsekuensi gameplay, alasan perjalanan berikut, clue rekaman/perjalanan, unlock |
| Random encounter | Optional path, tidak menutup main route | Request, help/decline, small encounter, reward/callback |
| Journal/codex | Bisa dibuka ulang saat tidak dalam combat | Ringkasan chapter, quest log, boss entries, records dan letters, flags; **no GitHub/wiki dependency** |

## Mandatory evidence audit

Semua fakta kunci harus muncul di main quest meski side quest, field boss, random encounter tidak disentuh; setiap skip tetap grant journal/clue dengan event yang sama, bukan melewatkan quest reward. Clue tidak boleh terkunci di random loot/puzzle gagal permanen.

| Clue / story fact | Primary in-game delivery | Fallback / journal text |
|---|---|---|
| Starway menghubungkan delapan wilayah, mulai terganggu | M01 Mira dan kompas kosong | "Starway menghubungkan kota. Guild menyelidiki gerbang yang berhenti bekerja." |
| Rowan menunggu kabar Elin, hubungan personal | M02 tag recognises; M10 surat menyebut putrinya | "Elin, putri Rowan, navigator kapal bantuan, belum kembali." |
| C01 denyut buatan, cap retak | M03 marker puzzle; M04 log arsip | "Pola denyut bukan acak. Cap mahkota kompas retak muncul; Vesper berangkat, tidak tercatat tiba." |
| C02 pembelokan rute dan aturan izin palsu | M05 cargo, M06 rambu, B02 M07 seal | "Jalur dipaksa berulang oleh otoritas kuno yang diubah." |
| C03 daya ditarik, rekaman bukan kehidupan, First Warden tiran | M08 Yara/tablet/batu gema; M10 diagram segel | "Simpul kehilangan daya. Gema menyimpan rekaman, bukan kesadaran. Warden yang ingin menguasai rute pernah disegel." |
| C04 kontrak kristal menuju mesin | M11 Garran/Isolde/label | "Caelen menandatangani kontrak menuju Atlas Engine; cap retak terlibat." |
| C05 nama Caelen dan proyeksi samar | M13 B04 defeat + manifest dan satu baris proyeksi | "Caelen membawa kristal ke Atlas; rute memorial Vesper terkait." |
| C06 nama Avarn, Elin dan Alia, autentisitas rekaman | M19 Maeve/timeline, M20 Tavin | "Avarn dahulu disegel. Elin dan Alia tercatat di Vesper. Gema mengulang rekaman lama, bukan bukti mereka hidup." |
| C07 energi bisa didistribusi, bukan dipusatkan | M22 counterweights, M23 ferry pulih | "Relay berbagi beban agar pulau tetap stabil; solusi bisa diterapkan pada Starway." |
| C08 Avarn sengaja memperparah Vesper dan relay siap | M26 log setelah Tempest Conductor | "Avarn memerintahkan penguncian rute Vesper. R06–08 aktif; F01–04 dapat digunakan tanpa meruntuhkan jaringan." |
| Caelen dimanipulasi, tetapi tetap bertanggung jawab | M14 Arielle; SC-25 konfrontasi dan tiga log | "Caelen mengabaikan peringatan. Avarn menggunakan gema sebagai janji palsu untuk melemahkan segel." |
| Avarn masih hidup dalam stasis, bukan orang mati bangkit | M16 bangkit dari seal + dialog Avarn | "Avarn disegel ketika hidup. Caelen melemahkan pengunci; Avarn keluar secara fisik." |
| Kemenangan nyata melalui combat | M16 duel 3 fase, core seal setelah defeat | "Avarn dikalahkan dan disegel tanpa otoritas. Atlas adalah apparatus, bukan final boss." |
| Ending emosional, korban tidak kembali, tanggung jawab | M17 asli pesan Alia/Elin, Caelen, Rowan di dermaga | "Jalur pulih, pesan dikenang; Caelen bertanggung jawab. Rowan berhenti menunggu dan tetap mencintai Elin." |

## Core data contracts (draft)

- `NarrativeScene`: sceneId SC-01..26, questId, chapter, trigger event, prerequisite flag, speaker, text, subtitle, displayPriority, choices {optionId, playerText, reply, flag}, camera/gesture optional, objectiveTransition, journalEntryIds, skipPolicy, onceFlag.
- `BossNarrative`: bossId B01..B08 / FB01..FB08, introSceneId, loreProp, optional choices, phaseBarks, defeatLine, payoffProp, journalId, firstClearGate. Same HP/pattern logic as verified combat system, narrative not trusted as damage/kill trigger.
- `JournalEntry`: id, title, region, source (NPC/record/scene/boss), readableText, unlockEvent, personal flags. Entries persist independent of player dialogue skip. Letter text always readable, audio optional. Boss index with silhouette, short story, first-clear date optional local; no spoiler before encounter discovered.
- `RandomEncounterDef`: IDs RE01–24, offers/anchors, eligibility quest, choice triggers, objective, reward/callback and cooldown. See encounter spec. State per-player, server-authoritative idempotent grants.
- `NarrativeCue` priority: combat telegraph and player health feedback > boss phase bark > objective update > ambient speech. If dialogue triggered while fighting place in queue or subtitle after recovery. Never reset player input without explicit cutscene. Accessibility: text, distinguish shape besides color, scalable font, reduced motion/flash, subtitles always available with or without VO; no audio-only puzzle.

## Main flow and optional callbacks

SC-01..26 map onto M01..13 → M18..26 → M14..17. Chapter transitions only after required quest completion and route unlock. Side S01–20 and RE01–24 give context/callback, not main dependency. Keep flag names  origin_tone, rowan_tag, liora_letter, letter_tone, final_tone, memorial, ledger_disposition. Random flags `road_helped_RE##` may affect gratitude greetings and optional M17 single cameo/letter, **not** ending. In shared servers, local progress overlays/instanced scene flags, avoid changing entire hub for players with different state.

## Production milestones and acceptance

- **P0:** core combat; no full voiceover/narrator requirement. Train player using short Rowan prompts/dummy.
- **P1 first slice:** only SC-01..04, B01 story, 6 NPC, 3 ordinary enemy types, D01 and F01; implement journal for Starway and C01 so feedback already understandable. Narrator text at arrival/close, one opening and one boss intro; no extra cinematic pipeline. S01–S04 as feasible; RE01, RE02 after combat stable; RE03 optionally. One early town and three scenes is enough to test emotion, not 26 maps.
- **Chapters later:** implement one region scene pack + boss story + enemy mix before next; postgame flags only when final chapter shipped. 24 encounters roadmap, not 24 concurrent events. Use shared templates/rigs.
- [ ] Complete M01–M04 skip all optional dialog/S/RE and still understand why player goes to Eldermarch from journal and player-facing objectives.
- [ ] Complete full M01..M17 in story order skipping every cinematic; all C01–C08, identity, cause, resolution, F/R unlock and boss summary still visible.
- [ ] Test intro skip, dialogue branch, journal resume, boss retry (no repeated full scene), defeat reward claimed once, save/rejoin, solo and party; no forced full scene on second player.
- [ ] All RE offers can be refused or ignored without failure of main; accepted failure/abort resets safely, no payment without consent, no reward duplication. Postgame variant does not resurrect Avarn or Vesper casualties.
- [ ] Test 30fps low spec target as hypothesis, mobile text readability, minimal blocking dialogue, combat timing, readable boss phases. Measure actual exploration/combat ratio; narrative must support gameplay.
- [ ] QA read-through: each mandatory quest has explicit WHY/WHERE/NEXT, each boss intro gives reason, defeat shows consequence, each lore detail visible somewhere in game. No info critical to progression resides only in developer documentation.
