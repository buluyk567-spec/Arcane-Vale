# Field boss movesets — 8 encounter opsional

[Standar moveset & simbol defense](BOSS_COMBAT_SYSTEM.md) · [Dossier, arena, reward](BOSS_ENCOUNTERS.md) · [Dungeon boss](BOSS_MOVESETS_DUNGEON.md) · [Scene naratif](../story/BOSS_STORY_SCENES.md)

Field boss berada di encounter pocket Adventure yang jelas, optional, leash/reset aman; tidak menghalangi main story, tidak mengejar ke SAFE. Pertarungan dua fase, default threshold 50%. Semua timing detik draft S/A/R; CD. P = parry/guard fisik legal; G = guard directional bila didukung tanpa parry; U = positional escape, bukan guard/parry fisik; N = utility/recovery tanpa damage. Tanpa auto i-frame dash. Semua creature nonvillain ditenangkan/dipurifikasi sesuai dossier, bukan dieksekusi.

## FB01 — Saltwind Behemoth (W01)

**Style:** turtle bruiser yang membawa massa tubuh ke depan, lawan tidak harus mengitari seluruh arena. Berbeda dari Sentinel, Behemoth memakai forelimb/shell dan rush pendek sebagai ancaman, tidak cast pilar. **AI:** dekat sisi pilih fin sweep, target depan medium pilih rush, target terlalu jauh tetap di pantai/leash; shell turn hanya fase II. Tidak meluncur ke laut atau mengejar lewat air. Setiap rush berakhir dalam recovery perut/sisi.

**Fase I:** 100–50%, limb dan ombak. **Fase II:** <=50%, shell bergeser setelah charge; cahaya coral melemah, sisi/perut accessible lebih lama; bukan damage immunity.

| ID / Skill | Fase & kondisi AI | Hit shape & defense | S/A/R; CD | Visual gerakan, VFX, SFX | Cara menghindar & punish |
|---|---|---|---|---|---|
| FB01-01 Saltfin Sweep | I–II; target di sisi depan | Cone pendek mengikuti forelimb P | 0.95/0.32/1.05; 4 | Kaki besar mengangkat, leher mundur, cangkang miring ringan; sirip menyapu pasir, arc air dan pasir kecil, splash berat | Keluar sisi sweep atau parry sirip; hit bahu saat kaki turun |
| FB01-02 Wave Rush | I–II; target medium lurus, lane valid | Corridor badan sepanjang rush U | 1.30/0.85/1.6; 7 | Kepala masuk sedikit, kedua foreleg menekan, coral berkedip, mark lane chevron; punggung melaju rendah dengan ombak teal, bunyi air membelah | Dash tegak lurus keluar lane; rem di endpoint, perut/sisi terbuka |
| FB01-03 Brine Surge | I–II; target medium/far sepanjang pantai | Pendek wave strip dari sirip G | 1.1/0.65/1.15; 6 | Forelimb mengaduk pasir, mata amber menyempit; crest air seperti prisma rendah meluncur, salt spray dan heavy slosh | Pindah sisi strip, jangan mengejar crest; punish kepala rendah |
| FB01-04 Shell Turn | II; pemain dekat sisi shell; max satu rotation | Rotational arc setengah tubuh (bukan spin full 360) U | 1.35/0.50/1.45; 8 | Kaki kanan menancap, shell miring, coral menyala di sisi yang berputar; arc hatch di lantai, pasir tersapu dan groan cangkang | Keluar setengah arc menuju sisi aman; kepala/sisi turun sesudah putar |
| FB01-05 Overextended Shore | I–II; setelah Rush/turn; N | Vulnerability window N | 0.25/1.8/0.40; gated | Kaki depan merosot ke pasir, shell terangkat sedikit, coral glow padam sebagian, napas berat dan tetes air | Punish sisi/perut, tidak perlu hit underside kecil; nonlethal subdual setelah HP habis |

**Signature:** Wave Rush → Overextended Shore; Brine Surge memaksa pindah sisi sebelum rush baru. Tidak menumpuk ombak dengan shell turn.

## FB02 — Thresh, the Runaway Harvester (W02)

**Style:** lane sweeper mesin panen berkaki kayu, jarang memilih duel; roda sabit menjadi kompas arah. **AI:** bergerak di jalur panen pre-defined collision-safe; pilih wheel scythe close, hay volley medium, loop charge bila jalur kosong. Putaran hanya saat Select/telegraph, no tracking tajam. Fase II roda jam pada endpoint, tidak berputar tanpa recovery.

**I:** 100–50%, harvest cycle. **II:** <=50%, mekanisme mulai macet, charge lebih pendek dengan rem panjang; gear terbuka. No persistent crops obstacle.

| ID / Skill | Fase & kondisi AI | Hit shape & defense | S/A/R; CD | Visual gerakan, VFX, SFX | Cara menghindar & punish |
|---|---|---|---|---|---|
| FB02-01 Thresh Wheel | I–II; target sisi wheel | Swept wheel scythe half arc P | 0.92/0.42/1.0; 4 | Kaki kayu lock, axle condong, roda tembaga turun; arc seperti gigi roda bergaris, jerami beterbangan, ratchet clatter | Keluar arc atau parry kontak sabit legal; attack chassis saat roda naik |
| FB02-02 Hay Volley | I–II; medium, target di lahan terbuka | Tiga lob kecil berurutan/terpisah mark; G, satu hit per lob | 1.15/1.65/1.05; 6 | Scoop menekuk, bundle jerami melambung, tiga shadow circle muncul sejak tell lalu solid sesuai urutan; chaff ringan, bunyi husk pop | Berjalan di sela disk; target tidak dikejar oleh lob; serang saat scoop kosong |
| FB02-03 Harvest Loop Charge | I–II; lane legal, target ahead | Lurus corridor badan U | 1.30/0.80/1.50; 7 | Lampu arah seperti panah, empat kaki turun bergantian, roda terkunci lurus; jejak garis tanah dan dust trail, bell kereta dan axle rumble | Keluar lane tegak lurus; ritme rem panjang, sisi chassis dapat dipukul |
| FB02-04 Jammed Repeater | II; target dekat setelah charge recovery | Satu reverse half sweep P | 1.10/0.30/1.55; 9 | Wheel tersendat, gear bergerak balik satu putaran, badan bergoyang; spark tembaga dan jerami, clack-clack lalu scrape | Tunggu arah panah putaran, parry atau keluar sisi; roda berhenti setelah satu sweep |
| FB02-05 Gear Seize | II; sesudah charge atau repeater, N | Exposed gear recovery N | 0.30/2.15/0.45; gated | Harvester berlutut, penutup gear bergeser, axle bergetar tanpa hit; uap kecil, tik jam lalu hening | Punish gear/chassis, tidak perlu skill spesifik; mekanisme normal reset sendiri |

**Signature:** Charge → Gear Seize; tidak double-charge selama gear macet. Perilaku terprogram, tidak counter pemain secara adaptif.

## FB03 — Thorncrown Stag (W03)

**Style:** nimble spirit skirmisher, banyak step menyamping, dua kaki depan mengangkat tanda lunge, antler/ekor secondary motion. Berbeda dari Colossus yang mengendalikan terrain, Stag menekan lewat gerak pendek beruntun. **AI:** menjaga jarak medium, circle target hanya sebelum commit; memilih tine sweep close, charge straight medium, leaf volley jika jauh dan LOS. Fase II chain lunge maksimal 2, tidak mengejar tanpa recovery.

**I:** antler, charge, leaf shard. **II:** duri rontok kosmetik, shoulder lebih ringan, short two-hit lunges. Stag berhenti dekat grove pada kekalahan, tidak respawn pasangannya.

| ID / Skill | Fase & kondisi AI | Hit shape & defense | S/A/R; CD | Visual gerakan, VFX, SFX | Cara menghindar & punish |
|---|---|---|---|---|---|
| FB03-01 Antler Brush | I–II; target close front/flank | Swept antlers P | 0.68/0.23/0.85; 3.5 | Kepala menoleh, leher menarik, kaki depan cross-step, tanduk menyapu; petal putih dan daun tipis, bunyi ranting lembut | Keluar arc kepala atau parry tanduk saat kontak; punish shoulder |
| FB03-02 Grove Charge | I–II; medium sejajar lane | Straight charge corridor U | 1.05/0.7/1.3; 6 | Kaki depan mengais tanah, antler menunduk, glyph hoof lane; berlari lurus dengan petal trail dan gallop | Keluar lane ke sisi; Stag berhenti dan berbalik pelan, hit tubuh |
| FB03-03 Leaf Shard Volley | I–II; jauh, pemain visible | Fan tiga projectile, satu wave hit index (maksimal satu hit per target) G | 0.95/0.60/0.85; 5 | Antlers buka dan berkilau, tiga garis fan; daun violet berbentuk diamond low-poly meluncur, flutter dan swish ringan | Ambil celah antar-fan, atau keluar fan; jangan memaksa ranged duel, boss mendekat lagi |
| FB03-04 Twin Lunge | II; target medium, dua endpoint legal | Dua short lunges (physical antler P) @ A+0.10/+0.85, arah kedua ditandai sejak awal | 0.8/1.1/1.5; 8 | Kepala menunduk, kaki depan spring, badan landing ringan lalu mengganti lead leg; petal arc dua bentuk, dua foot thuds | Parry pertama interupsi atau dash di luar kedua corridor; tidak relock setelah landing pertama |
| FB03-05 Shed Thorns | I→II; threshold sekali | Transisi kosmetik N | 0.35/1.25/0.6; gated | Stag menggeleng, duri lepas sebagai kelopak jatuh yang tidak damage, violet glow melemah, bunyi ranting dan napas | Player bebas bergerak; tunggu tell penuh untuk lunge berikutnya |

**Signature:** lunge pertama menguji arah, kedua sudah telegraphed; setelah dua lunge kaki depan mendarat dan leher rendah selama recovery. Tidak ada spore patch atau akar pengikat seperti B03.

## FB04 — Rimehorn, the Ironclad Ram (W04)

**Style:** momentum charger yang berat, konflik utama membaca arah tanduk dan rem, bukan heat lane Furnace. Kaki pendek menapak keras, shoulder armor bergeser, wool/frost secondary. **AI:** jika medium dan pemain sejajar, charge; jika dekat gunakan horn hook/stomp. Pilih endpoint arena valid; tidak menciptakan ice slide yang menghilangkan kontrol pemain. Fase II pelat frost lepas, charge lebih singkat dan quick feint fair; max satu lanjutan sebelum recovery.

**I:** charge, stomp, hook. **II:** lebih lincah tetapi masih heavy momentum; selip rem dan bahu exposed.

| ID / Skill | Fase & kondisi AI | Hit shape & defense | S/A/R; CD | Visual gerakan, VFX, SFX | Cara menghindar & punish |
|---|---|---|---|---|---|
| FB04-01 Iron Horn Hook | I–II; target close ke samping kepala | Hook arc dari tanduk P | 0.85/0.25/0.95; 4 | Kepala turun ke satu sisi, leher memutar dan kaki depan menapak, tanduk mengait naik; arc frost tipis, clink besi + grunt | Parry tanduk legal atau keluar arc; shoulder terbuka setelah hook |
| FB04-02 Rime Stomp | I–II; target close di kaki | Disk radius pendek U | 1.18/0.30/1.25; 5.5 | Kedua kaki depan mengangkat, wool dan plate mengembang lalu jatuh; shard es kecil dan ring outline hatch, dentum salju | Keluar radius; punish saat kepala di bawah |
| FB04-03 Mountain Charge | I–II; target medium, straight lane | Broad corridor horns/body U | 1.4/0.85/1.65; 7 | Kaki depan mengais, tanduk menunduk, frost mengalir ke ujung, mark lane penuh; powder snow trail dan hoof rumble | Dash tegak lurus ke luar lane, tidak menembus tubuh; rem panjang, bahu exposed |
| FB04-04 Breaking Frost Rush | II; setelah stance reset, lane lebih pendek | Short corridor U | 1.05/0.60/1.7; 8 | Pelat lepas, Rimehorn membuat satu langkah mundur yang terlihat, lalu menukik menggesek lantai; ice chip dan trail arah, bunyi tanduk gesek batu | Jangan tertipu langkah mundur; lihat lane final, keluar sisi; boss terselip rem dan berhenti |
| FB04-05 Frost Shell Shed | I→II; threshold sekali | Transition N (shard decoration only) | 0.4/1.2/0.65; gated | Bahu bergetar, pelat frost terlepas menjadi mesh kecil pudar, reveal wool biru dan copper seams, suara es retak | Bebas reposition, tidak menerima damage dari serpihan; full tell sebelum rush |

**Signature:** Charge → long skid recovery; II Rush → shoulder window. Tidak memberi stun loop atau collision knockback ke tepi.

## FB06 — Cairnback's Last Vigil (W06)

**Style:** terrain guardian berkaki empat, body rendah dengan cangkang-panel bergerak, menggunakan massa dan shockwave lantai, bukan suara seperti Bell-Eater. **AI:** menjaga batas memorial pocket, pilih clamp jika target depan dekat, wing sweep jika flank valid, stomp jika target berkumpul close. Fase II menandai dua lane bergantian; lantern turun. **Cairnback asli tetap prop kerangka statis**, tidak hidup atau bergerak.

**I:** stomp, clamp, shell sweep. **II:** lantern flicker dan alternating shockwave lane; vulnerability pada crown/lantern yang turun ke melee range; normal body hurtbox tetap valid.

| ID / Skill | Fase & kondisi AI | Hit shape & defense | S/A/R; CD | Visual gerakan, VFX, SFX | Cara menghindar & punish |
|---|---|---|---|---|---|
| FB06-01 Vigil Stomp | I–II; target di sekitar kaki | Ring band shockwave dengan notch, U | 1.30/0.55/1.35; 6 | Kaki batu depan mengangkat, lantern eye condong, batu menghentak; pita ring kelabu-amber ber-outline, debu tipis dan thud stone | Keluar ring/ke notch, masuk saat kaki diam; tidak ada damage hanya karena berdiri dekat |
| FB06-02 Shell Panel Clamp | I–II; target depan | Kelopak panel menutup ke depan, wedge U | 1.35/0.30/1.6; 7 | Dua lempeng crown membuka seperti rahang batu (bukan tulang hidup), kaki depan lock; wedge hatch jelas, debu batu dan clack berlapis | Dash di luar wedge; panel tertahan setengah terbuka, punish lantern |
| FB06-03 Shell Wing Sweep | I–II; target flank sesuai arah | Swept panel arc P | 1.0/0.33/1.1; 4.5 | Body berputar perlahan, shell wing terangkat dan menyapu, kaki belakang menekuk; arc stone-lavender, chip kecil tanpa gore, abrasive scrape | Parry kontak panel legal atau keluar jangkauan; crown crack terlihat |
| FB06-04 Memorial Shock Lanes | II; dua lane terbuka, alternate | Dua lane ground shock sesuai tell; U | 1.25/1.50/1.55; 9 | Lantern melintas ke kiri/kanan, panel menyentuh lantai, chevron batu pertama solid, kedua dashed; dua ripple retak low-poly, deep rumble dua beat | Berpindah ke gap, tidak ada wave dari kerangka scenic; lantern turun selesai sequence |
| FB06-05 Lantern Vigil | II; setelah clamp/lane atau posture break | Exposed lantern recovery N | 0.25/1.90/0.40; gated | Guardian merunduk dengan empat kaki, lempeng terbuka ke sisi, lentera amber stabil, bunyi kaca kecil lalu hening | Punish body/lantern, tidak wajib membawa item atau interaksi selama combat |

**Signature:** clamp/sweep menguji sisi tubuh; lanes II → Lantern Vigil. Setelah menang, guardian kembali diam menjaga memorial; semua hazard clear.

## FB07 — Aurora Kite (W07)

**Style:** aerial ambush cloudray yang menukik dari bayangan lalu mendarat dan beristirahat. Berbeda dari Windkeeper: tidak ada vortex/anchor control; pemain membaca landing timing. **AI:** saat di udara pilih maksimal satu Dive atau Air Bolt, turun setelah itu. Saat grounded pilih Wing Slaps bila dekat, jika target jauh lepaskan bolt lalu settle. Tidak pergi di atas void; trajectory dan endpoint selalu di teras fenced. Melee punya frequent windows, tidak perlu terbang.

**I:** glide dive, wing slap, bolt. **II:** folded wing hop landing lebih kuat dengan disk dan tepi aman; landing recovery lebih panjang.

| ID / Skill | Fase & kondisi AI | Hit shape & defense | S/A/R; CD | Visual gerakan, VFX, SFX | Cara menghindar & punish |
|---|---|---|---|---|---|
| FB07-01 Sunrise Glide | I–II; low altitude, target medium | Dive corridor + landing shadow, satu hit U | 1.25/0.75/1.55; 7 | Wings membentang pastel lalu melipat tepi, ekor melengkung, shadow outline membesar di jalur; ribbon cahaya lembut, wind rush | Keluar corridor sebelum dive; Kite turun ke posisi yang bisa dipukul, tidak langsung naik lagi |
| FB07-02 Twin Wing Slaps | I–II; grounded & target close | Dua swept wing contacts P @ A+0.1/+0.85 | 0.8/1.15/1.1; 4.5 | Satu sayap terangkat dengan tip gemetar, slap ke lantai lalu sisi kedua tell dari wing tip lain sejak hit pertama; puff awan dan dua flap bass | Parry wing legal menginterupsi atau keluar arc; hit badan setelah sayap jatuh |
| FB07-03 Air Bolt | I–II; medium/far, LOS | Satu orb udara lancar sepanjang lane G | 1.05/0.65/1.10; 5.5 | Body menggembung sedikit, wingtips membentuk bintang, garis lane tipis; bolt pearl-pastel transparan dengan ekor pendek, flute-like gust | Side-step keluar lane, jangan chase bolt; setelah release Kite turun |
| FB07-04 Folded-Wing Landing | II; target dalam arena, disk & safe edge valid | Landing disk, bukan seluruh platform U | 1.45/0.40/1.85; 9 | Wings menutup tubuh seperti kipas, shadow disk dengan outline tepi aman dan panah ke luar; leap pendek lalu landing puff awan berbentuk faceted ring, soft boom | Bergerak keluar disk ke tepi aman sebelum landing; body rendah dan wing masih folded |
| FB07-05 Calm Descent | I–II; sesudah aerial move; grounded recovery | No damage N | 0.40/1.8/0.45; gated | Pinna/corner wings turun, ekor feather mengikuti drag, halo pastel meredup; napas angin lembut | Free melee-range punish, Grimoire tetap dapat hit; tidak menambah attack tanpa recovery |

**Signature:** Dive/Air Bolt → Calm Descent; phase II Folded Landing → long recovery. Tidak menyapu pemain keluar platform, tidak memaksa ranged.

## FB08 — Stormwake Wyvern (W08)

**Style:** predator penjaga badai dengan tekanan ground-first, ekor panjang mengatur flank; sesekali wing dash rendah serta orb terlokalisasi. Beda dari Aurora Kite: mobilitas lurus cepat dan tail reach, bukan dwell tinggi/landing ambush. Beda dari Conductor: listrik dari sayap/ekor, orb satu objek, bukan rangkaian pilar. **AI:** mengutamakan posisi grounded, pivot hanya sebelum tell, ekor jika flank, stomp kalau target close, wing dash jika lane valid; max satu aerial move kemudian settle, orb tidak homing.

**I:** stomp, tail, dash. **II:** copper veins lebih terang, localized orb muncul hanya saat area aman; tidak ada lightning random atau damage dari weather.

| ID / Skill | Fase & kondisi AI | Hit shape & defense | S/A/R; CD | Visual gerakan, VFX, SFX | Cara menghindar & punish |
|---|---|---|---|---|---|
| FB08-01 Ridge Stomp | I–II; target dekat kaki depan | Disk bawah foreclaws U | 1.15/0.28/1.25; 5.5 | Kepala naik, foreclaws terangkat, hind limbs menahan beban; lantai disk hatch dan dust slate, thud dengan crackle kecil | Keluar disk, hit kepala rendah selepas |
| FB08-02 Glass Tail Sweep | I–II; target di flank yang ditandai | Swept tail capsule arc P | 0.95/0.38/1.15; 4.5 | Pinggul memutar, ekor mengeriting lalu whip melintang, copper veins hanya menyala di pangkal; trail kaca tipis dan bunyi whip elektrik | Parry kontak ekor atau keluar arc; Wyvern tidak melanjutkan putaran tanpa tell |
| FB08-03 Stormwake Wing Dash | I–II; medium/far, legal wide lane & endpoint | Straight broad lightning corridor mengikuti badan, satu hit index U | 1.25/0.65/1.50; 7 | Wings mundur, urat tembaga menyala ke ujung, chevron lane tetap; dash rendah dengan sail silhouette dan sparks pooled, rush + crack low | Keluar lane tegak lurus; tidak menembus hitbox; Wyvern mendarat dan sayap menurun |
| FB08-04 Local Thunder Orb | II; target medium, satu orb max, area valid | Orb terlokalisasi di titik tetap, satu marked discharge disk U | 1.30/1.50/1.30; 10 | Wingtip membentuk orb cyan kecil, jatuhkan ke mark; lingkaran hatch sejak awal dengan countdown bentuk segmen, satu tas lightning low-poly dan chime, no homing | Keluar disk sebelum discharge; orb habis setelah satu discharge; boss tidak tambah hazard saat orb aktif |
| FB08-05 Grounded Recovery | I–II; sesudah dash/orb, N | Window N | 0.35/1.8/0.45; gated | Wyvern menunduk, ekor lemas, sayap lipat dan urat copper meredup, bunyi napas dan kerisik kaca | Free melee/ranged punish, no aerial chase; setelah kalah kembali ke roost |

**Signature:** tail/ground stomp → Wing Dash → Grounded Recovery; II Orb berdiri sendiri, jangan menambahkan wide lane sebelum discharge selesai.

## FB05 — The Unwritten Marshal (W05)

**Style:** halberd tactician yang memanipulasi persepsi dan delayed cadence, bukan agresi adaptif Avarn. Armor mirror panels, blank visor, stance seperti petugas yang menutup jalan. **AI:** jaga midrange, thrust saat sejajar, sweep close, long sequence steady. Mirror-step hanya ke glyph valid (tidak teleport tanpa tell). Fase II satu phantom copy visual saja, tidak hitbox, bukan target lock; real body ditandai ikon solid dan armor glow sebelum hit. Tidak membaca input/parry otomatis.

**I:** halberd reach dan mirror-step. **II:** fake afterimage tunggal dan delayed cross cut; jeda lebih tricky tetapi tanda hit asli terukur. Core/visor vulnerability setelah kombo. Tidak mengunci jalan utama atau M14–17.

| ID / Skill | Fase & kondisi AI | Hit shape & defense | S/A/R; CD | Visual gerakan, VFX, SFX | Cara menghindar & punish |
|---|---|---|---|---|---|
| FB05-01 Edict Thrust | I–II; medium, target sejajar | Halberd tip narrow capsule P | 0.90/0.22/0.95; 3.8 | Kaki belakang menahan, shaft ditarik, segmented blade menyatu; icon rectangle cap utuh, ribbon pearl tipis, clack panjang | Keluar sisi line atau parry ujung; hit visor/lengan saat halberd kembali |
| FB05-02 Half-Circle Decree | I–II; target close depan/flank | 180° swept halberd arc P | 0.95/0.32/1.10; 5 | Bahu armor mirror berputar, pinggul pivot, blade membuka segmen; arc lavender, shard visual non-damage, scrape silver | Mundur keluar arc atau pindah belakang legal sebelum commit; punish setelah shaft rendah |
| FB05-03 Three-Seal Sequence | I–II; near/medium, chain legal | 3-hit halberd swipes/thrust P @ A+0.12/+0.95/+2.0 | 0.82/2.25/1.6; 8 | Step maju pendek kanan/kiri, hentakan shaft lalu tahan pose sebelum hit ketiga; dua segel kecil dan ketiga besar menyala bertahap; metal beats dengan pause | Baca delayed ketiga; parry legal menginterupsi atau keluar reach, tidak ada follow-up otomatis |
| FB05-04 Mirror-Step | I–II; destination glyph tersedia, target jauh | Boss reposition N; tidak ada arrival slash otomatis | 1.15/0.50/0.9; 7 | Visor memantulkan glyph tujuan, pelat mirror melipat, ghost outline pudar di start; real body tiba dengan icon solid, bunyi kaca dan step clack | Pindah dari glyph, tetap bisa menyerang setelah arrival; attack berikutnya full tell |
| FB05-05 Delayed Cross Cut | II; setelah mirror recovery dan safe two lanes | Dua cross slash fisik pada arc/line sempit sesuai posisi tubuh, P @ A+0.12/+1.12 | 1.2/1.45/1.7; 10 | Satu phantom translucent outline mengulang pose tanpa hit; real armor menyala solid, halberd tebas silang lalu pause nyata, cross mark solid pada kontak yang benar, denting phantom pelan dan real impact lebih tajam | Fokus body solid, pindah ke gap di luar cross atau parry real hit; decoy tak punya damage/lock-on |
| FB05-06 Blank Visor | II; setelah sequence/cross/posture break | Exposed visor/core recovery N | 0.25/1.90/0.40; gated | Halberd menunduk, armor mirror membuka, visor kehilangan glyph, ghost hilang; low glass hum mereda | Punish body/core, no mandatory heavy/weapon type; lanjut story tanpa field duel bila tidak dipilih |

**Signature:** Mirror-Step → full recovery → Cross Cut, atau Three-Seal → Blank Visor. Bukan clone yang bisa menyerang, tidak ada boss parry otomatis. Avarn tetap satu-satunya final duelist dengan legendary reaction guard dan route dominion tiga fase.
