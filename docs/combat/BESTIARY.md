# Arcane Vale — Combat Bestiary (design draft)

**Combat-first expansion.** Delapan region, 32 common enemy archetype (4 per region), 8 elite, 8 optional field boss, 8 dungeon/region boss (lihat [Boss Encounters](BOSS_ENCOUNTERS.md)). Total 56 profil encounter. Ini katalog visi, **bukan jumlah model/animasi yang harus ada pada P1**: W01 hanya tiga common, satu dungeon boss, elite/field boss/fourth common backlog sampai gameplay inti menyenangkan. Boss dan monster orisinal; gunakan kit rig/animasi yang dapat dipakai ulang tanpa meniru model game lain.

## Prinsip enemy design

- Setiap region mempunyai kombinasi peran **melee pressure, ranged/poke, guard/tank, mobile/control**. Encounter campuran memberi alasan berganti senjata, mengatur posisi, dash/parry atau memanfaatkan stagger; tidak semua monster harus memiliki setiap mekanik.
- Serangan yang bisa di-parry ditandai wind-up dan SFX yang konsisten. Serangan berat/area dengan tanda merah-oranye/bentuk berbeda harus dash/positioning; warna bukan satu-satunya indikator. Grimoire/Bow atau senjata tanpa parry punya alternatif evade/stagger, tidak terkunci class.
- Common memberi 1–3 pola; elite memakai rig dasar dengan 1 variasi dan telegraph jelas. Jangan sekadar memperbesar HP. Common rendah tidak menjadi damage sponge saat pemain kembali dengan gear bagus.
- Reward personal: material lore-fit dan EXP/mastery; quest item wajib guaranteed, drop tambahan RNG yang tidak memblokir cerita. Tier loot bukan stat final. Optional boss hadiah kosmetik/blueprint alternatif, tidak memaksa grind.
- Telegraph berdasar animasi/siluet, audio cue, dan marker area; jangan mengenalkan serangan dari luar kamera tanpa tanda. AI berhenti di batas aman, leash balik, tidak mengejar sampai safe zone.
- Tidak ada monster manusia yang menggunakan visual gore. Dunia mencekam memakai skeletal creature/construct dan kabut, bukan eksplisit brutal. Enemy silhouettes tetap readable pada mobile, dan VFX tidak menutupi timing.

## W01 Luminara Coast — Saltwind Shore

**Ekologi:** gangguan pasang dan resonansi membangunkan fauna pesisir serta construct penjaga arsip. Palette sand/teal/bronze. Encounter pertama menyenangkan dan mudah dipahami.

| ID / monster | Peran / penampilan | Gaya serang dan counter | Drop / habitat |
|---|---|---|---|
| E101 **Sandscuttler** | Melee fauna, kepiting fantasi seukuran pinggang dengan cangkang oval pasir, penjepit teal asimetris, mata kecil bercahaya | Mengangkat capit lalu tebas pendek; setelah miss perut terbuka; parry capit atau strafe | Shell chip, copper trace; Saltwind Shore |
| E102 **Brine Wisp** | Ranged elemental, gumpalan air biru dengan 3 serpih garam melayang dan inti amber | Mengumpulkan air ke inti, menembak 1–2 bolt; animasi cast berhenti ketika terkena stagger; side dash/projectile deflect bila skill mendukung | Brine mote, tideglass dust; Fishing Cove / D01 |
| E103 **Reefbound Marauder** | Guard construct, humanoid batu koral ringkas, helm kerang dan bilah jangkar kecil, pelat dada berlapis | Blok frontal, sweep tertelegraf dan follow-up lambat. Heavy untuk mengikis poise atau serang sisi setelah sweep | Coral plate, driftwood core; Broken Pier / D01 |
| E104 **Skimfin** | Mobile, ikan amfibi fantasi dengan sirip lebar dan kaki berselaput, biru-hijau, garis quartz di ekor | Lompatan rendah dan dash berbelok satu kali; telegraph ekor menekuk; dash keluar hitbox lalu punish ketika mendarat | Fin fiber, dried salt; tide pools (later) |
| EL101 **Breakwater Brute** | Elite marauder berlapis batu karang, jangkar kecil, lentera dada retak | Charge singkat pantai → pukul tanah berlingkar; core terbuka setelah charge miss atau heavy stagger. Tidak kebal dari belakang | Breakwater seal; coastal outcrop (later) |

**Encounter mix:** Sandscuttler + Wisp mengenalkan prioritas target; shield Marauder + Wisp meminta flank/counter. E104 memperkaya tempo tanpa DPS check. W01 D01 memakai E101–103, boss Tidebound Sentinel.

## W02 Eldermarch — Goldleaf Fields

**Ekologi:** jalur berulang membuat road constructs kehilangan patroli dan fauna terdistorsi, criminal opportunists memanfaatkan kargo tanpa membuat semua warga musuh. Palette ochre/maroon/green.

| ID / monster | Peran / penampilan | Gaya serang dan counter | Drop / habitat |
|---|---|---|---|
| E201 **Thistle Hare** | Mobile fauna, kelinci bertanduk ranting, bulu emas-hijau, kaki belakang panjang, silhouette cekung | Lompat silang dengan wind-up telinga menunduk; lompatan kedua hanya jika target tetap di depan; punish saat landing | Thistle fiber; ladang |
| E202 **Waylost Bandit** | Melee humanoid fantasi, scarf marun, coat usang, pedang pendek dan peta palsu; menyerah/lari saat defeat, tanpa visual gore | Feint sekali lalu tebas dua hit, blok sederhana; parry hit kedua atau backstep | Stolen cargo tag, coin pouch; road camp |
| E203 **Dustling** | Ranged elemental, debu berputar dengan potongan rambu dan inti bone-yellow | Debu mengerucut sebelum bolt pasir; meninggalkan satu debuff slow singkat bertanda; interrupt cast | Dustglass; jembatan |
| E204 **Roadbarrow Automaton** | Guard, cart-shaped construct berkaki empat, roda kayu dan plat logam, glyph kompas | Dorongan lurus tertelegraf, berputar lambat, vulnerable di sisi roda setelah berhenti | Iron scrap; trade road |
| EL201 **Misguided Caravan Guard** | Elite construct pelindung caravan berjas kain panjang dan shield besar, badge patah | Stance guard, shove bertelegraph, 2-hit retaliate; pecahkan poise lewat heavy/counter atau punish rear | Road guard seal; camp |

**Mix:** guard + Dustling perlu expose; bandit + hare mobile pressure dengan horizon terbuka. D02 enemy signage/patrol, bukan 10 wave yang identik.

## W03 Sylvanreach — Moonfern Wood

**Ekologi:** daya akar tersedot; makhluk pelindung hutan mengalami overload. Kemenangan melepaskan resonansi dari construct/spirit, tidak merusak seluruh hutan. Palette leaf green, ochre, lavender.

| ID / monster | Peran / penampilan | Gaya serang dan counter | Drop / habitat |
|---|---|---|---|
| E301 **Mossling** | Melee plant spirit, bulat seperti akar berjalan dengan lengan ranting, mata bening dan lumut tebal | Menggulung lengan lalu jab, dua swing lambat; dapat diparry, stagger rendah | Moss fiber; forest roots |
| E302 **Thornback Boar** | Guard/charger fauna, tubuh pendek berlapis duri daun, moncong kayu, kaki kokoh | Menggesek tanah sebelum charge garis; gagal charge membuka sisi tubuh; dash tegak lurus | Thorn bristle; wood clearing |
| E303 **Spore Sprite** | Ranged/control, jamur melayang dengan tudung lavender, partikel titik kecil | Memuntahkan spora melengkung, AOE kecil terlihat pada tanah; core terbuka saat cast | Spore pearl; Moonfern Falls |
| E304 **Canopy Weaver** | Mobile flanking, serangga berkaki empat mirip daun, sayap semi-transparan, abdomen amber | Melompat dari tunggul rendah, tanda bayangan di tanah sebelum landing, satu web slow singkat; interrupt atau dash keluar area | Leaf silk; canopy path |
| EL301 **Rootbound Stalker** | Elite Mossling tinggi ramping, akar spiral di punggung, satu mata cyan, claws kayu | Menghilang di balik akar yang terlihat lalu lunge tertelegraf; setelah missed lunge akar tersangkut dan dapat dihukum | Root seal, heartbark; Singing Stones |

**Mix:** Thornback membuka formasi, Mossling menekan, Sprite memaksa bergerak. Jangan kombinasikan banyak slow dan charge sekaligus. D03 merilis gema akar, berbeda dari fauna normal.

## W04 Ironpeak — Cinderstep Pass

**Ekologi:** konstruksi rel/forge kelebihan energi dan fauna batu bereaksi pada panas. Palette slate, copper, ember orange, frost white.

| ID / monster | Peran / penampilan | Gaya serang dan counter | Drop / habitat |
|---|---|---|---|
| E401 **Slatecrawler** | Melee, reptil fantasi rendah dengan lempeng batu biru, cakar tembaga dan kristal kecil | Claw dua hit, gulung batu singkat; perut terlihat setelah roll miss. Parry claw | Slate scale; ore shelf |
| E402 **Cinder Wisp** | Ranged, inti ember mengambang dibingkai pecahan arang, bara membentuk cincin | Charge orange glow → bolt api, satu ember patch bertanda; stagger saat ring terbuka | Cinder dust; vent |
| E403 **Rusted Hauler** | Guard construct berbentuk pengangkut ore, dua lengan piston, punggung bak logam | Angkat piston, overhead slam, arm guard; heavy stagger atau punish sendi samping | Rusted cog, iron ore; tram |
| E404 **Frostmantle Skater** | Mobile, kadal salju bersirip seperti papan seluncur, ekor kristal frost | Slide lurus dengan garis frost, belok pendek lalu berhenti; dash lateral dan punish setelah skid | Frost scale; pass |
| EL401 **Emberhide Ram** | Elite fauna, tanduk tembaga seperti lingkaran, bulu kelabu, garis panas sepanjang punggung | Triple stomp bertanda, charge ring pendek, stun saat membentur pillar; hindari charge tanpa wajib exploit | Ember seal; ridge |

**Mix:** ranged wisp menekan dari belakang hauler, skater membuka posisi. Jangan spawn melintasi jurang mematikan. D04 construct berkaitan dengan kontrak kristal.

## W06 Mournbone Reach — Cairnback Basin

**Ekologi:** gelombang gema lama membuat sisa rekaman dan penjaga memorial termanifestasi sebagai construct. Tidak setiap wujud adalah jiwa yang hidup; visual mencekam tanpa gore, skeleton fantasi, lentera rusak, siluet kabut. Palette charcoal, dull violet, amber.

| ID / monster | Peran / penampilan | Gaya serang dan counter | Drop / habitat |
|---|---|---|---|
| E601 **Ash Mote** | Ranged echo, gumpalan abu seperti kain compang, dua ember kecil, inti kristal retak | Tangan/kabut mengumpul sebelum bolt slow; interrupt cast atau dash tegak lurus | Ashmoss, echo dust; causeway |
| E602 **Mourning Hound** | Mobile fauna/echo, anjing fantasi kurus dari stone-bone plates, mane abu, lentera kecil di leher | Menunduk sebelum lunge, follow-up menggigit jika target dekat, stagger saat landing. Tidak ada jumpscare spawn | Fossil resin; Mourner's Walk |
| E603 **Husk Lantern** | Guard construct berkerudung, rangka kayu, lentera dada bronze dan shield papan nama | Shield saat lentera terang, sweep dengan tongkat; core terbuka ketika menjatuhkan shield setelah serang | Lantern glass; basin |
| E604 **Cairnwing** | Melee/mobile, makhluk bersayap pendek menyerupai fragmen pari tulang fantasi, tiga panel rusuk seperti kipas | Menutup sayap → kipasan energi setengah lingkaran; mendarat dan claw satu kali. Shadow marker sebelum dive rendah | Cairn shard; ribs overlook |
| EL601 **Bonewake Custodian** | Elite Husk Lantern dengan rangka batu dari rusuk Cairnback, lentera ganda di bahu | Pulse lantai berbentuk lingkaran, sweep bertanda, debuff echo mark singkat; deactivate lamp stun setelah miss; telegraph lebih dahulu | Echo seal; Ossuary Spire |

**Mix:** Husk dan Mote membangun ketegangan dari cahaya yang terlihat, Hound menguji timing. Visibility tetap cukup jelas. D06 pertarungan construct yang menahan nama-nama.

## W07 Aeralis Archipelago — Driftgarden

**Ekologi:** anchor kehilangan keseimbangan membuat makhluk angin gelisah dan alat kebun mengamuk. Musuh tampak ringan, craft-like, bukan demon. Palette sky blue, sage, pale gold.

| ID / monster | Peran / penampilan | Gaya serang dan counter | Drop / habitat |
|---|---|---|---|
| E701 **Cloudray** | Mobile fauna, pari langit kecil berbadan kapas dan sirip biru berbintang, mengambang rendah | Menukik pada tanda bayangan, sapuan sirip, berhenti sebentar. Tidak mengejar target melewati pagar | Cloud cotton; Sunmeadow |
| E702 **Gale Sprite** | Ranged elemental, pusaran angin dengan scarf seperti pita dan inti emas | Memutar pita → blade air satu arah, cone knockback ringan tanpa mendorong jatuh map; interrupt cast | Windglass; sky meadow |
| E703 **Vineglider** | Melee/control, creature berkaki ramping seperti seedpod hijau dengan sayap daun, dua akar tangan | Lash dua hit, root patch kecil tertelegraph; parry lash atau dash ke sisi | Sunleaf fiber; Driftgarden |
| E704 **Anchor Crablet** | Guard, construct kepiting dari kayu putih dan gears kain, carried counterweight shell | Menjatuhkan counterweight, block sementara, core terlihat dari belakang | Anchor pin; causeway |
| EL701 **Drift Sentinel** | Elite anchor construct torso bulat, tiga layar mini dan foot-weight | Rotating sweep berbentuk arc, pull ringan ke center dengan safe gap, recovery panjang setelah weight jatuh | Drift seal; outer garden |

**Mix:** Cloudray dan Vineglider memberi mobile pressure, Sprite mendesak reposisi. Guardrail dan respawn aman. D07 pertarungan di platform lebar, bukan platformer wajib.

## W08 Tempest Crown — Thunderwalk Ridges

**Ekologi:** relay cuaca overload, memanifestasikan scout dan protector yang tak mampu membuang daya. Palette storm blue, copper, gold/cyan.

| ID / monster | Peran / penampilan | Gaya serang dan counter | Drop / habitat |
|---|---|---|---|
| E801 **Static Mote** | Ranged lightning, orb celah putih-biru dengan cincin tembaga kecil | Mengumpulkan pendar lalu menembak zigzag terprediksi; tidak flash layar penuh; stagger saat charging | Static dust; ridge |
| E802 **Boltwing** | Mobile, burung fantasi seperti layang-layang metal ringan, sayap bercorak conductor, ekor panjang | Menukik dengan shadow circle besar, dua talon swipe; punish saat landing | Storm silk; sheltered ridge |
| E803 **Shielded Relay Golem** | Guard, construct batu gelap dengan panel isolator putih, conductor di bahu | Menyalakan shield, slam setelah 1 detik wind-up; side/rear atau heavy poise, exposed core | Copper coil; broken relay |
| E804 **Rainveil Strider** | Melee/control, empat kaki panjang, body mirip hood kaca hujan, spear-like forelimb | Jab jarak sedang, sweep terarah, meninggalkan rain mark sementara tanpa blind visual; parry jab | Rainstone; steps |
| EL801 **Thunderclad** | Elite golem dengan twin conductor shoulder dan cape kain isolator, silhouette lebar | Charge pulse → dua circle ground marker, dash keluar hitbox lalu punish overload; guard breaks after heavy | Tempest seal; Broken Conductor |

**Mix:** Golem + Mote lane pressure, Strider melee, Boltwing flank. Cooldown hazard kilat tidak tumpang tindih dengan attack boss secara tidak adil.

## W05 Skyglass Vale — Echo Terraces (final)

**Ekologi:** Atlas melahirkan construct perbatasan yang memakai teknik pengaturan rute Avarn. Sebagian pernah jadi penjaga observatorium, bukan semua jahat. Palette pearl, midnight violet, pale gold, cyan.

| ID / monster | Peran / penampilan | Gaya serang dan counter | Drop / habitat |
|---|---|---|---|
| E501 **Echo Sentry** | Melee construct humanoid ramping, armor kaca matte, tiga ring compass kecil dan visor satu garis | Dua tebasan arc terpisah; telegraph ring berputar sebelum dash. Parry tebasan, dash ke luar jalur serangan | Echo alloy; terrace |
| E502 **Prism Mote** | Ranged, kristal prism bersegi dengan orbit tiga lens, inti cyan | Split bolt dua arah dengan ruang aman; indikator arah tetap terlihat; interrupt core charge | Skyglass shard; lens station |
| E503 **Lost Atlas Construct** | Guard, torso batu putih persegi, empat armillary panel, core emas | Front shield, rectangular slam, rear core terbuka ketika shield turun | Atlas cog; bridge |
| E504 **Horizon Lancer** | Mobile/range melee, guardian kecil dengan spear segmented glass, mantle ring, sepatu floating | Thrust terukur, phase step pendek terlihat lewat marker tujuan, punish sesudah dua gerakan | Star quartz; observatory approach |
| EL501 **Mirror Keeper** | Elite Sentry dengan dua mirror plate dan halo retak, weapon pivot di siku | Parry-able cross slash, satu delayed afterimage telegraph jelas; setelah combo refleksi padam dan core exposed. Tidak ada frame-perfect requirement | Mirror seal; Echo Bridge |

**Mix:** Sentry + Prism Mote, Lancer + construct. Final area menguji materi yang sudah diajarkan lintas wilayah; tidak memperkenalkan mekanik mendadak yang tidak punya counter.

## Spawn groups & difficulty draft

- Low band: 1–2 common; medium: 2–3 campuran; elite pocket: 1 elite + 0–1 common; field boss instance/pocket soloable. Jangan isi seluruh map dengan musuh berdekatan.
- P1 gunakan 3 encounter pocket W01, 3 common (E101–103), satu D01 boss. Satu dummy tutorial dan mini-boss arena reuse common/elite rig terpilih; bukan daftar musuh baru.
- Waktu perkiraan saat playtest: common ~6–15 detik sesuai build, elite ~30–75 detik, dungeon boss ~2–5 menit first clear setelah belajar pola; final ~5–8 menit termasuk transisi fase. Ini target tuning, bukan angka pasti; tidak memperpanjang pertarungan hanya dengan HP.
- NPC story/quest target statis dapat diperiksa setelah clear atau lewat alternatif jalan singkat. Hindari objective "kalahkan 50 monster"; gunakan encounter desain 1–3 kelompok yang punya tujuan. Guild jobs optional tetap menawarkan farming.
- Solo friendly: musuh dan boss skala dengan party; no simultaneous two-person switch; loot personal. Telegraph dibaca dengan kamera biasa tanpa wajib lock-on.
- **Postgame:** rematch mode lebih sulit memakai pola tambahan yang direuse; bukan membuat semua region wajib reset. Field boss bisa dimainkan pada difficulty normal dan quest route dapat mengitarinya.
