"""Tests for scripts/sync_agent_rules.py — vendor rule adapters from .agents/rules."""

from __future__ import annotations

from pathlib import Path

import pytest
from scripts.sync_agent_rules import (
    generate_claude_rule,
    generate_cursor_rule,
    parse_shared_rule,
    sync_rules,
)


def test_parse_shared_rule_reads_frontmatter_and_body(tmp_path: Path) -> None:
    """Shared rules keep description/globs/alwaysApply plus the markdown body."""
    path = tmp_path / "mission-safety.md"
    path.write_text(
        "---\n"
        "description: Mission safety\n"
        "globs:\n"
        "  - src/weed_spray/backend/**\n"
        "  - tests/**/test_*mission*\n"
        "alwaysApply: false\n"
        "---\n"
        "\n"
        "# Mission\n"
        "\n"
        "- Inject is not confirm.\n",
        encoding="utf-8",
    )

    rule = parse_shared_rule(path)

    assert rule.name == "mission-safety"
    assert rule.description == "Mission safety"
    assert rule.globs == [
        "src/weed_spray/backend/**",
        "tests/**/test_*mission*",
    ]
    assert rule.always_apply is False
    assert "# Mission" in rule.body
    assert "Inject is not confirm." in rule.body


def test_generate_cursor_rule_uses_mdc_globs() -> None:
    """Cursor adapters are .mdc files with comma-joined globs frontmatter."""
    from scripts.sync_agent_rules import SharedRule

    rule = SharedRule(
        name="mission-safety",
        description="Mission safety",
        globs=["src/**", "tests/**"],
        always_apply=False,
        body="# Mission\n\n- Inject is not confirm.\n",
    )

    text = generate_cursor_rule(rule)

    assert text.startswith("---\n")
    assert "description: Mission safety\n" in text
    assert "globs: src/**,tests/**\n" in text
    assert "alwaysApply: false\n" in text
    assert "# Mission\n" in text
    assert "paths:" not in text


def test_generate_claude_rule_uses_paths() -> None:
    """Claude adapters are .md files with paths: lists (not Cursor globs)."""
    from scripts.sync_agent_rules import SharedRule

    rule = SharedRule(
        name="mission-safety",
        description="Mission safety",
        globs=["src/**", "tests/**"],
        always_apply=False,
        body="# Mission\n\n- Inject is not confirm.\n",
    )

    text = generate_claude_rule(rule)

    assert text.startswith("---\n")
    assert "paths:\n" in text
    assert "  - src/**\n" in text
    assert "  - tests/**\n" in text
    assert "globs:" not in text
    assert "# Mission\n" in text


def test_generate_claude_rule_omits_paths_when_empty() -> None:
    """Description-only rules (no globs) stay invocable without paths frontmatter."""
    from scripts.sync_agent_rules import SharedRule

    rule = SharedRule(
        name="factory-inner-loop",
        description="Factory inner loop",
        globs=[],
        always_apply=False,
        body="# Factory\n",
    )

    text = generate_claude_rule(rule)

    assert "description: Factory inner loop\n" in text
    assert "paths:" not in text
    assert "# Factory\n" in text


def test_parse_shared_rule_treats_empty_bracket_globs_as_empty(
    tmp_path: Path,
) -> None:
    """``globs: []`` is an empty list, not the literal string ``[]``."""
    path = tmp_path / "factory-inner-loop.md"
    path.write_text(
        "---\ndescription: Factory inner loop\nglobs: []\nalwaysApply: false\n---\n\n# Factory\n",
        encoding="utf-8",
    )

    rule = parse_shared_rule(path)

    assert rule.globs == []
    assert "globs:" not in generate_cursor_rule(rule)


def test_generate_cursor_rule_indents_folded_description() -> None:
    """Folded Cursor descriptions keep indented body lines under ``>-``."""
    from scripts.sync_agent_rules import SharedRule

    long = (
        "Software-factory inner loop (Lauren Tan / Poteto pyramid): when correcting "
        "agents, reviewing agent PRs, or adding AGENTS.md lines — prefer "
        "deterministic checks and API constraints first."
    )
    rule = SharedRule(
        name="factory-inner-loop",
        description=long,
        globs=[],
        always_apply=False,
        body="# Factory\n",
    )

    text = generate_cursor_rule(rule)

    assert "description: >-\n" in text
    assert "\n  Software-factory" in text
    assert "globs:" not in text


def test_sync_rules_writes_cursor_and_claude_adapters(tmp_path: Path) -> None:
    """sync_rules materializes .cursor/rules/*.mdc and .claude/rules/*.md from SoT."""
    shared = tmp_path / ".agents" / "rules"
    shared.mkdir(parents=True)
    (shared / "dashboard.md").write_text(
        "---\n"
        "description: Dashboard rules\n"
        "globs:\n"
        "  - dashboard/**\n"
        "alwaysApply: false\n"
        "---\n"
        "\n"
        "# Dashboard\n"
        "\n"
        "- Select is not confirm.\n",
        encoding="utf-8",
    )
    cursor_rules = tmp_path / ".cursor" / "rules"
    claude_rules = tmp_path / ".claude" / "rules"

    written = sync_rules(
        shared_dir=shared,
        cursor_dir=cursor_rules,
        claude_dir=claude_rules,
    )

    assert written == [
        cursor_rules / "dashboard.mdc",
        claude_rules / "dashboard.md",
    ]
    mdc = (cursor_rules / "dashboard.mdc").read_text(encoding="utf-8")
    assert "globs: dashboard/**\n" in mdc
    assert "Select is not confirm." in mdc
    md = (claude_rules / "dashboard.md").read_text(encoding="utf-8")
    assert "paths:\n" in md
    assert "  - dashboard/**\n" in md
    assert "Select is not confirm." in md


def test_sync_rules_requires_shared_dir(tmp_path: Path) -> None:
    """Missing shared rules directory is a hard error."""
    with pytest.raises(FileNotFoundError, match="shared rules"):
        sync_rules(
            shared_dir=tmp_path / "missing",
            cursor_dir=tmp_path / ".cursor" / "rules",
            claude_dir=tmp_path / ".claude" / "rules",
        )
