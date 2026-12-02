# PRD — Hackathon & UI/UX Competition

> Duplikasi template ini ke `02-web-uiux/<nama-proyek>/PRD_HACKATHON.md` sebelum menulis kode atau membuat wireframe.

## 1. Mode & Target
- **Project Name:** `<Nama Produk>`
- **Mode:** `[ ] UI/UX Competition (Double Diamond)` | `[ ] Hackathon 24–48h (Vertical WOW Slice)`
- **Event / Deadline:** `<Nama Lomba> — <YYYY-MM-DD HH:MM>`
- **Design Tokens:** `shared/brand_tokens.json` (minimum kontras WCAG AA)

## 2. Problem, Persona & Value Prop
- **Target Persona:** `<Siapa pengguna utama dan konteksnya?>`
- **Core Pain Point:** `<Masalah spesifik dan terukur>`
- **Value Proposition (1 Kalimat):** `<Solusi utama + keunggulan pembeda>`

## 3. Vertical WOW Slice (Fitur Bintang)
> Bangun 1 alur end-to-end paling mengesankan sebelum menyentuh halaman auth/settings.

- **WOW Feature:** `<Contoh: Agentic tool-calling UI / live 3D preview / real-time analytics>`
- **Input -> Process -> Output:** `<Alur data nyata dari aksi user hingga hasil visual>`
- **Non-Goals (Cut List):** `<Fitur yang sengaja ditunda pasca-hackathon>`

## 4. Information Architecture & UI States
Pastikan setiap layar utama mencakup 4 state wajib:
- [ ] **Happy State:** Data lengkap, CTA jelas, hierarki visual tegas.
- [ ] **Empty State:** Panduan langkah pertama / sample data trigger.
- [ ] **Loading State:** Skeleton / progress feedback tanpa layout shift.
- [ ] **Error State:** Pesan manusiawi + tombol retry yang berfungsi.

## 5. Architecture & Token Alignment
- **Stack:** `<Next.js / Vite + React / Vanilla HTML-CSS-JS>`
- **Layer Separation:** `tokens` (`shared/brand_tokens.json`) -> `components` -> `services/api`
- **Accessibility:** Keyboard navigation, focus ring terlihat, rasio kontras >= `4.5:1` teks normal.

## 6. Pre-Demo QA & 3-Minute Pitch Flow
- [ ] Zero console error & zero broken asset pada desktop + mobile.
- [ ] **0:00–0:40 (Hook & Problem):** Cerita nyata + angka/pain point.
- [ ] **0:40–2:10 (Live WOW Demo):** Jalankan skenario utama tanpa slide bertele-tele.
- [ ] **2:10–3:00 (Impact & Scalability):** Bukti usability (SUS / task completion) & rencana ekspansi.
