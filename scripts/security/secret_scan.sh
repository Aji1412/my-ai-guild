#!/usr/bin/env bash
# Scan repository for leaked API keys / secrets before git push (0-token local guard).
# Uses gitleaks when installed; falls back to lightweight ripgrep/grep pattern scan.

set -euo pipefail

if command -v gitleaks >/dev/null 2>&1; then
  echo "[security] Running gitleaks detect..."
  gitleaks detect --source . --config .gitleaks.toml --no-banner
  echo "[security] Gitleaks passed: zero secrets detected."
  exit 0
fi

echo "[security] gitleaks not installed; running fallback secret pattern scan..."
PATTERN='(AIza[0-9A-Za-z_-]{35}|ghp_[0-9A-Za-z]{36}|github_pat_[0-9A-Za-z_]{22,}|sk-[A-Za-z0-9]{20,}|-----BEGIN (RSA|EC|OPENSSH|PRIVATE) KEY-----)'

if command -v rg >/dev/null 2>&1; then
  if rg -n --hidden --glob '!.git/**' --glob '!scripts/security/secret_scan.sh' -e "$PATTERN" .; then
    echo "[security] BLOCKED: potential secret detected! Remove before committing." >&2
    exit 1
  fi
else
  if grep -rnE --exclude-dir=.git --exclude=secret_scan.sh "$PATTERN" .; then
    echo "[security] BLOCKED: potential secret detected! Remove before committing." >&2
    exit 1
  fi
fi

echo "[security] Fallback scan passed: zero secrets detected. (Install gitleaks for full coverage.)"
