"""Shared rendering helpers for OPI organization data."""

from __future__ import annotations

from dataclasses import dataclass
from html import escape

from scripts.repo_tools.markdown_text import render_inert_markdown_text
from scripts.repo_tools.organization import OrgPerson, OrgStructure, Portfolio


@dataclass(frozen=True, slots=True)
class _Role:
    """One position and its supervisor in either view of the organization."""

    person: OrgPerson
    supervisor: OrgPerson
    level: str


def _team_roles(structure: OrgStructure, team: Portfolio) -> list[_Role]:
    """Resolve a team's reporting lines independently of its directory grouping."""

    executive = structure.executive_director
    roles = [_Role(person, executive, "senior-lead") for person in team.executive_staff]
    if team.key == "innovation-lab":
        data = next(p for p in structure.portfolios if p.key == "data-and-analytics")
        roles.append(_Role(team.lead, data.lead, "manager"))
    else:
        roles.append(_Role(team.lead, executive, "senior-lead"))
    roles.extend(_Role(person, team.lead, "staff") for person in team.direct_staff)
    if team.manager:
        roles.append(_Role(team.manager, team.lead, "manager"))
    roles.extend(_Role(person, team.manager or team.lead, "staff") for person in team.staff)
    return roles


def _display_name(person: OrgPerson) -> str:
    """Return the name shown for an incumbent or open position."""

    return "(Vacant)" if person.is_vacant else person.name


def _org_chart_node(person: OrgPerson, level: str, focus: str = "") -> str:
    """Render a position once, with an optional description of its work."""

    scope = f'<span class="opi-org-chart__focus">{escape(focus)}</span>' if focus else ""
    return (
        f'<div class="opi-org-chart__node" data-org-level="{escape(level, quote=True)}">'
        f'<strong class="opi-org-chart__name">{escape(_display_name(person))}</strong>'
        f'<span class="opi-org-chart__title">{escape(person.title)}</span>'
        f"{scope}</div>"
    )


def _reporting_groups(structure: OrgStructure) -> str:
    """Use the directory's supervision rules, including reports from other teams."""

    office, performance, data, lab = structure.portfolios
    reports: dict[OrgPerson, list[_Role]] = {}
    for team in structure.portfolios:
        for role in _team_roles(structure, team):
            reports.setdefault(role.supervisor, []).append(role)

    def group(supervisor: OrgPerson, layout: str = "list") -> str:
        roles = reports.get(supervisor, [])
        if not roles:
            return ""
        name = supervisor.title if supervisor.is_vacant else supervisor.name
        lines = [
            f'<div class="opi-org-chart__reports opi-org-chart__reports--{layout}">',
            f'<div class="opi-org-chart__supervisor">Reporting to {escape(name)}</div>',
            '<div class="opi-org-chart__people">',
        ]
        if supervisor is data.lead:
            # Put the shared position between the two managers above their staff lists.
            roles = sorted(
                roles, key=lambda r: (r.person is lab.lead, r.person is not data.manager)
            )
        for role in roles:
            focus = ""
            if role.person is data.manager:
                focus = data.label
            elif role.person is lab.lead:
                focus = lab.label
            elif supervisor is data.lead and role.person.title == "Project Manager":
                focus = "Product management for both teams"
            lines.append(_org_chart_node(role.person, role.level, focus))
        return "\n".join([*lines, "</div>", "</div>"])

    lines = [group(structure.executive_director, "executive")]
    for team in (office, performance, data):
        shared = team is data
        label = f"{data.label} and the {lab.label}" if shared else team.label
        anchor = "data-and-innovation" if shared else team.key
        lines.extend(
            [
                f'<section class="opi-org-chart__branch" id="{anchor}">',
                f"<h3>{escape(label)}</h3>",
                group(team.lead, "shared" if shared else "list"),
            ]
        )
        managers = [r.person for r in reports.get(team.lead, []) if r.person in reports]
        if managers:
            lines.append('<div class="opi-org-chart__staff">')
            lines.extend(group(person) for person in managers)
            lines.append("</div>")
        lines.append("</section>")
    return "\n".join(lines)


def render_org_structure(structure: OrgStructure, section: str) -> str:
    """Render one org-structure section as repository-owned markup."""

    if section == "leadership_chart":
        return "\n".join(
            [
                '<figure class="opi-org-chart" aria-labelledby="opi-org-chart-caption">',
                '<figcaption id="opi-org-chart-caption" class="opi-org-chart__caption">',
                "Mayor's Office of Performance and Innovation organizational structure",
                "</figcaption>",
                '<div class="opi-org-chart__leadership">',
                _org_chart_node(structure.mayor, "mayor"),
                _org_chart_node(structure.city_administrator, "city"),
                _org_chart_node(structure.executive_director, "executive"),
                "</div>",
                _reporting_groups(structure),
                "</figure>",
            ]
        )
    if section == "team_roles":
        return _render_team_roles(structure)

    raise ValueError(
        f"Unknown org-structure section '{section}'. Expected one of: leadership_chart, team_roles."
    )


def _render_team_roles(structure: OrgStructure) -> str:
    """Render one directory table per team, including its reporting relationships."""

    lines: list[str] = []
    for team in structure.portfolios:
        roles = _team_roles(structure, team)
        if team.key == "directors-office":
            roles.insert(
                0, _Role(structure.executive_director, structure.city_administrator, "executive")
            )
        lines.extend(
            [
                # Keep directory bookmarks stable when a team's display name changes.
                f"## {render_inert_markdown_text(team.label)} {{ #{team.key} }}",
                "",
                "| Name | Title | Reports to | What the role does |",
                "| --- | --- | --- | --- |",
            ]
        )
        for role in roles:
            cells = (
                _display_name(role.person),
                role.person.title,
                role.supervisor.title,
                role.person.summary,
            )
            lines.append("| " + " | ".join(map(render_inert_markdown_text, cells)) + " |")
        lines.append("")
    return "\n".join(lines).rstrip()
