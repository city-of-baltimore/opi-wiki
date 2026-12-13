# Data Governance Framework

This framework helps City staff decide how to collect, define, use, share, and publish data. It covers agency records, shared measures, maps, analytical tools, and data used in automated systems.

## Guiding principles

OPI uses eight principles to guide decisions about City data.

1. Data is a City asset.
2. Open where possible, protected where necessary.
3. Stewardship enables use.
4. Residents deserve privacy and transparency.
5. One definition per metric.
6. Human judgment remains accountable.
7. Reuse over rebuild.
8. Be readable from the outside.

## Governance structure and roles

| Role | Responsibility |
| --- | --- |
| Source agency | Explains how records are created, checks accuracy, and handles corrections at the source. |
| Data Governance & Analytics | Works with agencies on standards, shared definitions, quality checks, documentation, and appropriate reuse. |
| Agency open data coordinator | Coordinates the agency’s participation in the Open Data Program. |
| Technology, privacy, legal, and records staff | Review questions within their areas, including access, retention, and restrictions on sharing. |
| Staff using the data | Confirm the intended use, check limits, and report errors to the responsible team. |

## Enterprise data inventory and classification

Record the owner, purpose, source system, fields, update frequency, and access requirements. Use the following categories to discuss handling with the agency. The applicable City policy, law, and agreements govern each decision.

| Category | What it covers | What to check |
| --- | --- | --- |
| Public | Information approved for public release. | Which fields and versions may be published? |
| Protected | Information for authorized City operations. | Which purposes and staff roles have approval? |
| Confidential | Information whose disclosure could harm people or the City. | Who needs identifiable details, and why? |
| Restricted | Records subject to specific limits under law, an agreement, or an investigation. | Who has authorization for this use? |

When permission is unclear, withhold access until the responsible office confirms the use. Check public release separately under the [Open Data requirements](../../../what-we-do/programs/open-data/index.md#what-the-city-can-publish).

## Data quality, metadata, and methodology

A **key performance indicator (KPI) dictionary** gives people using a measure one place to find its definition. For each entry, record the owner, source, unit, calculation, geographic coverage, period, exclusions, and handling of missing values. Include the update schedule and known limitations.

## Find the source and check the count

Compare a figure with the source agency’s records. Confirm what each row represents and check how the calculation treats duplicate records and corrections. Document the steps and date of the last update so another analyst can repeat the calculation. [Data Governance & Analytics](index.md) can help trace a difference between two reports.

For a map, check how many records lack a usable location. Explain where those gaps could affect a comparison between neighborhoods.

## Check who may use the records

Describe the purpose, intended audience, fields needed and how long you need the information. Ask the agency what restrictions apply to this use. Being able to open a file tells you little about whether you can send a copy to someone else.

A map can reveal details about a household even without names. Consider whether someone could recognize a home from a small count, a date or another public file. Ask the officials responsible for privacy, legal review, security or records management to resolve questions within their authority before sharing. Baltimore City Information Technology can advise on access and technical safeguards.

## Sharing with another agency or outside partner

Check whether an existing public dataset answers the question. If a partner needs more detail, confirm who can authorize the exchange and what agreements apply. These questions help define the request.

- Which fields does the partner need? Who may see them?
- Where can the partner work with the data? May they combine it with another file or pass it on?
- Who will review a map or report before release and correct any errors later?
- When should access end, and which rules apply to keeping or disposing of copies?

Use the approved channel for any restricted records. For an initial [question to OPI](../../../what-we-do/how-to-engage-opi.md), describe the issue without including case details.

## Open data and public transparency

The Chief Data Officer oversees the [Open Data Program](../../../what-we-do/programs/open-data/index.md). [Baltimore City Code, Article 1, § 9-6](https://codes.baltimorecity.gov/us/md/cities/baltimore/code/1/9-6) calls for the City to release all publishable data proactively in open formats through [Open Baltimore](https://data.baltimorecity.gov/). Under [§ 9-1](https://codes.baltimorecity.gov/us/md/cities/baltimore/code/1/9-1), protected and sensitive information falls outside the definition of publishable data.

The [agency’s lead open data coordinator](https://codes.baltimorecity.gov/us/md/cities/baltimore/code/1/9-7) manages its participation in open data. A principal agency’s [data-driven officer](https://codes.baltimorecity.gov/us/md/cities/baltimore/code/1/61-5) manages its CitiStat process. Involve the open data coordinator when considering a public release.

Give readers the source, the period covered, the counting rules and a way to flag errors. For example, explain whether a blank area means there were no requests or the map lacks records for that area. If the agency corrects the data, check which maps and reports need updating.

## Using artificial intelligence

For an AI pilot, document what the tool would change and how the agency would oversee it.

1. Identify the person responsible for the service and the person responsible for the technology.
2. List the approved data sources, their sensitivity, and who can use them.
3. Specify who makes the decision and how they can check, override, or correct a result.
4. Test accuracy, usefulness, and potential bias against the current process. Include cases where data are missing or the tool fails.
5. Explain the limits of the tool and when staff should avoid using it.
6. Agree on who monitors results, how to respond to problems, and when to expand, revise, or retire the tool.

See [questions for reviewing an AI proposal](../../../what-we-do/programs/data-governance/index.md#responsible-ai) and [examples from the Baltimore Intelligence Center](../../../what-we-do/products/baltimore-intelligence-center/products-and-capabilities.md).
