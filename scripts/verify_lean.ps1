# scripts/verify_lean.ps1 — Cek deterministik Opsi A (salin ke repo Dungeon & sesuaikan blok stack yang aktif)
$ErrorActionPreference = "Stop"

Write-Host "[1/3] Cek Secret & File Berat Nyasar..."
if (Get-Command gitleaks -ErrorAction SilentlyContinue) {
    gitleaks detect --no-git --redact
} else {
    Write-Host "WARN: gitleaks belum terpasang (lewati scan otomatis)."
}

# --- Pilih SATU blok sesuai stack Dungeon ---

# [WEB / THREE.JS / JS]
if (Test-Path "package.json") {
    Write-Host "[2/3] Lint / Syntax Check JS..."
    Get-ChildItem -Path "src" -Filter "*.js" -Recurse -ErrorAction SilentlyContinue | ForEach-Object {
        node --check $_.FullName
    }
    if (Test-Path "tests/smoke.spec.mjs") {
        Write-Host "[3/3] Smoke Check Runtime (Playwright)..."
        node tests/smoke.spec.mjs
    }
}

# [RUST / CLI / BEVY / MCP]
if (Test-Path "Cargo.toml") {
    Write-Host "[2/3] Cargo QA Gate..."
    cargo fmt --check
    cargo clippy -- -D warnings
    cargo test
}

# [JAVA / MAVEN]
if (Test-Path "pom.xml") {
    Write-Host "[2/3] Maven Test..."
    mvn -q test
}

Write-Host "VERIFIED: Semua check aktif lolos."
