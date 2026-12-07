#!/usr/bin/env python3
"""Makarov Blueprint Scaffolder (0-token deterministic utility).

Generates a pre-filled Skill or MCP blueprint from `templates/SKILL_BLUEPRINT.md`
or `templates/MCP_BLUEPRINT.md` so no skill or MCP is ever built without a foundation.

Usage:
    python3 scripts/makarov/scaffold_blueprint.py skill <name> --owner <member> --out <path.md>
    python3 scripts/makarov/scaffold_blueprint.py mcp <name> --members <m1,m2> --runtime <rust|python|ts> --out <path.md>
"""

from __future__ import annotations

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VALID_MEMBERS = {"makarov", "erza", "jellal", "wendy", "gray", "juvia"}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Scaffold a foundation-backed Skill or MCP blueprint.")
    sub = parser.add_subparsers(dest="kind", required=True)

    p_skill = sub.add_parser("skill", help="Create a Skill blueprint from SKILL_BLUEPRINT.md")
    p_skill.add_argument("name", help="Skill name in kebab-case")
    p_skill.add_argument("--owner", required=True, choices=sorted(VALID_MEMBERS), help="Assigned Fairy Tail member")
    p_skill.add_argument("--out", required=True, help="Output markdown blueprint path")

    p_mcp = sub.add_parser("mcp", help="Create an MCP blueprint from MCP_BLUEPRINT.md")
    p_mcp.add_argument("name", help="MCP server name in kebab-case")
    p_mcp.add_argument("--members", required=True, help="Comma-separated allowed Fairy Tail members (e.g. jellal,gray)")
    p_mcp.add_argument("--runtime", default="rust", choices=["rust", "python", "ts"], help="Target runtime (default: rust)")
    p_mcp.add_argument("--out", required=True, help="Output markdown blueprint path")

    return parser.parse_args()


def main() -> None:
    args = parse_args()
    out_path = Path(args.out).expanduser().resolve()

    if args.kind == "skill":
        tpl = (ROOT / "templates" / "SKILL_BLUEPRINT.md").read_text(encoding="utf-8")
        content = (
            tpl.replace("<nama-skill-kebab-case>", args.name)
            .replace("<nama-skill>", args.name)
            .replace("<makarov | erza | jellal | wendy | gray | juvia>", args.owner)
        )
    else:
        members = [m.strip() for m in args.members.split(",") if m.strip()]
        invalid = [m for m in members if m not in VALID_MEMBERS]
        if invalid:
            raise SystemExit(f"Error: unknown Fairy Tail member(s): {', '.join(invalid)}")

        tpl = (ROOT / "templates" / "MCP_BLUEPRINT.md").read_text(encoding="utf-8")
        runtime_map = {
            "rust": "[x] Rust (fast, low-RAM, stdio binary)",
            "python": "[x] Python (FastMCP)",
            "ts": "[x] TypeScript (MCP SDK)",
        }
        content = (
            tpl.replace("<nama-mcp>", args.name)
            .replace('<mis. ["gray"] atau ["jellal"]>', str(members).replace("'", '"'))
        )
        for key, checked in runtime_map.items():
            if args.runtime == key:
                content = content.replace(checked.replace("[x]", "[ ]"), checked)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(content, encoding="utf-8")
    print(f"[makarov] Scaffolded {args.kind} blueprint -> {out_path}")


if __name__ == "__main__":
    main()
