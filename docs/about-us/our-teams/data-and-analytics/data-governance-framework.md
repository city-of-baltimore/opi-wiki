# Data Governance Framework

{{ page_header(summary="Before you use City data for a new purpose, find out what the records contain, who maintains them and who can approve that use.", category="STRATEGY FRAMEWORK") }}

Suppose a neighborhood group asks for a map of home repair requests. A City worker needs an address to arrange a visit. The neighborhood group may only need a count by area. Start by asking what decision the map will help people make.

## Find the source and check the count

Ask the agency that collects the information what each record represents. Is it one request, one visit or one home? If two people apply from the same address, find out whether the agency treats those as separate requests.

Look for the dataset description or inventory entry. Check the agency contact, dates covered, update schedule and known gaps. Ask who can explain a change in a field or correct an error. [Data Governance & Analytics](about-data-analytics.md) can help trace how a report or map draws from the source.

For a neighborhood comparison, check how the map treats addresses it can’t locate. Count those records separately. Explain which areas or time periods may be incomplete and what that means for the comparison.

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

The [agency’s lead open data coordinator](https://codes.baltimorecity.gov/us/md/cities/baltimore/code/1/9-7) manages its participation in open data. A principal agency’s [data-driven officer](https://codes.baltimorecity.gov/us/md/cities/baltimore/code/1/61-5) manages its CitiStat process. For a question about publishing the map, involve the open data coordinator.

Give readers the source, the period covered, the counting rules and a way to flag errors. For example, explain whether a blank area means there were no requests or the map lacks records for that area. If the agency corrects the data, check which maps and reports need updating.

## Using artificial intelligence

Suppose someone wants a model to sort requests for staff review. Which cases might wait longer if it makes a mistake? Compare the model with the current process, including cases with missing addresses and descriptions in different languages.

Before a trial, confirm whether the data may be used with the proposed tool. Agree who reviews and can override a result, where people can report mistakes and what would warrant stopping. Check errors across groups and over time. A decision to expand calls for fresh evidence about how the tool affects the service.

The [Data Governance program](../../../what-we-do/programs/data-governance/index.md) explains how OPI works with agencies. For the systems that supply shared data, see the [Baltimore City Data Platform](../../../what-we-do/products/baltimore-city-data-platform.md).
