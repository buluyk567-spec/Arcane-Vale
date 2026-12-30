# Combat prototype specification

[Combat index](README.md) · [Weapons](../items/WEAPON_CATALOG.md) · [AI](AI_SPEC.md) · [Tuning JSON](../../data/combat/prototype.json)

**Usulan tuning P0, bukan frame data final.** Sword dan Grimoire saja. Semua weapon P=100 sebagai unit balancing. Setiap timing, angka HP, damage, resource dan key binding harus diuji dengan avatar aktual, bukan dijanjikan sebelum playtest.

## Input dan kamera
Default PC lengkap dan mode rules: [Control Map](CONTROL_MAP.md) · [Input binding JSON](../../data/combat/input_bindings.json). **Walk (WASD)** is the default; **Sprint (Left Ctrl + WASD)** is the only faster grounded locomotion mode while exploration state allows it. There is no separate normal run or Alt walk modifier. **Dash (Left Shift)** adalah mobilitas tanpa i-frame otomatis; Tidak ada aksi Dodge atau perfect dodge terpisah; C tidak terikat. Player menghindari serangan melalui dash/spacing yang benar-benar keluar dari hitbox, atau defense weapon yang didukung. Custom combat camera shift-lock-like otomatis saat combat, V toggle saat eksplorasi; Q lock-on opsional. Grimoire tidak mendapat physical parry/guard gratis: ward hanya melalui slot skill aktif. Semua binding masih draft untuk playtest, bukan runtime.

## State dan pipeline
- Grounded Free → Windup → Active → Recovery → Free; Block/Parry, Dash, Casting, Staggered, Dead, Interacting, Cinematic, Mounted/Flying (later) sebagai states eksklusif sesuai action rules. Satu action ID; combo queue satu input dengan expiry; tidak ada state lock permanen.
- Cancel hanya di window yang didefinisikan. Default tidak cancel active; dash hanya boleh cancel recovery akhir bila diizinkan move definition; stagger/death/cutscene/travel invalidate timer dan hitbox, clear input buffer, restore control. Perfect parry terhadap parryable move menginterupsi musuh dan membuka finite punish.
- Client menampilkan anticipation dan visual responsif, server validasi action, equipped ID, stamina/Focus, time/range/LOS/hit registry/cooldown, applies damage, posture and rune proc; render client dari event validated. One strike/target per action, kecuali explicit multi-hit definition. Server tidak menerima arbitrary target/damage. Jangan menciptakan hitbox part permanen per swing.
- Damage hipotesis = P × coefficient × defense factor; formula defense dan bonus cap [Equipment](../items/EQUIPMENT_AND_LOOT.md). P=100 adalah unit angka tuning, bisa dikalikan satu scalar global setelah uji. No rune effect changes base animation/move coefficients.
- Posture terpisah HP, serangan heavy dan perfect parry lebih efektif; meter turun di luar pressure; break hanya sekali per window, musuh tidak perma-stun. Unblockable cue bentuk+audio; dash/spacing menyediakan alternatif tanpa parry; telegraph, jangkauan dan recovery musuh harus bisa direspons tanpa i-frame.
- Sprint/dash bukan teleport; periksa dinding/ledges/zone. Latency compensation bounded, jangan percaya waktu dari client tanpa envelope. Hitstop dan slow-mo hanya feedback lokal, tidak mengubah waktu server atau pemain lain. 

## Move sheet P0
Per-move fields: ActionId, supportedWeapon, input, state, startup, active, recovery, buffer/cancel gate, hitbox type & relative anchors, coeff, resource, posture delta, flags (parryable/blockable), hit count cap, range, LOS, marker names, animation asset ref (later), SFX/VFX cue (later). Semua phase diukur dari animasi final tetapi server tetap authority.
- Sword chain empat hit sesuai katalog, 2.5 detik total. Tuning awal timeline per-hit 0.60/0.60/0.60/0.70 s dengan startup 0.18–0.27, active 0.12–0.14, recovery sisanya. Heavy 1.25P, slower. Guard hold drain on validated impact; tap opens finite parry. Heavy/guard break bukan spammable stun. Skill, ult catalog menjadi card lengkap saat implementasi masing-masing; jangan membuat semua skill P0 sekaligus.
- Grimoire free basic chain, Focus max100, regen10/s setelah1.2s bebas paid cast, tiga default spell dari [Grimoire](../items/GRIMOIRE.md). Ward via slot skill; no physical parry. Projectile ray/sweep; no duplicate direct hit. 
- Universal dash: direction and grounded destination validated; no automatic i-frames. Use the owner's existing dash asset; inspect timing, distance, recovery, cooldown and stamina cost before choosing draft values. Do not transfer the removed dodge tuning or perfect-dodge reward.
- Sword parry tap 0.18s active window, 0.30s recovery if miss, cooldown 0.65s; guard damage mitigation only if legal direction, no permanent guard. Timing values are prototype assumptions.
- Ultimate gauge only from verified combat actions; no free charging against friendly target, no rune proc on ultimate. Cinematic ultimate: camera/FX local, readable telegraph, return smoothly. No guaranteed damage just because camera plays, no forcing party cameras. Target may evade if allowed by actual action. 

## Game feel pass
1. Neutral graybox dummy: capture hit/contact marker, foot placement, anticipation/recovery. Add short local hitstop 40–70ms hypothesis, impact SFX, reaction, subtle shake; camera options.
2. Test hit whiff/LOS/walls/death/interrupt/reconnect; repeated input, low fps and two clients. Validate visual hit frame against server damage log.
3. One common E101 + B01-style punish window: win via dash/spacing or parry, without rune; mage has space after telegraph. Tune fail feedback, stamina and hit recovery.
4. Only after feel approved, implement modular Fire/Water test and one additional weapon adapter placeholder (not new full weapon scope), then P1.
