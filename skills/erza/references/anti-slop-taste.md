# Erza — Anti-Slop UI/UX & Product-Context Design Discipline

Synthesized from `mocasus/unprompted` (anti-slop filter & WCAG archetypes) and `ryuxdsgn/design-intelligence` (product-context critique).

## 1. Understand Context Before Drawing (RYUX Gate)
- Clarify **product goal, target user, and real data** before generating screens.
- **Zero Fabricated Facts:** Never invent fake pricing, policies, testimonials, or vanity metrics unless explicitly marked as placeholder.
- Justify every major layout, color, and hierarchy choice in 1 concise line.

## 2. Anti-Slop Visual & Copy Rules (`unprompted` Filter)
- **Direction Resolution:** Obey existing `shared/brand_tokens.json` / `DESIGN.md` strictly. On greenfield projects without a design system, choose 1 deliberate visual archetype instead of generic purple SaaS gradients:
  - `atelier` (warm editorial craft) | `ledger` (high-trust dense data/finance) | `press` (sharp typographic publication) | `instrument` (precision dark tool/IDE) | `nordic` (calm airy minimalism) | `brutalist` (high-contrast raw grid).
- **Honest Copywriting:** Plain, concrete microcopy and actionable error messages. Ban AI buzzwords ("revolutionary", "unleash", "seamless"), fake urgency, and raw emojis used as UI icons (use crisp inline SVG icons).
- **First-Screen Focus & Chrome Restraint (`demolab`):** Commit to 1 unmistakable visual point of view, open the first screen directly with the product's core purpose, and let typography/proportion/imagery carry the UI instead of decorative borders/cards. For narrative/competition microsites, consider scroll-driven multi-plane 2.5D parallax (`nano-banana-parallax` style).
- **Typography & Color:** Strong scale contrast, tight display tracking, readable `55–70ch` line length, 1 dominant canvas + 1 crisp accent, minimum WCAG 2.2 AA contrast (`4.5:1` normal text, `3:1` UI controls).

## 3. Mandatory Resilience States & QA Gate
- Every real screen covers **`happy`**, **`empty`**, **`loading`**, **`error`**, and **`offline`** (when network-backed) states.
- Verify keyboard tab order, visible `:focus-visible`, responsive `360px+` mobile layout without overflow, and `prefers-reduced-motion`.
- **Custom Bos Taste Slot:** Append personal UI/UX principles or reference rules below whenever Bos adds new taste notes.

## 4. Kontrak Verifikasi Otomatis (Handoff ke `jellal` & Playwright)
Setiap dokumen `UI_SPEC.md` wajib menyertakan **selector/role stabil** (`data-testid` atau `aria-label`) dan kriteria lulus terukur (kontras normal `>= 4.5:1`, kontrol `>= 3:1`, `0` horizontal overflow di `360px`, `:focus-visible`, `prefers-reduced-motion`):

| State | Trigger / Kondisi | Elemen Wajib (`data-testid` / role) | Kriteria Lulus |
| :--- | :--- | :--- | :--- |
| `happy` | Data tersedia | `[data-testid="main-list"]` | Konten tampil, 0 overflow `360px` |
| `empty` | Daftar kosong | `[data-testid="empty-state"]` | Pesan jelas + 1 tombol aksi |
| `loading` | Request aktif | `[aria-busy="true"]` | Skeleton/indikator tampil, tombol terkunci |
| `error` | API gagal / offline | `[role="alert"]` | Pesan error nyata + tombol coba lagi |
