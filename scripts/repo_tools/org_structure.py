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


def _supervisor_name(person: OrgPerson) -> str:
    return escape(person.title if person.is_vacant else person.name)


def _org_chart_node(
    person: OrgPerson, level: str, supervisor: OrgPerson | None = None, focus: str = ""
) -> str:
    """Keep the supervisor with each position for readers who cannot see the lines."""

    scope = f'<span class="opi-org-chart__focus">{escape(focus)}</span>' if focus else ""
    relation = (
        '<span class="opi-org-chart__supervisor">'
        f"Reporting to {_supervisor_name(supervisor)}</span>"
        if supervisor
        else ""
    )
    return (
        f'<div class="opi-org-chart__node" data-org-level="{escape(level, quote=True)}">'
        f'<strong class="opi-org-chart__name">{escape(_display_name(person))}</strong>'
        f'<span class="opi-org-chart__title">{escape(person.title)}</span>'
        f"{scope}{relation}</div>"
    )


def _reporting_tree(structure: OrgStructure) -> str:
    """Lay out the four FY27 teams using the same relationships as the directory."""

    office, performance, data, lab = structure.portfolios
    reports: dict[OrgPerson, list[_Role]] = {}
    for team in structure.portfolios:
        for role in _team_roles(structure, team):
            reports.setdefault(role.supervisor, []).append(role)

    def node(role: _Role, focus: str = "") -> str:
        return _org_chart_node(role.person, role.level, role.supervisor, focus)

    def label(supervisor: OrgPerson) -> str:
        name = _supervisor_name(supervisor)
        return f'<div class="opi-org-chart__label" aria-hidden="true">Reporting to {name}</div>'

    def staff(supervisor: OrgPerson) -> str:
        """A single rail connects siblings. Nested rails start at their own supervisor."""

        if supervisor not in reports:
            return ""
        lines = ['<div class="opi-org-chart__staff">', label(supervisor)]
        for role in reports[supervisor]:
            lines.append('<div class="opi-org-chart__item">')
            lines.append(node(role))
            lines.append(staff(role.person))
            lines.append("</div>")
        return "\n".join([*lines, "</div>"])

    def side(roles: list[_Role]) -> str:
        """Show individual positions beside the line without implying another tier."""

        lines = ['<div class="opi-org-chart__side">']
        for role in roles:
            shared = role.supervisor is data.lead and role.person.title == "Project Manager"
            lines.append(node(role, "Product management for both teams" if shared else ""))
        return "\n".join([*lines, "</div>"])

    executive = structure.executive_director
    direct = reports[executive]
    lines = [
        '<div class="opi-org-chart__city">',
        _org_chart_node(structure.mayor, "mayor"),
        _org_chart_node(structure.city_administrator, "city", structure.mayor),
        "</div>",
        _org_chart_node(executive, "executive", structure.city_administrator),
        label(executive),
        side([r for r in direct if r.person in office.executive_staff]),
        '<div class="opi-org-chart__branches">',
    ]
    for team in (office, performance, data):
        lead = next(r for r in direct if r.person is team.lead)
        anchor = "data-and-innovation" if team is data else team.key
        lines.extend(
            [
                f'<section class="opi-org-chart__branch" id="{anchor}" data-team="{team.key}">',
                node(lead, team.label if team is not data else ""),
            ]
        )
        if team is data:
            # Product management serves both teams. The two managers share a row.
            lines.append(label(team.lead))
            deputy_reports = reports[team.lead]
            managers = [
                (role, lab if role.person is lab.lead else data)
                for role in deputy_reports
                if role.level == "manager"
            ]
            lines.append(side([r for r in deputy_reports if r.level != "manager"]))
            lines.append('<div class="opi-org-chart__pair">')
            for role, owner in managers:
                lines.append(
                    f'<div class="opi-org-chart__manager" data-team="{owner.key}">'
                    f"{node(role, owner.label)}</div>"
                )
            for role, owner in managers:
                lines.append(f'<div data-team="{owner.key}">{staff(role.person)}</div>')
            lines.append("</div>")
        else:
            lines.append(staff(team.lead))
        lines.append("</section>")
    return "\n".join([*lines, "</div>"])


def render_org_structure(structure: OrgStructure, section: str) -> str:
    """Render one org-structure section as repository-owned markup."""

    if section == "leadership_chart":
        return "\n".join(
            [
                '<figure class="opi-org-chart" id="org-chart" '
                'aria-labelledby="opi-org-chart-caption">',
                '<figcaption id="opi-org-chart-caption" class="opi-org-chart__caption">',
                "Mayor's Office of Performance and Innovation organizational structure",
                "</figcaption>",
                _reporting_tree(structure),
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
