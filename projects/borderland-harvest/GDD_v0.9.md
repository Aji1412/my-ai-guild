# Game Design Document (GDD) — v0.9 Locked

**Judul Kerja:** *Koperasi Perbatasan* (*Borderland Harvest*)  
**Versi Dokumen:** `v0.9 Locked` (Source of Truth: prototipe Unity `v0.8` + keputusan audit v0.9)  
**Target Usia:** 10–14 Tahun (SD Kelas 5 – SMP Kelas 8)  
**Fokus Edukasi:** Berpikir Kritis (*Critical Thinking*), Pengambilan Perspektif (*Perspective-Taking*), dan Manajemen Sistemik  
**Milestone Utama:** Lomba / showcase **GEMASTIK / KMIPN** (target *vertical slice* demo **5–10 menit**)  
**Tim & Pembagian Peran:** Solo developer utama bersama guild **Fairy Tail** (`makarov` strategi/GDD, `erza` UI/UX uGUI WCAG AA, `jellal` Unity C#/DOTS/URP/QA, `gray` 3D `.glb` diorama & DAW handoff, `wendy` narasi event & dialog pembeli). **Audio final 100% dikerjakan manual oleh Bos di DAW (`48kHz / 24-bit WAV`, nol audio generasi AI).**

---

## 1. Konsep Inti, Visual & Tech Stack Terkunci

### A. Konsep Inti & Nilai Edukasi
Pemain berperan sebagai **Penguasa Koloni Dunia Bawah** yang memimpin rakyatnya bertahan hidup melalui pertanian hibrida di lingkungan keras, lalu menjual hasil panen ke **Desa Manusia** di perbatasan. Konflik utamanya bersifat sistemik: manusia menyimpan prasangka terhadap bangsa iblis, sementara koloni membutuhkan teknologi pertanian manusia (seperti pipa irigasi tetes dan kanopi peneduh) agar kebun mampu bertahan melewati bencana berkala.

Permainan melatih anak usia 10–14 tahun berpikir dalam dua sudut pandang secara bergantian:
1. **Sudut Pandang Pengelola Internal:** Mengatur kas, stok pangan, gaji, tata letak bangunan, jam bangun pekerja, dan kombinasi benih hibrida berdasarkan ramalan iklim 4 harian.
2. **Sudut Pandang Eksternal (*Perspective-Taking*):** Membaca ketakutan, kebutuhan, dan asumsi pembeli manusia agar dapat memilih harga serta taktik negosiasi yang membangun kepercayaan (`VillageTrust`) jangka panjang.

Pada versi `v0.9`, nilai edukasi ini diperkuat oleh dua tambahan utama:
- **1 Baris "Sudut Pandang Pembeli"** pada layar Mini Debrief setelah setiap transaksi agar pemain memahami alasan psikologis di balik reaksi pembeli (diterima, tawar balik, atau ditolak).
- **Log Telemetri Lokal JSON** (`Application.persistentDataPath/telemetry_<sessionId>.json`) yang menyimpan pilihan negosiasi, perubahan `Trust`/`Curiga`, siklus selesai, teknologi terbuka, dan durasi sesi sebagai bahan evaluasi playtest serta bukti riset di hadapan juri GEMASTIK/KMIPN (100% lokal, tanpa PII maupun unggahan cloud).

### B. Genre, Perspektif & Arah Visual
- **Genre:** *Colony Management*, *Resource Hybridization*, dan *Turn-Based Negotiation Simulation*.
- **Perspektif:** **2.5D Top-Down Angled (HD-2D Hybrid)** di atas diorama yang diperluas berukuran **`30m x 22m`** dengan kamera perspektif miring `38°` dan *Field of View* sempit `30` untuk menonjolkan nuansa miniatur.
- **Komposisi Ruang & Orisinalitas Aset (`v0.9`):**
  - Pekerja, tanaman, ikon, dan potret NPC memakai **2D Pixel Art Sprite (*Billboard*)** dengan `Filter Mode: Point`, `Compression: Uncompressed`, `PixelsPerUnit = 32`, dan pivot *Bottom Center* `(0.5, 0.0)`. Pada `v0.9`, seluruh 12 sprite karakter yang semula berasal dari ekstraksi referensi `image_e0d9c8.png` serta placeholder flora/ikon wajib diganti dengan **sprite 2D orisinal** (`32x32` px dunia / `64x64` px potret) menggunakan nama file yang sama agar referensi aset tidak patah.
  - Bangunan kunci (`ColonyHouse`, `Stone_Well`, `HybridLab`, dan `BorderGate`) diganti dari placeholder primitif ke **mesh 3D `.glb` buatan Gray** dengan batas anggaran `< 15.000` tris total diorama, *origin* di alas `(0,0,0)`, transform diterapkan penuh, dan *texel density* selaras dengan tekstur *pixel-art* normal-mapped yang sudah ada.
  - Animasi karakter tetap memakai sistem prosedural (`WorkerAnimationController.cs`) untuk *Idle*, *Walk*, *Watering*, *Harvesting*, dan *Sleeping*.

### C. Tech Stack & Target Platform
- **Game Engine:** **Unity 6.4 (`6000.4.x`)**, bahasa C# (`.NET Standard 2.1`).
- **Render Pipeline (`v0.9`):** Migrasi dari *Built-in RP* ke **Universal Render Pipeline (URP)** untuk bayangan *real-time* sprite 2D, *Global Volume* dengan *Tonemapping* ACES/AgX, dan *Depth of Field (Tilt-Shift)* ringan di tepi layar.
- **Komputasi Paralel:** **DOTS Core** (`Unity.Jobs` + `NativeArray<T>` + *unmanaged blittable structs*, bukan full Entities SubScene) untuk menghindari overhead baking pada skala diorama. Mendukung akselerasi opsional `[BurstCompile]` lewat simbol `HAS_BURST`, serta **wajib menyertakan fallback single-threaded `.Run()`** di dalam `#if UNITY_WEBGL`.
- **UI System (`v0.9`):** Migrasi bertahap dari IMGUI (`OnGUI`) `v0.8` ke **uGUI + TextMeshPro** (`Canvas Scaler` `Scale With Screen Size`, referensi `1920x1080`) menggunakan token **`atelier-borderland`** (`WCAG AA >= 4.5:1`). Fase 1 `v0.9` memigrasikan **Start Screen, HUD, `TradeEventModalUI`, dan `DebriefUI`** terlebih dahulu.
- **Data & Persistensi:** `ScriptableObject` untuk data statis (benih, pekerja, iklim, event dagang, emotikon) ditambah **`JsonUtility` Autosave 1 slot** yang otomatis menyimpan progres tiap fajar dan akhir siklus serta menyediakan tombol *Lanjutkan* pada Start Screen.
- **Target Platform:** **PC Standalone Windows (`.exe`)** sebagai build utama lomba, sembari menjaga kompatibilitas **WebGL** (bebas dependency native yang memblokir build browser).

---

## 2. Alur Permainan & Kontrol (`v0.8` + `v0.9`)

### A. Alur State Lengkap
```text
[START SCREEN] (Diorama 2.5D hidup, Mulai Baru / Lanjutkan / Pengaturan Audio / Keluar)
       │
       ▼
[01_BRIEFING] (Ringkasan iklim 4 hari, sisa hari menuju pergantian iklim, misi hari ini)
       │
       ▼
[02_PREP_SPLICE] (Lab Hibridisasi, Toko Bibit, Inventaris 3 Tab, Rekrut/Dossier, Bangun/Pindah)
       │
       ▼
[03_COLONY_SIM] (Simulasi hari 60 dtk @ 1x; AI pekerja otonom + jalan random;
       │         InboundVisit [!] memicu Soft Pause via TradeEventModalUI;
       │         Bisa ubah prioritas 1-3 & tata letak kecuali Stone_Well)
       ▼
[04_NEGOTIATION] (Outbound Bazaar: pilih stok panen, sasaran pembeli, harga & taktik)
       │
       ▼
[05_CYCLE_DEBRIEF] (Ringkasan panah sebab-akibat + 1 baris "Sudut Pandang Pembeli"
       │            + pembayaran gaji otomatis 5-15g/pekerja)
       ├──► [VICTORY]   (Trust >= 80 DAN [CurrentCycle >= 5 ATAU ≥1 Teknologi Manusia terbuka])
       ├──► [GAME OVER] (Coins < 6, benih 0, gudang 0, semua petak mati/kosong, bantuan darurat habis)
       ▼
[06_NIGHT_SLEEP] (21:00 -> 06:00, default 14 dtk nyata, tombol > Percepat Pagi;
                  Early Riser Kibo & Lina bangun pukul 04:30 -> fajar -> Autosave -> Siklus berikutnya)
```

### B. Kontrol (Mouse-First + Shortcut Keyboard)
| Input | Fase Kebun (`01`–`03`) | Modal Dagang / Bazar / Inventaris |
| :--- | :--- | :--- |
| **Klik Kiri (`LMB`)** | Pilih petak, Lab, Toko Bibit, Rumah, notifikasi `[!]` kanan, atau pindahkan objek saat mode Tata Letak aktif. | Pilih barang, kartu taktik/opsi berpanah (`>`), konfirmasi transaksi. |
| **Klik Kanan (`RMB`)** | Batalkan pilihan / tutup panel aktif. | Batalkan pilihan taktik / tutup modal bila aman. |
| **Tahan `RMB` / `WASD`** | Geser kamera terbatas (*clamped pan*) di area diorama `30m x 22m`. | Nonaktif (layar statis / *soft pause*). |
| **Scroll Wheel** | *Zoom in/out* ringan dalam rentang aman diorama. | *Scroll* daftar stok panen / kandidat. |
| **`Space`** | *Pause* / *Resume* simulasi hari. | Nonaktif saat modal terbuka. |
| **`1` / `2` / `3`** | **Kecepatan simulasi `1x` / `2x` / `3x`** (`v0.9` update; mendukung demo 5–10 menit). | Pintasan pilih opsi/tab. |
| **`I`** | Buka / tutup panel **Inventaris 3 Tab**. | Tutup panel Inventaris bila sedang aktif. |

### C. Pacing & Durasi Demo 5–10 Menit
Nilai waktu dasar tetap dipertahankan sesuai `v0.8`:
- `SimDayDuration = 60f` detik nyata pada kecepatan `1x`.
- `nightDurationSeconds = 14f` detik nyata (dapat diatur `60–180s` di Inspector `GameManager` untuk sesi santai), dilengkapi tombol **`> Percepat Pagi`**.
- `DaysPerClimate = 4` hari per blok iklim.
- Untuk showcase juri 5–10 menit, pemain maupun presenter memakai kecepatan **`2x` / `3x`** dan tombol **`> Percepat Pagi`** sehingga blok iklim *Penyusutan Air* (Hari 5) hingga *Gelombang Panas* (Hari 9) dapat didemokan tanpa memotong kompleksitas sistem.

---

## 3. Sistem Iklim 4 Hari & Siklus Tanaman 2 Hari

### A. Rotasi Iklim Tiap 4 Hari
| Rentang Hari | ID Iklim | Nama Iklim | `EvapRate` | `EnvTemp` | Karakteristik Visual & Taktik |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Hari 1–4** | `DIS_NORMAL` | Cuaca Stabil | `0.6` | `28` | Cahaya emas hangat. Ideal meracik benih hibrida, menata koloni, dan membangun `FoodStock`. |
| **Hari 5–8** | `DIS_WATERDROP` | Penyusutan Air | `2.0` | `32` | Tanah memucat, air sumur menyusut. Utamakan *Kaktus Abu*, pindah petak dekat sumur, atau buka Pipa Irigasi. |
| **Hari 9–12** | `DIS_HEATWAVE` | Gelombang Panas | `1.4` | `55` | Tint jingga-merah & debu panas. Utamakan hibrida *Cabai Bara* atau buka Kanopi Peneduh. |
| **Hari 13+** | *Rotasi* | Kembali ke `DIS_NORMAL` | — | — | Siklus iklim terus berulang setiap 4 hari dengan hitung mundur di HUD kiri atas. |

### B. Tahap Pertumbuhan Tanaman (`PlotController.cs`)
Setiap tanaman memiliki `GrowTimeSeconds = 105f` detik (melambat menjadi `30%` apabila air petak `< 15`):
1. **`Empty`:** Petak kosong siap tanam.
2. **`Seed` (Rasio `< 0.44`, Hari 1):** Menampilkan sprite biji tertanam (`crop_seed_planted.png`). Bila disiram dan air `>= 15` hingga fajar Hari 2, otomatis berkembang menjadi `Sprout`.
3. **`Sprout` (Rasio `0.44–0.80`, Akhir Hari 1 / Hari 2):** Menampilkan tunas (`crop_seedling.png`).
4. **`Mature` (Rasio `>= 0.80`):** Tanaman dewasa mendekati panen.
5. **`ReadyToHarvest`:** Siap dipanen pekerja dan masuk ke Gudang Panen (overflow menjadi `+1 Pangan`).
6. **`Withered`:** Layu apabila `Health <= 0`.

---

## 4. Rumus Matematis Terkunci (Terverifikasi dari DOTS Jobs `v0.8`)

Semua perhitungan menggunakan pembulatan *Half-Up* (`DotsMath.RoundHalfUp`) di dalam namespace `BorderlandHarvest.DOTS`:

### 1. Hibridisasi Benih (`HybridizeSeedJob`)
Untuk setiap atribut utama $x \in \{\text{HeatResist}, \text{DroughtResist}, \text{Appeal}\}$:
$$
x_{\text{hybrid}} = \text{round}\big(0.65 \cdot \max(x_A, x_B) + 0.35 \cdot \min(x_A, x_B)\big)
$$
Sebagai *trade-off* agar tidak ada benih sempurna tanpa biaya:
$$
\text{WaterNeed}_{\text{hybrid}} = \text{round}\left(\frac{\text{WaterNeed}_A + \text{WaterNeed}_B}{2} \times 1.10\right)
$$
*(Skala integer `10–25`, dibagi `10f` per detik saat simulasi).*
$$
\text{Spookiness}_{\text{hybrid}} = \text{round}\big(0.5 \cdot (\text{Spookiness}_A + \text{Spookiness}_B) + 5\big)
$$

### 2. Lingkungan & Kesehatan Petak (`PlotEnvironmentTickJob`)
- **Laju Pengurangan Air (`Drain`):**
$$
\text{Drain} = \text{WaterNeedRate} + \text{EvapRate} \cdot (1 - \text{ShadeBonus}) \cdot \left(1 - \text{clamp}\left(\frac{\text{DroughtResist}}{150}, 0, 0.65\right)\right)
$$
*(Dikurangi `35%` tambahan apabila `TECH_DRIP_PIPE_LV1` sudah aktif).*
- **Stres Kekeringan (`Water < 20`):** $\text{DroughtStress} = (20 - \text{Water}) \times 0.5$.
- **Stres Panas (Koreksi `v0.8`):** $\text{HeatStress} = \max\big(0, \text{EnvTemp} - (\text{HeatResist} + \text{CoolingBonus})\big) \times 0.15$.
- **Kualitas Panen Akhir:** $\text{Quality} = \text{round}(0.6 \cdot \text{Health} + 0.4 \cdot \text{Appeal})$.

### 3. Negosiasi & Kepercayaan (`NegotiationEvalJob` / `MarketTransactionService`)
Satu mesin kalkulasi dipakai oleh `InboundVisit` maupun `OutboundBazaar`:
- $\text{FairPrice} = 20 + \text{round}(\text{Quality} \times 0.5)$
- $\text{Susp}_{\text{eff}} = \max\big(0, \text{Buyer.Suspicion} + 0.4 \cdot \text{Crop.Spookiness} - \text{Tactic.Mitigation}\big)$
- $\text{PriceFactor} = \text{clamp}\left(\frac{\text{FairPrice} - \text{OfferedPrice}}{\text{FairPrice}} \times 60,\; -45,\; +30\right)$
- $S = \text{Buyer.Need} + 0.6 \cdot \text{VillageTrust} - 0.8 \cdot \text{Susp}_{\text{eff}} + \text{PriceFactor} + \text{Tactic.AppealBonus}$

Ambang keputusan:
- $S \ge 55$: **Diterima** (*Accepted*).
- $35 \le S < 55$: **Tawar Balik** (*Counter-Offer*, pembeli meminta potongan `-20%`).
- $S < 35$: **Ditolak** (*Rejected*).
- Memeras harga saat desa krisis ($\text{OfferedPrice} > 1.35 \times \text{FairPrice}$) menurunkan `VillageTrust` dan menaikkan kecurigaan permanen pembeli pada siklus selanjutnya.

---

## 5. Data Master: Benih, Pekerja, Dossier & Ekonomi

### A. 4 Benih Dasar (`SeedSO`)
| ID | Nama | `HeatResist` | `DroughtResist` | `Appeal` | `WaterNeed` | `Spookiness` | Harga (1 / 3) | Catatan |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `SEED_EMBER` | Cabai Bara | 75 | 25 | 40 | 16 | 60 | `10g / 27g` | Juara tahan panas, boros air & seram. |
| `SEED_STONE` | Kaktus Abu | 40 | 80 | 30 | 10 | 35 | `6g / 16g` | Juara tahan kering, sangat irit air. |
| `SEED_MOON` | Melon Pucat | 20 | 25 | 85 | 18 | 10 | `8g / 22g` | Juara pasar & ramah manusia, manja cuaca. |
| `SEED_THORN` | Umbi Tanduk | 55 | 55 | 65 | 12 | 75 | `10g / 27g` | Serba bisa namun sangat memicu curiga. |

### B. 6 Kombinasi Hibrida Deterministik (`Half-Up`)
| Resep Induk (`A + B`) | `HeatResist` | `DroughtResist` | `Appeal` | `WaterNeed` | `Spookiness` | Peran Strategis |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Cabai Bara + Kaktus Abu | 63 | 61 | 37 | 14 | 53 | Bertahan ganda saat kemarau & panas. |
| Cabai Bara + Melon Pucat | 56 | 25 | 69 | 19 | 40 | Kompromi panas + daya tarik pasar (boros air). |
| Cabai Bara + Umbi Tanduk | 68 | 45 | 56 | 15 | 73 | Spesialis panas tinggi, wajib jujur saat negosiasi. |
| Kaktus Abu + Melon Pucat | 33 | 61 | 66 | 15 | 28 | Aman untuk `DIS_WATERDROP` & sangat ramah manusia. |
| Kaktus Abu + Umbi Tanduk | 50 | 71 | 53 | 12 | 60 | Hemat air terbaik dengan daya jual sedang. |
| Melon Pucat + Umbi Tanduk | 43 | 45 | 78 | 17 | 48 | Nilai pasar tinggi, butuh mitigasi rasa curiga ringan. |

### C. 6 Pekerja Unik, Dossier Rekrut & Relasi Sosial (`WorkerSO`)
| ID | Nama | Peran | `Trait` / `Background` | Jam Bangun | Gaji | Relasi Sosial & Sinergi Mood Pagi |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| `WRK_KIBO` | **Kibo** | Starter | `Swift` / `Baker` | **04:30 (Early Riser)** | `7g` | `Friend` Brama (`+4`), `MildRival` Tori (`-3`) |
| `WRK_BRAMA` | **Brama** | Starter | `Steady` / `Desert` | 06:00 | `8g` | `Friend` Kibo (`+4`), `ClosePartner` Gora (`+4`) |
| `WRK_NIRA` | **Nira** | Starter | `Cheery` / `Gardener` | 06:00 | `8g` | `ClosePartner` Lina (`+4`), `Mentor` Tori (`+3`) |
| `WRK_TORI` | **Tori** | Rekrut | `Thrifty` / `Peddler` | 06:00 | `9g` | `Mentor` Nira (`+3`), `MildRival` Kibo (`-3`) |
| `WRK_GORA` | **Gora** | Rekrut | `Hardy` / `Desert` | 06:00 | `10g` | `ClosePartner` Brama (`+4`), `Friend` Lina (`+4`) |
| `WRK_LINA` | **Lina** | Rekrut | `Waterkeeper` / `Gardener` | **04:30 (Early Riser)** | `12g` | `ClosePartner` Nira (`+4`), `Friend` Gora (`+4`) |

**Aturan Hidup Pekerja (`WorkerAI` + `WorkerAnimationController`):**
- **Energi (`0–100`):** Turun saat kerja, otomatis istirahat bila `< 20` hingga `>= 80`.
- **Rasa Lapar (`Hunger 0–100%`):** Dihitung paralel di DOTS (`-1.1/dtk`). Pekerja auto-makan dari `FoodStock` saat `< 35%`. Jika kelaparan (`< 25%`), `Mood` turun `-1.2/dtk` disertai emoticon `Hungry`.
- **Mood & Resign (`0–100`, awal `70`):** Peringatan muncul saat `< 25`. Pekerja resign di akhir siklus **hanya jika `Mood` bertahan `0` selama 1 siklus penuh** setelah peringatan.
- **Fitur `Kenali`:** Membuka Masa Lalu tersembunyi (gratis `1x`/siklus atau `10g`).
- **Jalan Random (`WanderingState`):** Saat senggang, pekerja berjalan santai ke titik acak halaman dan langsung membatalkan wander begitu ada tugas air/panen.
- **Bangun Lebih Pagi (`isEarlyRiser`):** Kibo (`wakeUpProgress = 0.55f`) dan Lina (`0.52f`) bangun pukul `04:30` saat fase `NightSleep` untuk menyiram petak kering sebelum pekerja reguler bangun pukul `06:00`.

### D. Batas Ekonomi & Ekspansi Koloni (`EconomyCaps.cs`)
| Sistem | Min | Maks | Aturan Utama |
| :--- | :---: | :---: | :--- |
| **Kas (`Coins`)** | `0g` | `500g` | Mulai `65g`; kelebihan dipotong cap agar kas terus berputar. |
| **Benih (`SeedInventory`)** | `0` | `12`/jenis (`36` total) | Divalidasi di Toko Bibit dan Lab Hibridisasi. |
| **Gudang Panen (`Warehouse`)** | `0` | `12` panen | Overflow panen otomatis diolah menjadi `+1 Pangan`. |
| **Stok Makanan (`FoodStock`)** | `0` | `20` porsi | Mulai `6`; beli pasar (`+3=15g`, `+6=28g`) atau olah `1 Panen -> +2 Pangan`. |
| **Gaji Siklus (`CycleWage`)** | `5g` | `15g`/pekerja | Dibayar otomatis tiap akhir siklus; gagal bayar → `Mood -30` + emoticon `Angry`. |
| **Biaya Rekrut** | `20g` (`0g` darurat) | `45g` | Dinamis `20 + workers*5` (di-clamp `20..45g`); pemain memilih kandidat dari Dossier. |
| **Rumah Koloni** | `1` (3 slot) | `3` (6 pekerja unik) | Tambah rumah wajib kontrak **Tukang Manusia** (`Trust >= 30`, `55g–85g`, `-1 Pangan`). |
| **Lahan Tanam (`Plots`)** | `6` petak | `12` petak | Tambah lahan wajib kontrak **Tukang Manusia** (`Trust >= 20`, `25g–40g`). |
| **Sumur Batu (`Stone_Well`)** | `1` (Terkunci) | `1` (Terkunci) | Tidak bisa dipindah; hanya Rumah & Lahan yang dapat dipindah via `ColonyPlacementManager`. |

### E. Inventaris 3 Tab (`Inventaris (I)`)
1. **Tab 1 — Biji Dasar:** Menampilkan 4 benih dasar, stok `x/12`, statistik lengkap, tombol `Pilih Tanam` dan `Beli 1`.
2. **Tab 2 — Gabungan Biji / Hibrida:** Menampilkan 6 kombinasi hibrida lengkap dengan resep induk (`A + B`), stok `x/12`, status sudah/belum diracik, stat DOTS, dan pintasan `Racik Resep Ini di Lab`.
3. **Tab 3 — Gudang Panen & Pangan:** Menampilkan stok panen (`Mutu`, `Seram`, `Wajar`), tombol `Olah -> +2 Pangan`, dan status `FoodStock`.

---

## 6. Perdagangan Dua Pintu, Teknologi & Kondisi Menang/Kalah

### A. Pintu 1 — `InboundVisit` (Pedagang Datang ke Koloni)
NPC berjalan pada 2 waypoint lurus ke Gerbang Koloni dan memicu notifikasi `[!]` bertimer (`20–30` detik). Membuka modal memicu *soft pause* (`Time.timeScale = 0f`) tanpa mengubah `CycleState`.

| ID Event | Hari Pemicu | NPC | Inti Dilema | Opsi Utama |
| :--- | :---: | :--- | :--- | :--- |
| `EV_IN_SAMPLE_01` | H1+ (`25s`) | **Sari** (Pedagang Rempah Muda) | Uji kebenaran rumor buah dunia bawah beracun. | Beri 1 sampel gratis (`Trust +15, Curiga -20`) / Jual wajar / Abaikan dulu. |
| `EV_IN_URGENT_02` | H5+ (`20s`) | **Darmo** (Pengepul Desa) | Sumur desa mengering, butuh pangan cepat. | Jual wajar (`Trust +12, Curiga -10`) / Naikkan 1,5x (`Koin +50%, Trust -18, Curiga +25`) / Nanti dulu. |
| `EV_IN_RUMOR_03` | H6+ (`25s`) | **Raka** (Utusan Kepala Desa) | Curiga buah bertanduk/menyala sebagai kutukan. | Jelaskan jujur (`Curiga -18, Trust +10`) / Janji manis (gagal bila mutu `< 70`) / Tolak bicara. |
| `EV_IN_BARTER_04` | H7+ (`30s`, `Trust >= 25`) | **Laras** (Montir Air) | Menawarkan komponen pipa irigasi tetes. | Barter 3 panen tahan panas (`Unlock TECH_DRIP_PIPE_LV1`) / Nanti dulu. |

**Perbaikan Wajib `v0.9`:**
- Event `InboundVisit` **tidak lagi** ditandai selesai saat notifikasi muncul di gerbang (`GameManager.cs` L1197). Status selesai baru dicatat ke `_completedInboundIds` **setelah pemain membuka modal dan memilih aksi**.
- Menambahkan **pool event pedagang berulang Hari 5–12** (darurat kekeringan, pesanan penyejuk gelombang panas, rumor susulan, dan pesanan borongan) agar interaksi tidak kosong saat pemain bermain panjang.

### B. Pintu 2 — `OutboundBazaar` (`04_NEGOTIATION`)
Menggunakan modal & layanan transaksi yang sama (`TradeEventModalUI` + `MarketTransactionService`):
- **`EV_BZ_VILLAGER` (Warga Lapar):** `Need 65`, `Suspicion 25`, multiplier `1.0x` — ideal membangun `Trust` dengan harga wajar.
- **`EV_BZ_MERCHANT` (Pedagang Kritis):** `Need 50`, `Suspicion 55`, multiplier `1.25x` — bayaran tinggi jika jujur menjelaskan fungsi hibrida atau `Trust` sudah kuat.
- **`EV_BZ_ELDER` (Tetua Desa):** `Need 45`, `Suspicion 40`, penjaga gerbang teknologi:
  - **`TECH_DRIP_PIPE_LV1` (Pipa Irigasi Tetes):** `Trust >= 30` (beli `80g` atau barter via Laras) → mengurangi drain air petak `35%`.
  - **`TECH_HEAT_CANOPY_LV1` (Kanopi Peneduh):** `Trust >= 60` (`120g`) → menahan efek `HeatWave` dengan `CoolingBonus`/`ShadeBonus`.

### C. Kondisi Kemenangan & Kekalahan (`v0.9` Locked)
- **Victory (Menang):** `VillageTrust >= 80` **DAN** minimal **salah satu** terpenuhi: `CurrentCycle >= 5` (sudah melewati/masuk minimal 1 blok bencana) **ATAU** minimal 1 teknologi manusia terbuka (`HasDripPipe || HasHeatCanopy`). Aturan ini mencegah kemenangan prematur saat cuaca masih normal (Hari 1–4) sebelum pesan kolaborasi diuji.
- **Game Over (Kalah — Anti-Deadlock):** `Coins < 6 && GetTotalSeedCount() == 0 && Warehouse.Count == 0 && AllPlotsDeadOrEmpty && EmergencyAidUsed`.

---

## 7. Audio Manual DAW & Non-Goals `v0.9`

### A. Disiplin Audio Manual DAW (Zero AI Audio)
Seluruh BGM, AMB, SFX, dan Foley final **dilarang keras** dibuat oleh generator audio AI. Semua stem diproduksi manual oleh Bos di DAW (`48kHz / 24-bit WAV`, target `-16 LUFS` BGM / `-22 LUFS` AMB / `-14 LUFS` SFX) berdasarkan kontrak:
- `Assets/_Project/Audio/audio_cue_sheet.csv` (19 cue lengkap beserta mixer bus `Master/BGM/SFX/AMB`, kondisi trigger, dan format stereo/mono 3D).
- `Assets/_Project/Audio/reaper_markers.csv` (19 region non-overlap siap impor ke REAPER Region Render Matrix).
- Pada `v0.9`, Jellal membangun **`AudioHookBridge`** + **`AudioMixer`** yang melanggan `GameEvents.OnAudioHook` (7 hook `SFX_*` `v0.8` dipertahankan + 12 cue `BGM_*`/`AMB_*`/`SFX_*`/`FOLEY_*` baru).

### B. Daftar *Non-Goals* `v0.9` (Pencegahan *Scope Creep*)
1. Tidak membangun peta jelajah 2.5D kedua untuk Bazar Perbatasan (tetap modal meja dagang terpusat).
2. Tidak bermigrasi ke full *Unity Entities SubScene* ECS (tetap `Unity.Jobs` + `NativeArray<T>`).
3. Tidak memakai *NavMesh* atau pathfinding bebas untuk pekerja maupun pedagang (tetap *Waypoint Graph*).
4. Tidak membuat sprite sheet multi-frame penuh pada `v0.9` (tetap sprite orisinal + animasi prosedural `WorkerAnimationController`).
5. Tidak ada fitur multiplayer daring, cloud save, atau analitik eksternal pihak ketiga (telemetri murni JSON lokal).
6. Tidak menggunakan audio final generasi AI.
