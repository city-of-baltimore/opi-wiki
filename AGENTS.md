# AGENTS.md

Derived from [the Patapsco agent guidance](https://github.com/city-of-baltimore/patapsco/blob/v0.9.9/docs/reference/agents-master.md).
This file **adapts** the baseline; it never re-litigates it. Anything a machine
can check lives in `platform-check`, not in prose here.

This repository is the MkDocs site for **OPI Foundations**. Docs are the
product: they must be easy to find, easy to update, easy to review, and hard to
break quietly.

**Platform baseline:** `baltimore-patapsco==0.9.9`

Before any structural change, read [`README.md`](README.md),
[`CONTRIBUTING.md`](CONTRIBUTING.md), and [`MAINTAINERS.md`](MAINTAINERS.md).
Those are standing guidance for editorial, structural, and governance decisions.

## Contents

**From the estate baseline** — [1 · What is enforced, and where](#1--what-is-enforced-and-where) ·
[2 · The three gates](#2--the-three-gates) ·
[3 · The excellence bar](#3--the-excellence-bar) ·
[4 · Foundations and boundaries](#4--foundations-and-boundaries) ·
[5 · Changing the baseline](#5--changing-the-baseline)

**Local to this repository** — [Content taxonomy](#content-taxonomy) ·
[Structure and navigation](#structure-and-navigation) ·
[Content and linking](#content-and-linking) ·
[Runtime and deploy](#runtime-and-deploy) ·
[Docs that move with structure](#docs-that-move-with-structure)

---

## 1 · What is enforced, and where

`platform-check` (shipped in `baltimore-patapsco`) is the authority on the
lean-CI rule, the task surface, naming, ports, and pins. It runs against this
repo; read
[the consistency standard](https://github.com/city-of-baltimore/patapsco/blob/v0.9.9/docs/reference/app-consistency-standard.md)
for the contract and
[`contracts/`](https://github.com/city-of-baltimore/patapsco/tree/v0.9.9/contracts)
for the machine-readable truth.

If you believe a rule is wrong, **change the rule in Patapsco**. A local
exception needs a dated, owned waiver in `.baltimore-lab-app.toml`; an expired
waiver fails the build by design.

**What does not apply here.** This repo is `kind = "docs-site"` (registry slot
8), not an application. The baseline sections on compose shape, service names,
postgres/redis, the nginx TLS edge and certs, Django/backend runtime, and
Node/npm/bromo are all **out of scope** — there is no backend, no container in
the deploy path, and no frontend package. `platform-check` already gates those
rules on `kind`; do not adopt them here to "be consistent."

What this repo *does* take from the baseline, and must keep: uv for all Python
dependency management, the Python floor from the platform BOM, the slot-8
loopback port, `.baltimore-lab-app.toml`, `Taskfile.yml` and the shared task
names, the three-tier gate, and Snyk as a manual non-gated scan
(`./scripts/security_snyk.sh` — never wire it into a gate; plans cap scan
counts).

## 2 · The three gates

| Tier       | Command         | Where                         |
| ---------- | --------------- | ----------------------------- |
| `ci`       | `task ci`       | GitHub Actions on PRs targeting `main` and manual CI runs   |
| `prepush`  | `task prepush`  | local pre-push hook                           |
| `validate` | `task validate` | locally before a release, and the Pages deploy gate; adds the browser suite (`uv run playwright install chromium` first) |

`scripts/verify.py` defines the suite once, in three nested plans, so the lanes
cannot drift. Add a check to `build_steps()` in the right tier — never as an
ad-hoc workflow step.

**Never add a test, build, or browser step to the hosted lane**, directly or by
adding one to a task `ci` reaches. Two checks enforce this — both in the `ci`
plan, and both also invoked as ordinary `ci:policy` Taskfile edges, because the
estate's enforcement rule proves a hosted gate reaches a policy command by
walking `task` edges and cannot see into a Python plan module:

- `scripts/check_hosted_ci_policy.py` (repo-local) walks **both** indirection
  layers — the `Taskfile.yml` graph and the `verify.py` plans — and additionally
  holds the `run:`/`uses:` allowlists and the job-timeout rule.
- `platform-check` (from the pinned `baltimore-patapsco` dev dependency) resolves
  the task graph independently and owns the shared estate baseline.

Resolution is static on purpose in both: `task --dry` writes its plan to stderr,
so a guard that shells out and reads stdout passes vacuously.

**Do not delete the local guard as "duplicated by `platform-check`".** That has
been attempted and measured ten times, against 0.4.0, 0.4.1, 0.4.3, 0.4.5,
0.4.8, 0.6.17, 0.6.24, 0.7.0, 0.7.2, and 0.9.9. One root cause survives every release:
a **Python plan module is an opaque leaf** to the shared resolver, so a `pytest`
step added to the `ci` tier of `build_steps()` passes it while the hosted lane
really runs
the suite — green and vacuous. All four remaining injected
cases are still missed at 0.9.9 in their ordinary form.

The full measured matrix, the spellings that changed, and the retirement
condition — **not** met — are in the "Two checkers" note in
`scripts/repo_tools/hosted_ci_policy.py`. That note is the authority; do not
restate its numbers here. The matrix is reproducible as
`tests/test_platform_guard_differential.py` — re-run it on every pin bump, and
only against a repository that already conforms, or every case fails for the
wrong reason.

Run `task setup` after cloning to install the locked dependencies and hook.
On a local push the hook runs `./scripts/verify.sh --plan prepush`. GitHub web
edits cannot run this hook. Check the proposed revision with `task prepush`
before merging. A failing test or strict build in the Pages workflow blocks
publication after the change has already reached `main`.

## 3 · The excellence bar

Aim for work a senior reviewer would call excellent without qualification.

**Correctness**

- Every public function in `scripts/` and `main.py` has a happy-path _and_ a
  failure-path test in `tests/`.
- You fixed the cause, not the symptom. If you silenced a check — a `noqa`, a
  `nosec`, a per-file-ignore — the line above it says why, specifically.
- You never weakened, skipped, or deleted a test to make a gate pass. Moving a
  suite between tiers is fine; reducing coverage is not.

**Design**

- One responsibility per module. Soft-flag at 400 lines, split-review at 500.
- The local layering is: `scripts/check_*.py` are thin argv-driven CLIs;
  the logic they check lives in `scripts/repo_tools/`; `scripts/verify.py` only
  sequences subprocesses and reports. Keep validation logic out of the CLIs and
  out of the runner.
- Python over shell whenever logic branches, parses, validates, or is reused.
  Shell scripts stay thin wrappers around verified commands.
- Prefer official MkDocs and Material features before adding custom template,
  CSS, or JavaScript.

**Interface**

- Python automation carries type hints, docstrings, and explicit exception
  handling at every IO or CLI boundary. mypy runs strict.
- A check that is not wired into a `verify.py` plan does not exist. Either wire
  it into the right tier or document it as an optional maintenance tool.

**Evidence**

- The PR body states the root cause, the seam you fixed, the regression proof,
  and the exact commands you ran. "Tests pass" is not evidence; naming the
  command and its result is.
- Docs move in the _same_ commit as the behavior they describe.

**Judgment (the part no checker can hold)**

- Prefer deleting to adding. The best change is often a smaller one.
- When two designs are close, pick the one a newcomer would understand faster.
- Fix drift when you find it: stale links, outdated paths, and mismatched docs
  are bugs.
- Keep good engineering practice in place even though this is "just docs."

## 4 · Foundations and boundaries

Camden owns data mechanics. Patapsco owns runtime, wire behavior, and this
baseline. Bromo owns presentation. This repo owns its content and its own
publishing automation. Patapsco supplies the development gate. The rendered
site has no foundation package at runtime.

## 5 · Changing the baseline

Change `contracts/` and/or the rule in `platform-check` in Patapsco, run
`platform-check --estate` to see the blast radius, land it there, then open the
follow-up PR here. A baseline change that lands in only one repo has already
drifted.

---

# App-specific

Everything below is local to this repository rather than the shared baseline.
It is hard-won domain knowledge about OPI's content; repo-local checks hold only
the rules that name their enforcement seam.

## Content taxonomy

OPI content sorts into four distinct types. Do not blur them when adding or
moving pages:

- **Teams** — staff and budget, also called portfolios → `about-us/our-teams/`
- **Services** — what OPI delivers → `what-we-do/services/`
- **Programs** — ongoing routines that may span teams → `what-we-do/programs/`
- **Products** — tools OPI builds → `what-we-do/products/`

Which team, service, program, and product belongs to each type is the roster in
[Content taxonomy guardrails](MAINTAINERS.md#content-taxonomy-guardrails). It
moves when OPI reorganizes, so it lives in one place; do not copy it here.

**Hold these four lines.** They look like errors and are not — every one has
been "fixed" by someone who meant well:

- Innovation Lab is intentionally both a team and a service. State it, don't
  reconcile it.
- CitiStat is a program supported by all teams, owned by the CitiStat Director.
  Never a team.
- Performance helps agencies coordinate known steps. The Innovation Lab leads
  intensive service improvement and Tiger Teams. Agencies run their services.
- Preserve both former Cross-Agency Delivery bookmarks. Link new guidance
  to the corresponding sections in How Work Moves Through OPI.

Page ownership and the `docs/_data/people.yml` schema are enforced by
`check_page_metadata.py` and `check_organization_data.py`. Per the rule at the
top of this file, they are not restated here.

## Structure and navigation

- `mkdocs.yml` owns global site/runtime configuration only. `docs/**/.pages`
  owns section-local navigation and ordering. Do not reintroduce a giant
  hand-maintained `nav:` block.
- Every major docs section owns its own `.pages` file. When adding, renaming,
  moving, or deleting pages, update the nearest `.pages` file in the same
  change.
- Keep ordering intentional; the filesystem alone should not decide the
  reader-facing information architecture. Use section index pages as each
  area's landing surface.
- Directory boundaries: `docs/` published content and assets, `overrides/`
  Material template overrides, `scripts/` maintenance and verification helpers,
  `.github/workflows/` deploy and CI automation. No mystery top-level scripts.
- **Run a new `docs/` folder name past the ignore file before adopting it.**
  A `docs/` folder name is a public URL *and* an ordinary path, and the managed
  `.gitignore` block carries unanchored directory patterns — `build/` and
  `dist/` match at any depth. A section named for one of those is invisible to
  Git and to every check that reads Git, while MkDocs still publishes it from
  the working tree: green gate, page missing in production.
  `scripts/check_docs_folder_names.py` fails the `ci` tier on it, so the answer
  arrives at authoring time. Confirm a candidate by hand with
  `git check-ignore -v docs/<name>/` — no output means the name is free.

## Content and linking

- Prefer Markdown-native links to source pages, using `.md` paths in source.
- Raw HTML links are allowed for card-grid layouts but must pass
  `scripts/check_html_links.py`. Use raw HTML only when Markdown cannot produce
  the layout cleanly.
- Keep cross-links current when slugs or folders move.
- Prefer plain language and skimmable structure over ornamental formatting.
- Do not use generic repository-state labels or resurrect removed pill UI hooks.
  Name the actual reader, reviewer, owner, City system, or data rule.
  Civic/service terminology and formal data-governance meanings are not
  repository status and must remain usable.
- The fast source-language ratchet runs in hosted CI. The rendered-artifact
  ratchet runs only after the existing strict build in `prepush` and
  `validate`; it uses generated HTML as semantic authority and must never grow
  a second Markdown parser or trigger another build.
- **Every tracked file must satisfy the repository source contract.** Keep
  personnel records, contact data, and controlled working copies in the City
  system that owns them; keep source-only data out of the generated artifact.
- `docs/how-we-work/handbook/` is the Staff Guide for onboarding, working norms,
  performance expectations, and leadership commitments. Publish material there
  only after the named section owner reviews it for staff use. Keep personnel
  records, contact data, controlled forms, and case-specific HR material in the
  City system that owns them.
- **Do not delete substantive site content without recorded owner review.**
  Safe cleanup is duplicate boilerplate, stale scaffolding, or superseded copies
  where one canonical source of truth remains.

### Memo conversion

Before converting a memo-style source document, ask the clarifying questions
needed to resolve ambiguous dates, named contacts, sensitive details, or
whether the material belongs on this site. Do not silently choose among
conflicting memo variants.

## Runtime and deploy

- GitHub Pages is the canonical production path
  (`.github/workflows/deploy.yml`, on push to `main` or manual dispatch). Both
  triggers can publish after validation. Keep existing review and release
  holds in force. The preview container stays local.
- Preview locally with `task serve`, or `docker compose up` — both run the same
  uv-based `mkdocs serve` with live reload, both are developer conveniences
  only.
- Compose separates its container bind address from the reader-visible
  canonical URL through `OPI_SITE_URL` and `scripts/mkdocs_site_url.py`. Keep
  that hook wired: Material instant navigation requires the preview canonical
  origin to match <http://127.0.0.1:5208>.
- Static browser checks in `task validate` read the production canonical origin
  from the strict-built `sitemap.xml` and mount the exact artifact there inside
  Chromium through hermetic Playwright request routing. Do not replace that
  boundary with a loopback server or an HTML rewrite: it performs no DNS, TLS,
  or network access, and any request outside the exact origin and deployment
  base, or absent from the artifact, fails locally.
- The static context is offline. Exact HTTPS Adobe and Google font origins are
  the only nonblocking cross-origin dependency, and only for font, stylesheet,
  or image requests; every other external request is a finding. This proves the
  product workflows do not depend on vendor delivery, not which typeface
  Chromium painted. Font delivery and visual typography remain a deliberate
  manual design check; never add network access to the static release proof.
- Live-preview browser diagnostics derive routes from the selected preview's
  own `sitemap.xml`. MkDocs live reload keeps a request open, so browser
  readiness is canonical load + visible rendered content + settled font
  loading; smoke workflows add a target-specific marker after instant
  navigation. They make real requests to the running `task serve` or Docker
  Compose preview, but do not make third-party font delivery a release
  assertion. The audit browser aborts only its own same-origin numeric MkDocs
  `/livereload/` XHR so a route crawl cannot accumulate the server's 60-second
  polls; normal preview browsers keep live reload. Never use `networkidle` or a
  disk sitemap as the live-preview authority.
- Both serve <http://127.0.0.1:5208/opi-wiki/> on the slot-8 port from
  `patapsco/contracts/ports.toml`, recorded in `.baltimore-lab-app.toml`. Keep
  the binding on loopback, never `0.0.0.0`, and change the registry before
  changing the port.
- Patapsco checks the registered slot and frontend port for `docs-site`.
  The local browser-readiness contract checks how MkDocs, Task, Compose
  and the container actually use them, including startup and health.
  Keep both checks.
- Do not edit generated `site/` output.

## Docs that move with structure

If you change repo structure, navigation, or maintainer workflow, update
`README.md`, `MAINTAINERS.md`, the relevant `docs/**/.pages`, and any reference
doc that explains the structure — in the same change.
