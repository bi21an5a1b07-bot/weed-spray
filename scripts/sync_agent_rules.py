#!/usr/bin/env python3
"""Generate Cursor/Claude rule adapters from shared `.agents/rules/` sources.

Shared rules live under `.agents/rules/*.md` with YAML frontmatter:

- ``description``: short rule summary (string, or folded ``>-`` block)
- ``globs``: list of path globs (Cursor ``globs``, Claude ``paths``)
- ``alwaysApply``: Cursor always-apply flag (Claude ignores)

This script writes:

- ``.cursor/rules/<name>.mdc`` — Cursor project rules
- ``.claude/rules/<name>.md`` — Claude Code project rules

Skills and agents are **not** copied: vendor trees symlink to
``.agents/skills`` and ``.agents/agents``.
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SHARED = REPO_ROOT / ".agents" / "rules"
DEFAULT_CURSOR = REPO_ROOT / ".cursor" / "rules"
DEFAULT_CLAUDE = REPO_ROOT / ".claude" / "rules"


@dataclass(frozen=True)
class SharedRule:
    """One shared rule parsed from `.agents/rules/<name>.md`.

    Attributes:
        name: Stem of the source filename (adapter basename).
        description: Frontmatter description shown to tools.
        globs: Path globs for path-scoped attachment.
        always_apply: Whether Cursor should always attach the rule.
        body: Markdown body after the frontmatter.
    """

    name: str
    description: str
    globs: list[str]
    always_apply: bool
    body: str


def _parse_frontmatter(block: str) -> dict[str, object]:
    """Parse the limited YAML subset used by shared rules.

    Supports ``key: value``, ``key: >-`` folded blocks, ``key:`` + indented
    list items, and ``key: true|false``.

    Args:
        block: Text between the opening and closing ``---`` markers.

    Returns:
        Mapping of frontmatter keys to values.

    Raises:
        ValueError: On unsupported or malformed frontmatter.
    """
    meta: dict[str, object] = {}
    lines = block.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.strip().startswith("#"):
            i += 1
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line!r}")
        key, _, rest = line.partition(":")
        key = key.strip()
        rest = rest.strip()
        if rest == ">-":
            folded: list[str] = []
            i += 1
            while i < len(lines) and (lines[i].startswith("  ") or lines[i] == ""):
                folded.append(lines[i][2:] if lines[i].startswith("  ") else "")
                i += 1
            meta[key] = " ".join(part for part in folded if part != "").strip()
            continue
        if rest == "":
            items: list[str] = []
            i += 1
            while i < len(lines) and lines[i].startswith("  - "):
                items.append(lines[i][4:].strip())
                i += 1
            meta[key] = items
            continue
        if rest in {"true", "false"}:
            meta[key] = rest == "true"
        elif rest == "[]":
            meta[key] = []
        else:
            meta[key] = rest
        i += 1
    return meta


def parse_shared_rule(path: Path) -> SharedRule:
    """Parse a shared rule markdown file into a SharedRule.

    Args:
        path: Path to `.agents/rules/<name>.md`.

    Returns:
        Parsed SharedRule.

    Raises:
        ValueError: If the file has no YAML frontmatter or missing description.
    """
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        raise ValueError(f"{path}: missing YAML frontmatter")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise ValueError(f"{path}: unterminated YAML frontmatter")
    meta = _parse_frontmatter(parts[1])
    description = meta.get("description")
    if not description or not isinstance(description, str):
        raise ValueError(f"{path}: description is required")
    raw_globs = meta.get("globs", [])
    if raw_globs is None:
        globs: list[str] = []
    elif isinstance(raw_globs, str):
        globs = [g.strip() for g in raw_globs.split(",") if g.strip()]
    elif isinstance(raw_globs, list):
        globs = [str(g).strip() for g in raw_globs if str(g).strip()]
    else:
        raise ValueError(f"{path}: globs must be a list or comma string")
    always = bool(meta.get("alwaysApply", False))
    body = parts[2].lstrip("\n")
    if not body.endswith("\n"):
        body += "\n"
    return SharedRule(
        name=path.stem,
        description=description.strip(),
        globs=globs,
        always_apply=always,
        body=body,
    )


def _dump_description(description: str) -> str:
    """Render a description field, using folded style when multiline.

    Args:
        description: Rule description text.

    Returns:
        YAML snippet including the trailing newline after the field.
    """
    if "\n" in description or len(description) > 80:
        # Keep folded blocks as a single logical line split for readability.
        words = description.split()
        lines = ["description: >-"]
        current = "  "
        for word in words:
            candidate = f"  {word}" if current == "  " else f"{current} {word}"
            if current != "  " and len(candidate) > 78:
                lines.append(current)
                current = f"  {word}"
            else:
                current = candidate
        if current.strip():
            lines.append(current)
        return "\n".join(lines) + "\n"
    return f"description: {description}\n"


def generate_cursor_rule(rule: SharedRule) -> str:
    """Render a Cursor `.mdc` rule from a shared rule.

    Args:
        rule: Parsed shared rule.

    Returns:
        Full `.mdc` file text.
    """
    parts = ["---\n", _dump_description(rule.description)]
    if rule.globs:
        parts.append(f"globs: {','.join(rule.globs)}\n")
    parts.append(f"alwaysApply: {'true' if rule.always_apply else 'false'}\n")
    parts.append("---\n\n")
    parts.append(rule.body)
    return "".join(parts)


def generate_claude_rule(rule: SharedRule) -> str:
    """Render a Claude Code `.md` rule from a shared rule.

    Args:
        rule: Parsed shared rule.

    Returns:
        Full `.claude/rules/<name>.md` text. Uses ``paths`` instead of ``globs``.
    """
    parts = ["---\n", _dump_description(rule.description)]
    if rule.globs:
        parts.append("paths:\n")
        for glob in rule.globs:
            parts.append(f"  - {glob}\n")
    parts.append("---\n\n")
    parts.append(rule.body)
    return "".join(parts)


def sync_rules(
    *,
    shared_dir: Path,
    cursor_dir: Path,
    claude_dir: Path,
) -> list[Path]:
    """Write Cursor and Claude adapters for every shared rule.

    Args:
        shared_dir: Directory of canonical `.md` rules.
        cursor_dir: Output directory for `.mdc` adapters.
        claude_dir: Output directory for Claude `.md` adapters.

    Returns:
        Paths written, Cursor then Claude per rule, sorted by rule name.

    Raises:
        FileNotFoundError: If ``shared_dir`` does not exist.
    """
    if not shared_dir.is_dir():
        raise FileNotFoundError(f"shared rules directory not found: {shared_dir}")
    cursor_dir.mkdir(parents=True, exist_ok=True)
    claude_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for path in sorted(shared_dir.glob("*.md")):
        if path.name.upper() == "README.MD":
            continue
        rule = parse_shared_rule(path)
        cursor_path = cursor_dir / f"{rule.name}.mdc"
        claude_path = claude_dir / f"{rule.name}.md"
        cursor_path.write_text(generate_cursor_rule(rule), encoding="utf-8")
        claude_path.write_text(generate_claude_rule(rule), encoding="utf-8")
        written.extend([cursor_path, claude_path])
    return written


def main(argv: list[str] | None = None) -> int:
    """CLI entry: regenerate vendor rule adapters from `.agents/rules/`.

    Args:
        argv: Optional argument list (defaults to ``sys.argv[1:]``).

    Returns:
        Process exit code (0 on success).
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--shared",
        type=Path,
        default=DEFAULT_SHARED,
        help="Shared rules directory (default: .agents/rules)",
    )
    parser.add_argument(
        "--cursor",
        type=Path,
        default=DEFAULT_CURSOR,
        help="Cursor rules output (default: .cursor/rules)",
    )
    parser.add_argument(
        "--claude",
        type=Path,
        default=DEFAULT_CLAUDE,
        help="Claude rules output (default: .claude/rules)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit 1 if generated adapters differ from what is on disk",
    )
    args = parser.parse_args(argv)

    if args.check:
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            cursor_tmp = tmp_path / "cursor"
            claude_tmp = tmp_path / "claude"
            sync_rules(
                shared_dir=args.shared,
                cursor_dir=cursor_tmp,
                claude_dir=claude_tmp,
            )
            drift: list[str] = []
            for generated in sorted(cursor_tmp.glob("*.mdc")) + sorted(claude_tmp.glob("*.md")):
                target = (
                    args.cursor / generated.name
                    if generated.parent.name == "cursor"
                    else args.claude / generated.name
                )
                if not target.is_file():
                    drift.append(f"missing: {target}")
                    continue
                if target.read_text(encoding="utf-8") != generated.read_text(encoding="utf-8"):
                    drift.append(f"stale: {target}")
            if drift:
                print("Rule adapters out of sync with .agents/rules:", file=sys.stderr)
                for item in drift:
                    print(f"  {item}", file=sys.stderr)
                print("Run: uv run python scripts/sync_agent_rules.py", file=sys.stderr)
                return 1
            print("Rule adapters are in sync.")
            return 0

    written = sync_rules(
        shared_dir=args.shared,
        cursor_dir=args.cursor,
        claude_dir=args.claude,
    )
    for path in written:
        print(path.relative_to(REPO_ROOT) if path.is_relative_to(REPO_ROOT) else path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
