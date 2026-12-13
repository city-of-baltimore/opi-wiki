# Digital Product Methodology

{{ page_header(summary="How Data & Analytics and the Innovation Lab decide what to build, test it with users and plan for support.", category="METHOD GUIDE") }}

## Start with the service { #start-with-the-service-not-the-screen }

Where do people get stuck? A request can sit for days if two offices each expect the other to act. Before building a new screen, find out whether agreeing on who acts next would solve the problem.

Data & Analytics and the Innovation Lab use the same method to manage products. Either team can lead. Choose the lead with the agency based on who will use the product, what they need to do and who can support it over time.

## The work, phase by phase

### Frame the problem

At intake, ask what the agency has tried. Could a change in procedure, training or procurement address the problem? If the issue needs a decision from City leaders, consider a Stat or a decision memo.

If a data product or application would help, write a short brief.

- Who requested the change, which agencies are involved and who will use the product?
- What task or decision should get easier? How will the team know it has improved?
- What data does the product need? What risks and deadlines could affect the work?
- Who will own and support it after launch?

### Map the service

Walk through the service with the people who use and deliver it. Map what a resident or staff member sees, the work that happens behind the scenes, and the decisions and systems involved. Mark where people have to wait, repeat a step, or ask for help. Compare the map with the written procedure.

### Design the product

Design how the product works before deciding how it looks. Sketch the main steps and the decisions users and staff need to make. Include permissions, status changes, notifications, and ways to recover from an error. For a shared dataset, give staff a sample and ask them to calculate a measure. Can they tell which records to count? Test the first design while it is still easy to change.

### Build it

Give engineers the brief, service map, user stories, acceptance criteria, accessibility requirements and data definitions. Document what each application programming interface (API) accepts and returns, then check that the software on both sides agrees.

Build in small parts and test that they work together. Use version control, document the configuration and run deployment checks. Code written with AI needs the same testing and human review for security and maintainability as other code.

### Test and pilot

Ask people who will use and support the product to try the task. For a form that accepts uploads, can the person tell which document arrived, what is still missing and how to retry a failed upload?

Check usability, accessibility, security, performance, data quality, permissions, mobile use and error handling. Record known issues and compare the pilot results with the original service problem.

### Who decides whether to release?

The product owner brings a recommendation and the evidence behind it. If the product needs more funding, identify who can commit those resources. Confirm who has authority to approve the release, which agency staff will support it, and whether the relevant technology, data, and security reviews are complete. Record the decision, unresolved issues, and conditions for proceeding or pausing.

### Launch and sustain

Name the owner, document how the product runs, and agree on a support plan, release schedule, measures of use, and review date. If staff cannot use the product in their regular work, find out why before expanding it.

## A note on tools

Teams can map services on a shared whiteboard, prototype interfaces in Figma, and use version control to review changes to working software. Choose tools that let agency partners take part and leave a record the next person can use.

## Publications are a separate track

Reports, playbooks, and briefs need writing, fact-checking, editorial review, accessible layout, and publication approval. Use the product process for a tool or dataset people will rely on to do their work.

## Who owns what

| Role | Responsibility |
| --- | --- |
| Product owner | Sets priorities, maintains the roadmap and recommends whether to release the product. |
| Innovation Lab | Leads service design. Builds and tests tools with the people who use them. |
| Data & Analytics | Develops data products and maintains shared datasets, definitions and quality checks. The source agency corrects its records. |
| Agency sponsor | Decides whether the agency will adopt the change and names the person who will run the service, train staff and handle exceptions. |
| Technical operator | Runs the product, monitors it and responds when it fails. Agree on who takes support requests and how to reach the operator. |
| BCIT | Advises on City technology requirements and reviews infrastructure, identity, and security within its authority. |
| AdminOps | Coordinates [public updates and partner communications](../directors-office/index.md#communications-and-partnerships) with the teams responsible for the facts. |

## How we know a product is working

<span id="better-services-through-products"></span>

Compare the task before and after launch. Can people finish it with fewer errors or less help? Ask people who stopped using the product where they got stuck.

Check whether staff can maintain the product, keep its data current and respond to problems. Use those findings to decide whether to improve the product, keep supporting it as it stands or retire it.

## Working across agencies

Suppose a field application shows fewer open cases than an agency report. Check the dates and filters first. If the source record is wrong, the agency corrects it. If the shared dataset drops cases, its maintainer fixes the problem. If the data are current but the application shows yesterday’s list, the application operator investigates.

Before launch, give staff one place to report a discrepancy. Record who will trace it, who can fix each part and who will tell staff what changed or why the counts differ. Performance can help coordinate follow-up when several agencies have agreed on the steps.

See [How Work Moves Through OPI](../../../how-we-work/how-work-moves-through-opi.md#accepting-a-handoff) and the [Tiger Teams Playbook](../../../resources/reference/tiger-teams-playbook.md).
