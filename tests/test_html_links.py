"""Tests for raw HTML link validation in Markdown sources."""

from __future__ import annotations

from pathlib import Path

import pytest
import scripts.repo_tools.html_links as html_links
from scripts.check_html_links import main
from scripts.repo_tools.html_links import (
    candidate_paths,
    extract_html_links,
    find_unresolved_html_links,
    is_external_link,
)


def test_external_schemes_and_anchors_are_excluded() -> None:
    """Only local hrefs should be resolved against the docs tree."""

    assert is_external_link("https://example.org")
    assert is_external_link("mailto:opi@baltimorecity.gov")
    assert is_external_link("//cdn.example.org/logo.svg")
    assert is_external_link("#section")
    assert is_external_link("?view=compact")
    assert is_external_link("")
    assert not is_external_link("../glossary.md")
    assert not is_external_link("team/")


def test_candidate_paths_cover_pretty_url_forms(tmp_path: Path) -> None:
    """Extension-less hrefs should try index.md and sibling .md forms."""

    source = tmp_path / "docs" / "section" / "page.md"

    candidates = candidate_paths(source, "../team/")

    names = {str(path.relative_to(tmp_path)) for path in candidates}
    assert "docs/team/index.md" in names
    assert "docs/team.md" in names

    file_candidate = candidate_paths(source, "../target.pdf")
    assert file_candidate == [(tmp_path / "docs" / "target.pdf").resolve()]


def test_html_parser_supports_single_quotes_unquoted_values_and_multiline_tags() -> None:
    """HTML-valid attribute syntax must not bypass raw-link validation."""

    links = extract_html_links(
        "<a href='single.md'>one</a>\n"
        "<a href=unquoted.md>two</a>\n"
        "<a\n  class='card'\n  href=\"multiline.md\">three</a>\n"
    )

    assert [(link.href, link.line_number) for link in links] == [
        ("single.md", 1),
        ("unquoted.md", 2),
        ("multiline.md", 3),
    ]


def test_unresolved_and_resolved_links_are_separated(tmp_path: Path) -> None:
    """Broken raw hrefs are reported with file and line; working ones are not."""

    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    (docs_dir / "target.md").write_text("# Target\n", encoding="utf-8")
    (docs_dir / "page.md").write_text(
        '<a href="target.md">ok</a>\n<a href="missing.md">broken</a>\n',
        encoding="utf-8",
    )

    errors = find_unresolved_html_links(docs_dir)

    assert len(errors) == 1
    assert "page.md:2" in errors[0]
    assert "missing.md" in errors[0]


def test_single_quoted_broken_link_is_reported(tmp_path: Path) -> None:
    """A single-quoted href should receive the same validation as double quotes."""

    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    (docs_dir / "page.md").write_text("<a href='missing.md'>broken</a>\n", encoding="utf-8")

    errors = find_unresolved_html_links(docs_dir)

    assert len(errors) == 1
    assert "missing.md" in errors[0]


def test_link_escaping_docs_is_rejected_even_when_target_exists(tmp_path: Path) -> None:
    """Raw links may not validate against files outside docs/."""

    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    (tmp_path / "outside.md").write_text("outside\n", encoding="utf-8")
    (docs_dir / "page.md").write_text(
        '<a href="../outside.md">outside</a>\n',
        encoding="utf-8",
    )

    errors = find_unresolved_html_links(docs_dir)

    assert len(errors) == 1
    assert "escapes docs/" in errors[0]


def test_root_relative_link_resolves_from_docs_root(tmp_path: Path) -> None:
    """A leading slash denotes the docs root, not the host filesystem root."""

    docs_dir = tmp_path / "docs"
    section_dir = docs_dir / "section"
    section_dir.mkdir(parents=True)
    (docs_dir / "target.md").write_text("# Target\n", encoding="utf-8")
    (section_dir / "page.md").write_text('<a href="/target.md">target</a>\n', encoding="utf-8")

    assert find_unresolved_html_links(docs_dir) == []


@pytest.mark.parametrize("page", ("team.md", "team/index.md"))
def test_root_relative_pretty_link_uses_the_docs_root(tmp_path: Path, page: str) -> None:
    """Both layouts for a pretty URL must resolve from the same root."""

    docs_dir = tmp_path / "docs"
    section = docs_dir / "section"
    section.mkdir(parents=True)
    (section / "page.md").write_text('<a href="/team/?a=1#work">Team</a>', encoding="utf-8")
    (docs_dir / page).parent.mkdir(exist_ok=True)
    (docs_dir / page).write_text("# Team", encoding="utf-8")

    assert find_unresolved_html_links(docs_dir) == []


def test_parent_and_root_links_require_the_docs_index(tmp_path: Path) -> None:
    """Going home should never use a sibling Markdown file outside the docs tree."""

    docs_dir = tmp_path / "docs"
    section = docs_dir / "section"
    section.mkdir(parents=True)
    (section / "page.md").write_text('<a href="/">Home</a><a href="../">Back</a>', encoding="utf-8")

    errors = find_unresolved_html_links(docs_dir)
    assert len(errors) == 2
    assert all("unresolved raw HTML link" in error for error in errors)

    (docs_dir / "index.md").write_text("# Home", encoding="utf-8")
    assert find_unresolved_html_links(docs_dir) == []


def test_nested_parent_can_be_a_sibling_markdown_page(tmp_path: Path) -> None:
    """Below the root, a file alongside the folder can supply the parent page."""

    docs_dir = tmp_path / "docs"
    child = docs_dir / "section" / "child"
    child.mkdir(parents=True)
    (child / "index.md").write_text('<a href="../">Parent</a>', encoding="utf-8")
    (docs_dir / "section.md").write_text("# Section", encoding="utf-8")

    assert find_unresolved_html_links(docs_dir) == []


def test_unreadable_markdown_source_raises_a_contextual_error(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A source IO failure should name the affected Markdown file."""

    docs_dir = tmp_path / "docs"
    docs_dir.mkdir()
    markdown_file = docs_dir / "page.md"
    markdown_file.write_text("# Page\n", encoding="utf-8")

    def fail_read(path: Path, *, encoding: str) -> str:
        assert path == markdown_file
        assert encoding == "utf-8"
        raise OSError("read failed")

    monkeypatch.setattr(Path, "read_text", fail_read)

    with pytest.raises(RuntimeError, match=r"Unable to read Markdown file: .*page\.md"):
        find_unresolved_html_links(docs_dir)


def test_html_link_cli_reports_success(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The raw-link CLI should return success for a clean scan."""

    monkeypatch.setattr(html_links, "find_unresolved_html_links", lambda _docs: [])

    assert main() == 0
    assert capsys.readouterr().out == "Raw HTML links validated.\n"


def test_html_link_cli_reports_validator_failure(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Unexpected validator errors should become a concise CLI failure."""

    def fail_validation(_docs: Path) -> list[str]:
        raise RuntimeError("read failed")

    monkeypatch.setattr(html_links, "find_unresolved_html_links", fail_validation)

    assert main() == 1
    assert capsys.readouterr().err == (
        "Raw HTML link validation failed unexpectedly: read failed\n"
    )
