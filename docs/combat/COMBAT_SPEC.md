# Combat prototype specification

[Combat index](README.md) · [Weapons](../items/WEAPON_CATALOG.md) · [AI](AI_SPEC.md) · [Tuning JSON](../../data/combat/prototype.json)

**Usulan tuning P0, bukan frame data final.** Sword dan Grimoire saja. Semua weapon P=100 sebagai unit balancing. Setiap timing, angka HP, damage, resource dan key binding harus diuji dengan avatar aktual, bukan dijanjikan sebelum playtest.

## Input dan kamera
| Aksi | PC usulan | Touch/controller |
|---|---|---|
| Move / aim | WASD / mouse, third person; shift-lock-like camera otomasi saat combat, toggle saat eksplorasi | stick virtual / right stick |
| Light / Heavy | LMB / RMB | dua aksi terpisah |
| Guard/parry atau ward | F hold/tap sesuai weapon | context defense |
| Dodge/dash | Shift + arah (ground), bila arah kosong backstep; sprint hold Ctrl saat di luar combat | dodge/sprint context |
| Lock-on | Q toggle, pilih target sah | lock toggle |
| Skill 1–3 / Ultimate | 1,2,3 / R | empat tombol |
| Interact / inventory / journal | E / I / J | context, menu |
| Wings | G deploy; Space ascend, Ctrl descend, Shift boost airborne | flight context |

Input dapat dikonfigurasi; jangan Shift-lock dan dash rebut tombol. Input mode state yang berwenang menangani prioritas input; saat cinematic, dialogue atau mount/flight, hanya izin context actions. Seluruh game dapat dimainkan tanpa lock-on. Grimoire menggunakan ward/evade, tidak mendapat physical parry; Sword menahan guard ringan/precision parry. Skill Ward memakai Focus dan cooldown yang sama, bukan tombol gratis tambahan.

## State dan pipeline
- Grounded Free → Windup → Active → Recovery → Free; Block/Parry, Dodge, Casting, Staggered, Dead, Interacting, Cinematic, Mounted/Flying (later) sebagai states eksklusif sesuai action rules. Satu action ID; combo queue satu input dengan expiry; tidak ada state lock permanen.
- Cancel hanya di window yang didefinisikan. Default tidak cancel active; dodge cancel recovery akhir bila sah; stagger/death/cutscene/travel invalidate timer dan hitbox, clear input buffer, restore control. Perfect parry terhadap parryable move menginterupsi musuh dan membuka finite punish.
- Client menampilkan anticipation dan visual responsif, server validasi action, equipped ID, stamina/Focus, time/range/LOS/hit registry/cooldown, applies damage, posture and rune proc; render client dari event validated. One strike/target per action, kecuali explicit multi-hit definition. Server tidak menerima arbitrary target/damage. Jangan menciptakan hitbox part permanen per swing.
- Damage hipotesis = P × coefficient × defense factor; formula defense dan bonus cap [Equipment](../items/EQUIPMENT_AND_LOOT.md). P=100 adalah unit angka tuning, bisa dikalikan satu scalar global setelah uji. No rune effect changes base animation/move coefficients.
- Posture terpisah HP, serangan heavy dan perfect parry lebih efektif; meter turun di luar pressure; break hanya sekali per window, musuh tidak perma-stun. Unblockable cue bentuk+audio; dodge menjamin alternatif tanpa parry.
- Sprint/dash bukan teleport; periksa dinding/ledges/zone. Latency compensation bounded, jangan percaya waktu dari client tanpa envelope. Hitstop dan slow-mo hanya feedback lokal, tidak mengubah waktu server atau pemain lain. 

## Move sheet P0
Per-move fields: ActionId, supportedWeapon, input, state, startup, active, recovery, buffer/cancel gate, hitbox type & relative anchors, coeff, resource, posture delta, flags (parryable/blockable), hit count cap, range, LOS, marker names, animation asset ref (later), SFX/VFX cue (later). Semua phase diukur dari animasi final tetapi server tetap authority.
- Sword chain empat hit sesuai katalog, 2.5 detik total. Tuning awal timeline per-hit 0.60/0.60/0.60/0.70 s dengan startup 0.18–0.27, active 0.12–0.14, recovery sisanya. Heavy 1.25P, slower. Guard hold drain on validated impact; tap opens finite parry. Heavy/guard break bukan spammable stun. Skill, ult catalog menjadi card lengkap saat implementasi masing-masing; jangan membuat semua skill P0 sekaligus.
- Grimoire free basic chain, Focus max100, regen10/s setelah1.2s bebas paid cast, tiga default spell dari [Grimoire](../items/GRIMOIRE.md). Ward via slot skill; no physical parry. Projectile ray/sweep; no duplicate direct hit. 
- Universal dodge target 0.12s startup, 0.18s iframe, 0.27s recovery, cooldown 0.75s, stamina18; direction grounded validated. Perfect dodge feedback if threat genuinely misses in iframe, no double damage/counter grant.
- Sword parry tap 0.18s active window, 0.30s recovery if miss, cooldown 0.65s; guard damage mitigation only if legal direction, no permanent guard. Timing values are prototype assumptions.
- Ultimate gauge only from verified combat actions; no free charging against friendly target, no rune proc on ultimate. Cinematic ultimate: camera/FX local, readable telegraph, return smoothly. No guaranteed damage just because camera plays, no forcing party cameras. Target may evade if allowed by actual action. 

## Game feel pass
1. Neutral graybox dummy: capture hit/contact marker, foot placement, anticipation/recovery. Add short local hitstop 40–70ms hypothesis, impact SFX, reaction, subtle shake; camera options.
2. Test hit whiff/LOS/walls/death/interrupt/reconnect; repeated input, low fps and two clients. Validate visual hit frame against server damage log.
3. One common E101 + B01-style punish window: win via dodge or parry, without rune; mage has space after telegraph. Tune fail feedback, stamina and hit recovery.
4. Only after feel approved, implement modular Fire/Water test and one additional weapon adapter placeholder (not new full weapon scope), then P1.
