# Architecture

{{ page_header(summary="How the Baltimore Intelligence Center could turn approved records into a comparison someone can check.") }}

## What counts as time to repair?

Start with the question on the [Baltimore Intelligence Center overview](index.md). To compare streetlight repair times across neighborhoods, a team first needs to agree on when the wait begins and ends.

| Part of the design | How it would work for streetlights |
| --- | --- |
| Source records | Use data prepared on the [Baltimore City Data Platform](../baltimore-city-data-platform.md). Check that the agency has approved this use of the reports and repair records. |
| Shared definitions | Ask the agency which event confirms the repair. Agree on how to match several calls about the same outage to one repair. |
| Calculation | Measure the time from the first report to the confirmed repair for each outage. Show how long unresolved cases have been open separately. |
| Questions in plain language | If someone asks about “response time,” clarify whether they mean first contact, inspection or repair. |
| Results | Show the period, neighborhoods, calculation and missing records. Give authorized reviewers a way to trace a result to the underlying evidence. |

## How to check the answer

Pick an outage with two reports and one repair. Calculate the wait by hand, then look for that same case in the comparison. If the two answers differ, check which report started the clock and whether the second call counted as another outage.

See [Data Governance](../../programs/data-governance/index.md) for how to review who may see the records and how to raise a concern.
