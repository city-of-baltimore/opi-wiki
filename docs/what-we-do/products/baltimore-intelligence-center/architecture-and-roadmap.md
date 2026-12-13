# Architecture

The [Baltimore Intelligence Center](index.md) is designed to use data that the [Baltimore City Data Platform](../baltimore-city-data-platform.md) has already prepared. The platform handles the import and quality checks. BIC adds the definitions, analysis, and interfaces that help staff use the data.

## The layered architecture

| Layer | What it contributes |
| --- | --- |
| **Data foundation** | The Data Platform supplies approved datasets with a record of their sources and changes. |
| **Definitions and context** | Shared definitions specify what a measure counts and how records from different systems relate. |
| **Analytical services** | Staff can reuse calculations and compare results across time periods or places. |
| **AI interaction** | A language model could answer a question using records the person has permission to see and point back to those records. |
| **User interfaces** | Maps, search results, and other views present the information for a particular task. |

Access rules apply throughout. If a source or calculation changes, staff should be able to trace which results depend on it.

See the [six areas of BIC work](products-and-capabilities.md) and the [Data Governance program](../../programs/data-governance/index.md).
