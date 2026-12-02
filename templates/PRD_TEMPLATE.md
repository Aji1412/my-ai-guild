# PRD Template — Product & Hackathon Specification

> Gunakan `normal mode` saat mengisi PRD agar konteks bisnis, persona, dan acceptance criteria terbaca jernih.

## 1. Ringkasan Eksekutif
- **Nama Produk / Misi:** `<Nama Produk>`
- **Hunter Utama:** `hunter-web-uiux` | `hunter-agentic-ai` | `guild-master`
- **Mode:** `[ ] UI/UX Competition (Double Diamond)` | `[ ] Hackathon 24–48h` | `[ ] Production App`
- **Target Repo (Dungeon):** `<owner/repo>`

## 2. Masalah, Persona & Value Proposition
- **Persona Utama:** `<Siapa pengguna, konteks penggunaan, perangkat utama>`
- **Pain Point Terukur:** `<Hambatan nyata yang diselesaikan>`
- **Value Proposition:** `<Solusi inti + keunggulan pembeda>`

## 3. Vertical WOW Slice & Scope
- **Fitur Bintang (End-to-End):** `<Alur input -> proses -> output paling berdampak>`
- **Must-Have (P0):** `<Daftar fitur wajib>`
- **Non-Goals / Cut List:** `<Fitur yang sengaja ditolak agar scope tidak melebar>`

## 4. UI States & Design System Contract
- **Design Tokens:** Wajib mengacu pada `shared/brand_tokens.json` (minimum WCAG AA `4.5:1`).
- **4 States Wajib:**
  - [ ] `happy` — data lengkap & CTA jelas
  - [ ] `empty` — onboarding / sample data trigger
  - [ ] `loading` — skeleton / progress tanpa layout shift
  - [ ] `error` — pesan manusiawi + aksi retry

## 5. Acceptance Criteria & Demo Flow (3 Menit)
- [ ] Zero console error & responsif desktop + mobile (`360px+`).
- [ ] Alur demo 3 menit: Hook (40s) -> Live WOW Slice (90s) -> Impact & Next Step (50s).
