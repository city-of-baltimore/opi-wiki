# Architecture

The Baltimore Intelligence Center (BIC) is designed to build on the [Baltimore City Data Platform](../baltimore-city-data-platform.md). It uses the platform’s approved outputs. The platform remains responsible for bringing in source records and checking them.

## The layered architecture

| Layer | What it does |
| --- | --- |
| **Data foundation** | Ingests approved sources, applies governance and quality checks, and publishes trusted data products. |
| **Definitions and context** | Keeps shared measures, dimensions, and relationships consistent across use cases. |
| **Analytical services** | Supports reusable analysis and carefully evaluated decision-support methods. |
| **AI interaction layer** | Supports plain-language questions grounded in approved definitions and sources. |
| **User experiences** | Presents approved information for specific city-service and performance workflows. |

Shared definitions and access rules need to carry through each layer. If a source or calculation changes, staff should be able to trace which results depend on it.

## Read alongside

- [Baltimore City Data Platform](../../products/baltimore-city-data-platform.md): the data foundation and its pipeline.
- [Capabilities](products-and-capabilities.md): what this architecture can support.
- [Data Governance](../../programs/data-governance/index.md): the governance that runs through every layer.
