"""Tests for shared org-structure data and rendering."""

from __future__ import annotations

from dataclasses import replace
from pathlib import Path

import pytest
from main import DOCS_DIR
from scripts.repo_tools.markdown_text import render_inert_markdown_text
from scripts.repo_tools.org_structure import render_org_structure
from scripts.repo_tools.organization import ORGANIZATION_DATA_PATH, load_organization
from tests.helpers import register_macros

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_org_structure_data_loads_cleanly() -> None:
    """The checked-in org-structure data file should parse as valid structured data."""

    structure = load_organization(DOCS_DIR, ORGANIZATION_DATA_PATH)

    assert structure.mayor.name == "Brandon M. Scott"
    assert structure.city_administrator.name == "Faith P. Leach"
    assert len(structure.portfolios) == 4
    assert structure.portfolios[3].lead.name == "Gabriel Watson"


def test_leadership_chart_renders_the_full_org() -> None:
    """The chart renders the current reporting hierarchy."""

    structure = load_organization(DOCS_DIR, ORGANIZATION_DATA_PATH)
    chart = render_org_structure(structure, "leadership_chart")

    assert chart.startswith('<figure class="opi-org-chart"')
    assert chart.count('data-org-level="mayor"') == 1
    assert chart.count('data-org-level="city"') == 1
    assert chart.count('data-org-level="executive"') == 1
    assert chart.count('data-org-level="senior-lead"') == 4
    assert chart.count('data-org-level="manager"') == 3
    # The chart shows people and roles only; there are no team grouping cards.
    assert 'data-org-level="team"' not in chart
    assert chart.count('data-org-level="staff"') == 14
    assert "Brandon M. Scott" in chart
    assert "Faith P. Leach" in chart
    assert "Dartanion Swift-Williams" in chart
    assert "Rakeim Young" in chart
    assert "Danny Heller" in chart
    assert "Deputy Chief Data Officer" in chart
    assert "Gabriel Watson" in chart
    assert chart.index("Deputy Chief Data Officer") < chart.index("Gabriel Watson")
    # The chart names each supervisor in reading order, including on mobile.
    groups = chart.split('class="opi-org-chart__supervisor">Reporting to ')[1:]
    assigned = {group.split("<", 1)[0]: group for group in groups}
    assert len(assigned) == len(groups)
    executive = assigned["Dartanion Swift-Williams"]
    for name in ("Roberto Herbruger", "Rakeim Young", "Danny Heller", "Dr. Nichole Stewart"):
        assert name in executive
    assert "Gabriel Watson" not in executive
    assert "Audrey Randazzo" in assigned["Rakeim Young"]
    assert "Roberto Herbruger" not in assigned["Rakeim Young"]
    assert "Dr. Griffin Riddler" in assigned["Danny Heller"]
    assert "Darren Lu" in assigned["Danny Heller"]
    assert "Rashaad Tillery" in assigned["Darren Lu"]
    assert "Selenea Gibson" in assigned["Dr. Dylan Hayden"]
    assert "Chiemeka Okeoma" in assigned["Gabriel Watson"]
    deputy_reports = assigned["Dr. Nichole Stewart"]
    for name in ("Dr. Dylan Hayden", "Mallory Screws", "Gabriel Watson"):
        assert name in deputy_reports
    assert deputy_reports.count('class="opi-org-chart__node"') == 3
    assert "Product management for both teams" in deputy_reports
    assert chart.count("Mallory Screws") == 1
    assert "Dr. Dylan Hayden" not in assigned["Gabriel Watson"]
    assert "Gabriel Watson" not in assigned["Dr. Dylan Hayden"]
    assert chart.count("(Vacant)") == 3
    # Contractors are excluded from the organization source and chart.
    assert "Byron Roelofsz" not in chart
    assert "Sand Technologies" not in chart
    assert "```mermaid" not in chart


def test_team_roles_table_lists_people_with_role_summaries() -> None:
    """The team_roles view is one table per team: name, title, and what the role does."""

    structure = load_organization(DOCS_DIR, ORGANIZATION_DATA_PATH)
    roles = render_org_structure(structure, "team_roles")

    assert roles.startswith("## Director's Office")
    assert roles.count("## ") == 4
    assert "## Data &amp; Analytics { #data-and-analytics }" in roles
    assert "## Innovation Lab" in roles
    assert (
        f"| {render_inert_markdown_text('Dartanion Swift-Williams')} "
        "| Executive Director and Chief Data Officer |"
    ) in roles
    assert "| Name | Title | Reports to | What the role does |" in roles
    assert (
        "| Roberto Herbruger | Senior Portfolio Manager | "
        "Executive Director and Chief Data Officer |"
    ) in roles
    assert "| Rashaad Tillery | CitiStat Inspector | CitiStat Program Manager |" in roles
    assert roles.count("| Mallory Screws |") == 1
    assert (
        "| Mallory Screws | Project Manager | Deputy Chief Data Officer | "
        + render_inert_markdown_text(
            "Manages products for Data & Analytics and the Innovation Lab."
        )
    ) in roles
    assert "| Gabriel Watson | Innovation Program Manager | Deputy Chief Data Officer |" in roles
    assert roles.index("## Performance") < roles.index("Rashaad Tillery") < roles.index("## Data")
    assert (f"| {render_inert_markdown_text('(Vacant)')} | CitiStat Analyst |") in roles
    assert "| Open |" not in roles
    assert "Byron Roelofsz" not in roles


def test_table_rendering_escapes_structured_source_values() -> None:
    """Tracked data must remain text when rendered into Markdown-owned surfaces."""

    structure = load_organization(DOCS_DIR, ORGANIZATION_DATA_PATH)
    executive_director = replace(
        structure.executive_director,
        name="<Example>",
        title="Executive | Director",
        summary="Leads R&D",
    )
    escaped_structure = replace(
        structure,
        executive_director=executive_director,
    )

    roles = render_org_structure(escaped_structure, "team_roles")

    assert (
        "| &#60;Example&#62; | Executive &#124; Director | City Administrator | Leads R&amp;D |"
        in roles
    )
    assert "| Rakeim Young | Chief of Staff | Executive &#124; Director |" in roles
    chart = render_org_structure(escaped_structure, "leadership_chart")
    assert "Reporting to &lt;Example&gt;" in chart
    assert "<Example>" not in chart


def test_define_env_registers_org_structure_macro() -> None:
    """The MkDocs macros module should expose the shared org-structure helper."""

    env = register_macros()

    rendered = env.macros["org_structure"]("team_roles")

    assert "## Director's Office" in str(rendered)


def test_org_structure_renderer_rejects_unknown_sections() -> None:
    """Invalid render-section requests should fail clearly."""

    structure = load_organization(DOCS_DIR, ORGANIZATION_DATA_PATH)

    with pytest.raises(ValueError, match="Unknown org-structure section"):
        render_org_structure(structure, "unknown")


def test_org_structure_page_uses_shared_data_macros() -> None:
    """The org-structure page should not hand-maintain repeated chart blocks."""

    org_page = REPO_ROOT / "docs/about-us/our-teams/org-structure.md"
    text = org_page.read_text(encoding="utf-8")

    assert 'org_structure("leadership_chart")' in text
    assert "org_structure_from" not in text
    assert "Designed to stack" not in text
    assert "Who reports to whom" not in text
    assert "```mermaid" not in text
