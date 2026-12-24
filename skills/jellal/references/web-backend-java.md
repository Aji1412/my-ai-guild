# Web, Backend & Java Engineering

- **Web / Frontend:** Consume Erza's `shared/brand_tokens.json` and UI specs faithfully; zero console errors on desktop + `360px` mobile.
- **Rule of Two:** Any runtime bug occurring twice MUST become a unit test or assertion script (verified via `scripts/verify_lean.ps1`).
- **Backend APIs:** Validate all external input at the boundary, return structured error codes, never expose secrets/tokens.
- **Java:** Use clean package boundaries (`controller` -> `service` -> `repository`), `record` for DTOs, `try-with-resources`, and JUnit tests for core logic.
