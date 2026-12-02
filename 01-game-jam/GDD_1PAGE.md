# 1-Page Game Design Document (GDD)

> Duplikasi template ini ke folder proyek jam (mis. `01-game-jam/<nama-jam>/GDD_1PAGE.md`) dan kunci dalam 10% waktu pertama.

## 1. Identity & Scope Lock
- **Title:** `<Judul Game>`
- **Jam / Deadline:** `<Nama Jam> — <YYYY-MM-DD HH:MM>`
- **Engine / Target:** `<Unity WebGL / Godot Web / HTML5 Three.js>` (WebGL-first)
- **Theme Twist:** `<Interpretasi unik tema jam dalam 1 kalimat>`
- **1-Sentence Hook:** `<Apa yang membuat player langsung ingin mencoba lagi?>`

## 2. Core Loop (30–180 Detik)
1. **Trigger / Goal:** `<Tujuan instan yang terbaca tanpa teks panjang>`
2. **Action:** `<Mekanik inti yang diulang>`
3. **Feedback / Risk-Reward:** `<Konsekuensi cepat & eskalasi>`
4. **Loop Reset:** `<Transisi instan ke ronde/stage berikutnya>`

## 3. Controls & Implicit Tutorial (30 Detik Pertama)
| Aksi | Input Keyboard / Mouse | Catatan Feel |
| :--- | :--- | :--- |
| Move / Aim | `WASD` / `Mouse` | Input latency `< 50ms` |
| Primary Action | `Space` / `LMB` | Coyote time & input buffer |
| Restart Instan | `R` | Zero loading screen |
| Pause | `Esc` | Mute / volume toggle |

## 4. Escalation & Content Budget (3–5 Stage atau Endless)
- **Stage 1 (Safe Learn):** `<Perkenalkan 1 mekanik tanpa penalti berat>`
- **Stage 2 (Twist):** `<Tambah 1 obstacle / modifier>`
- **Stage 3+ (Mastery):** `<Kombinasi ritme cepat / endless scaling>`

## 5. Non-Goals (Anti-Scope Creep)
- Tidak ada sistem inventory/dialog panjang/cutscene sebelum core loop terasa menyenangkan.
- Tidak ada multiplayer atau save-system kompleks kecuali itu inti tema jam.

## 6. Juice & Polish Checklist (15% Waktu)
- [ ] Hitstop (`30–60ms`) + micro screen shake saat impact
- [ ] Partikel impact + tweened UI feedback
- [ ] Tutorial implisit 30 detik (zero wall of text)
- [ ] Instant Restart (`R`) & Pause (`Esc`)
- [ ] Build WebGL berjalan lancar di browser + cover image + kontrol jelas (`T-2 jam`)

## 7. Manual Audio Event Hooks (DAW Stems)
> Audio final dibuat manual di DAW (`48kHz / 24-bit WAV` -> export OGG/MP3 untuk WebGL).

| Event ID | Trigger | Kategori | Catatan Mixing |
| :--- | :--- | :--- | :--- |
| `sfx_action` | Player primary action | `[SFX]` | Transient tajam, pitch random `±5%` |
| `sfx_hit` | Impact / damage | `[SFX]` | Sync dengan hitstop |
| `sfx_ui_click` | Tombol menu / restart | `[SFX]` | Ringan, tidak menusuk |
| `bgm_main` | Gameplay loop | `[BGM]` | Seamless loop, headroom untuk SFX |
