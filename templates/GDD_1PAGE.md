# 1-Page Game Design Document (`GDD_1PAGE.md`)

> Kunci dalam 10% waktu pertama sebelum greyboxing.

## 1. Identity & Scope Lock
- **Title:** `<Judul Game>`
- **Engine / Target:** `<Unity WebGL / Godot Web / HTML5 Three.js>` (WebGL-first)
- **Theme Twist:** `<Interpretasi unik tema jam dalam 1 kalimat>`
- **1-Sentence Hook:** `<Alasan player langsung ingin main lagi>`

## 2. Core Loop (30–180 Detik)
1. **Goal:** `<Tujuan instan tanpa teks panjang>`
2. **Core Action:** `<Mekanik utama>`
3. **Risk-Reward:** `<Eskalasi & konsekuensi cepat>`
4. **Reset:** `<Transisi instan ke ronde berikutnya>`

## 3. Controls & Implicit Tutorial (30 Detik)
| Aksi | Input | Feel |
| :--- | :--- | :--- |
| Move / Aim | `WASD` / `Mouse` | Latency `< 50ms` |
| Primary Action | `Space` / `LMB` | Coyote time + input buffer |
| Instant Restart | `R` | Zero loading |
| Pause | `Esc` | Mute / volume |

## 4. Non-Goals (Anti-Scope Creep)
- Tidak ada cutscene panjang, inventory kompleks, atau multiplayer sebelum core loop terasa seru.

## 5. Juice & WebGL Ship Checklist
- [ ] Hitstop (`30–60ms`), micro screen shake, partikel impact, tweened UI
- [ ] Tutorial implisit 30 detik (zero wall of text)
- [ ] Build WebGL + cover image + kontrol siap `T-2 jam` sebelum deadline

## 6. Manual Audio Event Hooks (DAW Stems)
> Audio final dibuat manual di DAW (`48kHz / 24-bit WAV` -> OGG/MP3 untuk WebGL).

| Event ID | Trigger | Kategori | Catatan |
| :--- | :--- | :--- | :--- |
| `sfx_action` | Primary action | `[SFX]` | Pitch random `±5%` |
| `sfx_hit` | Impact / damage | `[SFX]` | Sync hitstop |
| `bgm_main` | Gameplay loop | `[BGM]` | Seamless loop |
