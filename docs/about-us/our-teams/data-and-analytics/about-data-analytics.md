# About Data Governance & Analytics

{{ page_header(summary="A map shows 80 properties. An agency report lists 100 inspections. How can an analyst tell whether any records are missing?", category="ABOUT · TEAM") }}

## Follow one property through both reports

Suppose the inspector visited a building in April and returned in June. The building might appear once on the map and twice in the report. Ask the agency which records describe separate visits. Then check the dates and how the map matches each visit to a location.

Count the distinct properties and the inspection visits separately. Look for records with no matching location, too. Two visits to the same building explain part of the difference. A missing address could keep another building off the map entirely.

## Who can fix the problem?

Agency staff maintain the source records and correct mistakes there. Data Governance & Analytics checks how the records move between systems, investigates missing matches and helps document the rules behind each count. For a map, that can include checking geographic boundaries or how the system locates an address.

[Performance](../performance/about-performance.md) works with the agency to choose the measure that fits its question. The [Innovation Lab](../innovation-lab/about-innovation-lab.md) can test whether staff can use the information in a digital tool.

## What the team maintains

The Deputy Chief Data Officer leads [Citywide Data and Analytics](../../../what-we-do/services/citywide-data-and-analytics.md) with support from the Data Governance and Analytics Manager. The team operates the [Baltimore City Data Platform](../../../what-we-do/products/baltimore-city-data-platform.md) and maintains the data feeds, shared definitions and checks that support reports, maps and products such as the [Baltimore Intelligence Center](../../../what-we-do/products/baltimore-intelligence-center/index.md).

The team runs [Open Baltimore](https://data.baltimorecity.gov/) under the Chief Data Officer’s oversight. It works with agencies on what each public file covers, when it changes and how to flag a correction.

For a proposed use of artificial intelligence, the team can assess data quality, risks and how people will review the results. Authorized City officials decide questions of privacy, access and release. See the [Data Governance Framework](data-governance-framework.md) for questions to raise with them.

## Can another analyst repeat the comparison?

Ask a colleague to reproduce both counts after the next update. Can they explain which properties had repeat visits, which records are still missing a location and how those gaps affect a neighborhood comparison? If they have to reconstruct the rules, add that detail to the dataset description.
