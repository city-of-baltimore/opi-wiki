# Digital Product Methodology

{{ page_header(summary="How OPI ships digital products inside city government.", category="METHOD GUIDE", tagline="Start with the service, design with users, build in disciplined increments, and plan for sustainment.") }}

This is OPI's playbook for how digital products get designed and shipped. It is the Innovation Lab's build method, and any team building a digital product for the City can use it.

## Start with the service, not the screen

A digital product should not begin with a screen. It begins with a problem: who is trying to do what, where the service breaks, why it matters, and what would have to change for residents or staff to be better off.

Starting with the service protects OPI from building tools that just digitize a broken process. If a handoff is unclear, the product will not fix it. If ownership is unresolved, the product will expose it. If the underlying data is weak, the product will amplify the weakness. So the first job is always to understand the service end to end, before anyone designs a screen.

From there the work moves through a handful of phases: frame the problem, map the service, design the product, build it, test it, and launch and sustain it. OPI owns this method through the Innovation Lab, in partnership with Data Governance & Analytics, BCIT, agencies, and AdminOps. It applies to operational tools, resident service portals, field data-collection apps, dashboards with workflow, and anything else meant to improve service delivery.

## The work, phase by phase

### Frame the problem

Every product starts with intake. Before any design, the team gets clear on the requestor, the users, the problem, the affected agencies, the outcome we want, the timeline, the risks, the data needed, and who will own the product after launch. The first real question is whether this should be a product at all. Often the right answer is a Stat, a data product, a process redesign, a decision memo, a procurement, training, or a change the agency owns. If it is a product, the team writes a short brief: what problem we are solving, who feels it, what workflow or decision will change, what success looks like, what data is required, and who owns it after launch.

### Map the service

Walk through the service with the people who use and deliver it. Map what a resident or staff member sees, the work that happens behind the scenes, and the decisions and systems involved. Mark where people have to wait, repeat a step, or ask for help. Compare the map with the written procedure.

### Design the product

Design how the product works before deciding how it looks. Sketch the main steps and the decisions users and staff need to make. Include permissions, status changes, notifications, and ways to recover from an error. Test the first design with users while it is still easy to change.

### Build it

Engineering turns the validated design into working software under OPI's standard discipline: modular design, API contracts, tests, documented configuration, version control, code review, deployment checks, and no gap between what the front end assumes and what the back end provides. A good handoff includes the brief, the service map, user stories, acceptance criteria, accessibility requirements, and data definitions, not just the screens. AI-assisted coding can speed the work, but it does not remove the need for human review, testing, security, and maintainability.

### Test and pilot

Check usability, accessibility, security, performance, data quality, permissions, mobile use, and error handling. Document known issues. Run a pilot with people who will use and support the product. Compare what happens in the pilot with the original service problem.

### Who decides whether to release?

The product owner brings a recommendation and the evidence behind it. Confirm who has authority to approve the release, which agency staff will support it, and whether the relevant technology, data, and security reviews are complete. Record the decision, unresolved issues, and conditions for proceeding or pausing.

### Launch and sustain

Name the owner, document how the product runs, and agree on a support plan, release schedule, measures of use, and review date. If staff cannot use the product in their regular work, find out why before expanding it.

## A note on tools

Teams can map services on a shared whiteboard, prototype interfaces in Figma, and use version control to review changes to working software. Choose tools that let agency partners take part and leave a record the next person can use.

## Publications are a separate track

Reports, playbooks, and briefs need writing, fact-checking, editorial review, accessible layout, and publication approval. Use the product process when people will interact with software to complete a task.

## Who owns what

| Role | Decision rights |
|------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Innovation Lab   | Owns product discovery, service design, user research, product briefs, prototypes, and product quality. |
| Product Owner    | Owns scope, outcomes, user value, release priorities, and go/no-go recommendations. |
| Agency Sponsor   | Owns workflow adoption, staff participation, operational sustainment, and business decisions. |
| Data Governance & Analytics | Owns shared datasets, methodology, data quality, APIs, analytics, and AI and data-readiness review. |
| BCIT             | Owns enterprise infrastructure, security, identity, the production environment, architecture partnership, and technology governance. |
| AdminOps         | Owns resident and Council communications, briefings, and publication readiness. |

## How we know a product is working

A product is working when users can complete the core task without avoidable confusion or support, and when it cuts the time to complete or manage the workflow. Beyond that, we look for real adoption (named users using it on a recurring basis), reliability against uptime and incident expectations, and a measurable service impact: smaller backlogs, shorter cycle times, fewer repeat contacts, less rework, or less resident confusion. Finally, a working product is one that lasts, with an owner, a runbook, a support model, a data-refresh plan, and a review schedule, and whose components, patterns, and APIs get reused in future OPI products.

## Better services through products

After launch, compare the effort required to complete the task with the original process. Ask people who stopped using the product where they got stuck. Decide whether to improve it, support it as it stands, or retire it.

## Working across agencies

The Innovation Lab leads product discovery, design, and implementation with the agency. Performance helps coordinate agreed steps across departments. Before launch, record who will support users, maintain the product, fix errors, and decide on changes.

See [How Work Moves Through OPI](../../../how-we-work/how-work-moves-through-opi.md#accepting-a-handoff) and the [Tiger Teams Playbook](../../../resources/reference/tiger-teams-playbook.md).
