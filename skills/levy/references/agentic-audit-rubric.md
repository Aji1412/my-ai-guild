# Levy — Rubrik Audit & Koreksi Sistem AI Agentic

Gunakan rubrik ini setiap kali Bos meminta pemeriksaan kesalahan, celah, atau kekurangan pada setup agentic. Jangan menilai tanpa membaca file/konfigurasi nyata.

## Skala Keparahan (Severity)
- **CRITICAL:** Risiko keamanan (secret bocor, eksekusi kode tanpa autentikasi/batas, target tidak sah), kehilangan data, atau pelanggaran aturan non-negotiable guild. Wajib stop & perbaiki dulu.
- **MAJOR:** Loop tak terbatas, kegagalan diam-diam (*silent fail*), tidak ada verifikasi runtime/tes, *trigger collision* parah, drift kontrak antar-agent, atau kebocoran file berat ke `my-ai-guild`.
- **MINOR:** Duplikasi prosa, boros token ringan, inkonsistensi istilah, atau dokumentasi kurang jelas.

## Domain A — Audit Skills, Prompts & Rules
1. **Trigger Collision:** Apakah dua `description` skill memiliki kata kunci pemicu yang tumpang tindih? Apakah batas negatif ("Not for...") eksplisit?
2. **Token & Prosa Bloat:** Apakah `SKILL.md` membengkak (> 80–150 baris) atau memuat tutorial umum yang sudah diketahui model?
3. **Rule Drift & Kontradiksi:** Apakah `AGENTS.md`, `STATE.md`, dan `SKILL.md` saling bertentangan (mis. satu file menunjuk pemilik tugas lama)?
4. **Instruksi Tanpa Bukti:** Apakah ada perintah samar ("pastikan bagus / rapih") yang tidak punya kriteria lulus terukur? Ubah ke checklist/skrip cek.
5. **Portabilitas Lingkungan:** Apakah instruksi mengasumsikan akses terminal/MCP lokal saat berjalan di Gemini Web? Pisahkan catatan lokal vs web.

## Domain B — Audit MCP Server & Tooling
1. **Kelayakan MCP vs CLI:** Apakah tugas ini lebih murah dan stabil memakai CLI standar (`git`, `npm`, `cargo`, `mvn`, `pytest`) dibanding MCP? Jika ya, rekomendasikan CLI-first.
2. **Blueprint & Hak Akses:** Apakah ada `MCP_BLUEPRINT.md` yang disetujui dan `allowedMembers` terdaftar di `registry.json` (`mcpAccessPolicy`)?
3. **Transport & Keamanan Jaringan:**
   - Lokal (Google Antigravity): `stdio` lokal lebih aman daripada membuka port.
   - Gemini Web: hanya remote MCP `https://`. Bridge/tunnel ke MCP lokal berkuasa eksekusi kode (seperti Blender MCP) wajib autentikasi ketat + peringatan risiko eksplisit.
4. **Hygiene `stdio` (khusus Rust/Python/Node MCP):** Apakah `stdout` bersih khusus JSON-RPC dan semua log/debug dikirim ke `stderr`?
5. **Secret & Validasi Input:** Apakah API key/token dibaca dari env/secret manager (bukan hardcoded) dan lolos `secret_scan.sh`/`gitleaks`? Apakah parameter tool divalidasi di boundary dengan skema ketat dan error code jelas?
6. **Least Privilege & Timeouts:** Apakah MCP memiliki timeout, pembatasan path (tidak boleh menulis keluar folder Dungeon), dan mode `read-only` untuk agent auditor?

## Domain C — Audit Pipeline & Handoff
1. **Kontrak Antar-Tahap:** Apakah tiap perpindahan (`freed -> erza -> jellal`, `wendy -> gray -> Bos DAW`) memakai file kontrak terstruktur (`FEATURE_MAP.md`, `UI_SPEC.md`, `brand_tokens.json`, `MOCAP_RETARGET_SPEC.md`, `reaper_markers.csv`), bukan copy-paste log chat panjang?
2. **Stop Gate (`## Check`):** Apakah setiap tahap memiliki cek berhenti otomatis/manusia sebelum lanjut ke tahap berikutnya?
3. **Control-Plane Hygiene:** Apakah ada `node_modules/`, `target/`, `.blend`, `.glb`, `.mp4`, atau dump `01_capture/` yang nyasar ke `my-ai-guild`?
4. **Reproducibility & Parity:** Apakah output akhir bisa direproduksi ulang dari input + skrip (`verify_lean.ps1`/build script) dan lolos *Walk Test* (`AGENTS.md` -> `CONTEXT.md` -> `FEATURE_MAP.md` < 8.000 token)?

## Domain D — Audit Workflow & Loop Agentic
1. **Bounded Loops:** Apakah ada batas `max_steps` (mis. `<= 8` langkah) dan aturan stop setelah 2 error berulang yang sama?
2. **Verifikasi Tertutup (Verification Closure):** Apakah workflow memverifikasi aplikasi hidup/hasil compile/test sebelum menyatakan selesai, atau hanya mengandalkan klaim teks model?
3. **Mock-First & Fallback:** Untuk workflow berbasis API eksternal/LLM, apakah tersedia batas token/input, penanganan error/rate-limit, serta data fallback/mock saat API gagal?
4. **Rule of Two:** Apakah koreksi manual yang sudah terjadi >= 2 kali masih dibiarkan di kepala user/chat, belum diangkat jadi lint/test/skrip cek?
5. **Storage & Quota Awareness:** Apakah workflow menghapus file trace/screenshot/build sementara yang memakan SSD dan menghindari parallel multi-agent berlebihan yang menguras kuota?
